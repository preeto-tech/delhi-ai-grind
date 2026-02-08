"""Utility functions for LLM interaction using direct Google Gemini API"""

import os
import re
import time
from collections.abc import Generator
from typing import Any

from google import genai
from google.genai import types
from rich.console import Console
from rich.prompt import Prompt

# Gemini pricing (per 1M tokens) for cost calculation
GEMINI_PRICING = {
    "gemini-2.5-flash": {"input": 0.075, "output": 0.30},
    "gemini-2.5-pro": {"input": 1.25, "output": 5.00},
    "gemini-2.0-flash": {"input": 0.075, "output": 0.30},
    "gemini-1.5-flash": {"input": 0.075, "output": 0.30},
    "gemini-1.5-pro": {"input": 1.25, "output": 5.00},
}


def check_and_register_models(models: list[str], console: Console, headless: bool = False) -> None:
    """
    Checks if models are Gemini models (no registration needed for direct API).
    
    Args:
        models (list[str]): List of models to check
        console (Console): Rich console instance for output
        headless (bool): If True, skip interactive prompts
    """
    # With direct Gemini API, we don't need to register models
    # Pricing is handled internally
    pass


def _convert_messages_to_gemini_format(messages: list[dict]) -> str:
    """
    Converts OpenAI-style messages to Gemini prompt format.
    
    Args:
        messages: List of message dicts with 'role' and 'content'
        
    Returns:
        Combined prompt string for Gemini
    """
    # Gemini expects a single prompt string
    # Combine system + user messages
    prompt_parts = []
    
    for msg in messages:
        role = msg.get("role", "user")
        content = msg.get("content", "")
        
        if role == "system":
            prompt_parts.append(f"Instructions: {content}\n")
        elif role == "user":
            prompt_parts.append(content)
        elif role == "assistant":
            prompt_parts.append(f"Previous response: {content}\n")
    
    return "\n\n".join(prompt_parts)


def _extract_model_name(model: str) -> str:
    """
    Extract clean model name from various formats.
    
    Args:
        model: Model name (e.g., "gemini/gemini-2.5-flash" or "gemini-2.5-flash")
        
    Returns:
        Clean model name (e.g., "gemini-2.5-flash")
    """
    # Remove provider prefix if present
    if "/" in model:
        model = model.split("/")[-1]
    return model


def _calculate_cost(model: str, prompt_tokens: int, completion_tokens: int) -> float:
    """
    Calculate cost based on token usage.
    
    Args:
        model: Model name
        prompt_tokens: Number of input tokens
        completion_tokens: Number of output tokens
        
    Returns:
        Cost in USD
    """
    model_clean = _extract_model_name(model)
    
    if model_clean not in GEMINI_PRICING:
        return 0.0
    
    pricing = GEMINI_PRICING[model_clean]
    input_cost = (prompt_tokens / 1_000_000) * pricing["input"]
    output_cost = (completion_tokens / 1_000_000) * pricing["output"]
    
    return input_cost + output_cost


def get_completion_with_retry(
    model: str,
    messages: list[dict],
    temperature: float,
    console: Console,
    max_retries: int | float = 10,
    reasoning: dict | None = None,
    provider: str | None = None,
    retry_backoff: float = 1.5,
) -> tuple[str, dict[str, object], str | None]:
    """
    Makes a non-streaming LLM completion request with automatic retry on errors.
    
    Args:
        model (str): The name of the model to use for completion.
        messages (list[dict]): List of message dictionaries for the conversation.
        temperature (float): Temperature parameter.
        console (Console): Rich console instance for logging.
        max_retries (int | float, optional): Maximum number of retry attempts. Defaults to 10. Use float('inf') for unlimited.
        reasoning (dict | None, optional): Reasoning parameters (not used with Gemini). Defaults to None.
        provider (str | None, optional): Provider to use (not used with direct API). Defaults to None.
        retry_backoff (float, optional): Exponential backoff multiplier. Defaults to 1.5.
    
    Returns:
        tuple[str, dict[str, object], str | None]: A tuple containing:
            - The generated completion text from the model
            - Usage information including tokens, cost, and llm_time
            - Reasoning content (always None for Gemini)
    
    Raises:
        Exception: If max retries are exceeded and still getting errors.
    """
    retries = 0
    model_clean = _extract_model_name(model)
    
    # Initialize Gemini client (automatically picks up GOOGLE_API_KEY or GEMINI_API_KEY)
    client = genai.Client(api_key=os.getenv('GOOGLE_API_KEY') or os.getenv('GEMINI_API_KEY'))
    
    while retries < max_retries:
        try:
            # Convert messages to Gemini format
            prompt = _convert_messages_to_gemini_format(messages)
            
            # Make the API call
            request_start = time.time()
            response = client.models.generate_content(
                model=model_clean,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=temperature,
                ),
            )
            request_end = time.time()
            llm_time = request_end - request_start
            
            # Extract response text
            response_content = response.text
            
            # Extract token usage
            prompt_tokens = response.usage_metadata.prompt_token_count if hasattr(response, 'usage_metadata') else 0
            completion_tokens = response.usage_metadata.candidates_token_count if hasattr(response, 'usage_metadata') else 0
            total_tokens = prompt_tokens + completion_tokens
            
            # Calculate cost
            cost = _calculate_cost(model_clean, prompt_tokens, completion_tokens)
            
            # Build usage info
            usage_info = {
                "model": model,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "total_tokens": total_tokens,
                "cost": cost,
                "llm_time": llm_time,
            }
            
            return response_content, usage_info, None
            
        except Exception as e:
            error_str = str(e)
            
            # Check for rate limit or overload errors (503, 429, etc.)
            if "503" in error_str or "overloaded" in error_str.lower() or "429" in error_str or "rate" in error_str.lower():
                # Exponential backoff for rate limits
                base_wait = 5
                wait_time = base_wait * (retry_backoff ** retries)
                max_wait = 300  # Cap at 5 minutes
                wait_time = min(wait_time, max_wait)
                
                console.log(
                    f"[bold yellow]API error (attempt {retries + 1}/{max_retries if max_retries != float('inf') else '∞'}): {error_str}[/bold yellow]"
                )
                console.log(
                    f"[bold yellow]Waiting for {wait_time:.1f} seconds before retry...[/bold yellow]"
                )
                time.sleep(wait_time)
                retries += 1
            else:
                # Non-retryable error
                console.print(f"[bold red]Error: {e}[/bold red]")
                empty_usage = {
                    "model": model,
                    "prompt_tokens": 0,
                    "completion_tokens": 0,
                    "total_tokens": 0,
                    "cost": 0.0,
                    "llm_time": 0.0,
                }
                return "Review model failed to generate response.", empty_usage, None
    
    # Max retries exceeded
    if max_retries == float("inf"):
        raise Exception("[bold red]Unexpected error: retry loop exited with unlimited retries.[/bold red]")
    else:
        raise Exception(
            f"[bold red]Max retries ({max_retries}) exceeded. The API is experiencing issues.\n"
            f"[yellow]Suggestions:[/yellow]\n"
            f"  • Wait a few minutes and try again\n"
            f"  • Use --max-retries 20 for more retry attempts\n"
            f"  • Check your API key and quota\n"
            f"  • Try a different model (e.g., gemini-2.0-flash)[/bold red]"
        )


def get_streaming_completion_with_retry(
    model: str,
    messages: list[dict],
    temperature: float,
    console: Console,
    max_retries: int = 5,
    reasoning: dict | None = None,
    provider: str | None = None,
) -> Generator[tuple[str, str, dict[str, object]], None, None]:
    """
    Makes a streaming LLM completion request with automatic retry on errors.
    
    Args:
        model (str): The name of the model to use for completion.
        messages (list[dict]): List of message dictionaries for the conversation.
        temperature (float): Temperature parameter.
        console (Console): Rich console instance for logging.
        max_retries (int, optional): Maximum number of retry attempts. Defaults to 5.
        reasoning (dict, optional): Reasoning parameters (not used with Gemini). Defaults to None.
        provider (str, optional): Provider to use (not used with direct API). Defaults to None.
    
    Yields:
        tuple[str, str, dict[str, object]]: A tuple containing:
            - The current token/chunk
            - The full accumulated response so far
            - Usage information (includes llm_time when complete)
    
    Raises:
        Exception: If max retries are exceeded and still getting errors.
    """
    retries = 0
    model_clean = _extract_model_name(model)
    
    # Initialize Gemini client
    client = genai.Client(api_key=os.getenv('GOOGLE_API_KEY') or os.getenv('GEMINI_API_KEY'))
    
    while retries < max_retries:
        try:
            # Convert messages to Gemini format
            prompt = _convert_messages_to_gemini_format(messages)
            
            # Make streaming API call
            stream_start = time.time()
            response_stream = client.models.generate_content_stream(
                model=model_clean,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=temperature,
                ),
            )
            
            full_response = ""
            final_usage = {
                "model": model,
                "prompt_tokens": 0,
                "completion_tokens": 0,
                "total_tokens": 0,
                "cost": 0.0,
                "llm_time": 0.0,
            }
            
            for chunk in response_stream:
                try:
                    token = chunk.text if hasattr(chunk, 'text') else ""
                    full_response += token
                    
                    # Update usage if available
                    if hasattr(chunk, 'usage_metadata'):
                        prompt_tokens = chunk.usage_metadata.prompt_token_count
                        completion_tokens = chunk.usage_metadata.candidates_token_count
                        total_tokens = prompt_tokens + completion_tokens
                        cost = _calculate_cost(model_clean, prompt_tokens, completion_tokens)
                        
                        stream_end = time.time()
                        final_usage = {
                            "model": model,
                            "prompt_tokens": prompt_tokens,
                            "completion_tokens": completion_tokens,
                            "total_tokens": total_tokens,
                            "cost": cost,
                            "llm_time": stream_end - stream_start,
                        }
                    
                    yield (token, full_response, final_usage)
                except Exception as e:
                    console.print(f"[bold red]Error processing stream chunk: {e}[/bold red]")
                    raise e
            
            # Final yield with complete response
            stream_end = time.time()
            final_usage["llm_time"] = stream_end - stream_start
            yield ("", full_response, final_usage)
            return
            
        except Exception as e:
            error_str = str(e)
            
            if "503" in error_str or "overloaded" in error_str.lower() or "429" in error_str:
                wait_time = 5 * (1.5 ** retries)
                console.log(
                    f"[bold yellow]API error. Waiting for {wait_time:.1f} seconds...[/bold yellow]"
                )
                time.sleep(wait_time)
                retries += 1
            else:
                raise e
    
    raise Exception("[bold red]Max retries exceeded.[/bold red]")
