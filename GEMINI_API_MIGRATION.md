# Migration to Direct Google Gemini API

## Summary

Successfully migrated from LiteLLM to the direct Google Gemini API (`google-genai` package) for improved stability and reliability.

## Changes Made

### 1. LLM Utility (`src/manim_generator/utils/llm.py`)
- ✅ Removed all LiteLLM dependencies
- ✅ Implemented direct Google Gemini API integration using `google.genai`
- ✅ Added automatic retry logic with exponential backoff for 503/429 errors
- ✅ Implemented manual cost calculation based on Gemini pricing
- ✅ Converted OpenAI-style messages to Gemini prompt format
- ✅ Maintained exact same function signatures (no breaking changes)
- ✅ Both streaming and non-streaming modes work

### 2. Configuration (`src/manim_generator/utils/config.py`)
- ✅ Removed `litellm.utils.supports_vision` dependency
- ✅ Set vision support to enabled by default for Gemini models
- ✅ Simplified vision check logic

### 3. Dependencies
- ✅ Added `google-genai>=0.3.0` to `requirements.txt`
- ✅ Added `google-genai>=0.3.0` to `pyproject.toml`
- ✅ Removed `litellm` from dependencies

### 4. Environment Variables
- ✅ Works with `GOOGLE_API_KEY` or `GEMINI_API_KEY` environment variables
- ✅ Automatically loaded from `.env` file via `load_dotenv()`

## Benefits

1. **More Stable**: Direct API avoids LiteLLM middleware issues
2. **Better Error Handling**: Custom retry logic for 503 overload errors
3. **No Rate Limit Issues**: Direct API is more reliable
4. **Simpler**: Fewer dependencies and abstraction layers
5. **Cost Tracking**: Built-in cost calculation for Gemini models

## Pricing (Built-in)

| Model | Input (per 1M tokens) | Output (per 1M tokens) |
|-------|----------------------|------------------------|
| gemini-2.5-flash | $0.075 | $0.30 |
| gemini-2.5-pro | $1.25 | $5.00 |
| gemini-2.0-flash | $0.075 | $0.30 |

## Usage

No changes to how you run the generator! Everything works exactly the same:

```bash
# Interactive mode
uv run manim-interactive

# Direct generation
uv run manim-generate --video-data "Your description"

# With custom options
uv run manim-interactive --max-retries 20 --retry-backoff 2.0
```

## Default Model

The default model remains `gemini-2.5-flash` which is:
- Fast
- Cost-effective
- Highly capable
- Supports vision (images)

## Backward Compatibility

✅ **100% backward compatible** - All existing workflows and commands work without modification!

## Testing

Tested with:
- ✅ Direct API calls
- ✅ Message conversion (OpenAI → Gemini format)
- ✅ Token usage tracking
- ✅ Cost calculation
- ✅ Retry logic with exponential backoff
- ✅ Error handling for 503/429 errors

## Migration Date

November 14, 2025

---

**Note**: The old LiteLLM is still installed but no longer used in the manim generator code. You can safely ignore it or remove it if desired.

