import argparse
import os
from datetime import datetime

from rich.console import Console
from rich.table import Table

# Default configuration
DEFAULT_CONFIG = {
    "manim_model": "gemini/gemini-2.0-flash",
    "review_model": "gemini/gemini-2.0-flash",
    "review_cycles": 4,
    "manim_logs": False,
    "streaming": False,
    "temperature": 0.4,
    "success_threshold": 100,
    "output_dir": None,
    "frame_extraction_mode": "highest_density",
    "frame_count": 3,
    "scene_timeout": 120,
}


class Config:
    """Configuration manager for manim generator."""

    def __init__(self):
        self.console = Console()

    def parse_arguments(self) -> tuple[dict, str | None, str]:
        """Parse command line arguments and return the configuration."""
        parser = self._create_parser()
        args = parser.parse_args()

        self._validate_reasoning_arguments(args)
        config = self._build_config(args)

        # Create output directory if it doesn't exist
        os.makedirs(config["output_dir"], exist_ok=True)

        return config, args.video_data, args.video_data_file

    def _create_parser(self) -> argparse.ArgumentParser:
        """Create and configure the argument parser."""
        parser = argparse.ArgumentParser(description="Generate Manim animations using AI")

        # Video data input
        parser.add_argument("--video-data", type=str, help="Description of the video to generate")
        parser.add_argument(
            "--video-data-file",
            type=str,
            default="video_data.txt",
            help="Path to file containing video description",
        )

        # Model configuration
        parser.add_argument(
            "--manim-model",
            type=str,
            default=DEFAULT_CONFIG["manim_model"],
            help="Model to use for generating Manim code (default: gemini/gemini-1.5-pro)",
        )
        parser.add_argument(
            "--review-model",
            type=str,
            default=DEFAULT_CONFIG["review_model"],
            help="Model to use for reviewing code (default: gemini/gemini-1.5-pro)",
        )

        # Process configuration
        parser.add_argument(
            "--review-cycles",
            type=int,
            default=DEFAULT_CONFIG["review_cycles"],
            help="Number of review cycles to perform",
        )
        parser.add_argument(
            "--output-dir",
            type=str,
            default=None,
            help=("Directory to save outputs (overrides the auto-generated folder name)"),
        )
        parser.add_argument(
            "--manim-logs",
            action="store_true",
            default=DEFAULT_CONFIG["manim_logs"],
            help="Show Manim execution logs",
        )
        parser.add_argument(
            "--streaming",
            action="store_true",
            help="Enable streaming responses from the model",
        )
        parser.add_argument(
            "--temperature",
            type=float,
            default=DEFAULT_CONFIG["temperature"],
            help="Temperature for the LLM Model",
        )

        parser.add_argument(
            "--force-vision",
            action="store_true",
            default=False,
            help="Adds images to the review process, regardless if LiteLLM reports vision is not supported. (Check API provider)",
        )
        parser.add_argument(
            "--provider",
            type=str,
            help="Specific provider to use for OpenRouter requests (e.g., 'anthropic', 'openai')",
        )

        # Reasoning tokens configuration
        parser.add_argument(
            "--reasoning-effort",
            type=str,
            choices=["minimal", "low", "medium", "high"],
            help="Reasoning effort level for OpenAI-style models (minimal/low/medium/high). Note: Minimal is only to be used with GPT-5",
        )
        parser.add_argument(
            "--reasoning-max-tokens",
            type=int,
            help="Maximum tokens for reasoning (Anthropic-style)",
        )
        parser.add_argument(
            "--reasoning-exclude",
            action="store_true",
            default=False,
            help="Exclude reasoning tokens from response (model still uses reasoning internally)",
        )
        parser.add_argument(
            "--success-threshold",
            type=float,
            default=DEFAULT_CONFIG["success_threshold"],
            help="Percentage of scenes that must render successfully to trigger enhanced visual review mode (focuses on creative improvements instead of technical fixes)",
        )
        parser.add_argument(
            "--frame-extraction-mode",
            type=str,
            default=DEFAULT_CONFIG["frame_extraction_mode"],
            choices=["highest_density", "fixed_count"],
            help="Frame extraction mode: highest_density (single best frame) or fixed_count (multiple frames)",
        )
        parser.add_argument(
            "--frame-count",
            type=int,
            default=DEFAULT_CONFIG["frame_count"],
            help="Number of frames to extract when using fixed_count mode",
        )
        parser.add_argument(
            "--scene-timeout",
            type=int,
            default=DEFAULT_CONFIG["scene_timeout"],
            help="Maximum seconds allowed for a single scene render (set to 0 to disable)",
        )
        parser.add_argument(
            "--headless",
            action="store_true",
            default=False,
            help="Suppress most output and show only a single progress bar",
        )

        # Audio generation configuration
        parser.add_argument(
            "--enable-audio",
            action="store_true",
            default=False,
            help="Enable audio generation with narration (requires TTS API key)",
        )
        parser.add_argument(
            "--tts-provider",
            type=str,
            default="openai",
            choices=["openai", "google", "azure", "elevenlabs", "system"],
            help="TTS provider to use (default: openai)",
        )
        parser.add_argument(
            "--tts-voice",
            type=str,
            default="alloy",
            help="TTS voice to use (provider-specific, default: alloy for OpenAI)",
        )
        parser.add_argument(
            "--tts-model",
            type=str,
            default="tts-1",
            help="TTS model to use (provider-specific, default: tts-1 for OpenAI)",
        )
        parser.add_argument(
            "--audio-model",
            type=str,
            default=None,
            help="LLM model to use for narration script generation (defaults to manim-model)",
        )
        parser.add_argument(
            "--audio-temperature",
            type=float,
            default=0.7,
            help="Temperature for narration script generation (default: 0.7)",
        )
        parser.add_argument(
            "--audio-speed",
            type=float,
            default=1.0,
            help="Audio speed multiplier (1.0 = normal, >1.0 = faster, <1.0 = slower)",
        )
        parser.add_argument(
            "--max-retries",
            type=int,
            default=10,
            help="Maximum number of retries for rate-limited requests (default: 10, set to 0 for unlimited)",
        )
        parser.add_argument(
            "--retry-backoff",
            type=float,
            default=1.5,
            help="Exponential backoff multiplier for retries (default: 1.5)",
        )

        return parser

    def _validate_reasoning_arguments(self, args) -> None:
        """Validate reasoning arguments to ensure only one method is used."""
        if args.reasoning_effort and args.reasoning_max_tokens:
            self.console.print(
                "[bold red]Error: Cannot use both --reasoning_effort and --reasoning_max_tokens at the same time.[/bold red]"
            )
            exit(1)

    def _build_config(self, args) -> dict:
        """Build configuration dictionary from parsed arguments."""

        video_data = args.video_data
        if not video_data and args.video_data_file:
            try:
                with open(args.video_data_file) as f:
                    video_data = f.read().strip()
            except FileNotFoundError:
                self.console.print(
                    f"[bold red]Error: Video data file '{args.video_data_file}' not found.[/bold red]"
                )
                exit(1)
            except Exception as e:
                self.console.print(f"[bold red]Error reading video data file: {e}[/bold red]")
                exit(1)

        output_dir = args.output_dir
        if not output_dir and video_data:
            words = video_data.split()[:4]
            if words:
                short_file_desc = (
                    "_".join(words).replace("\n", "_").replace("\r", "_").replace(" ", "_")
                )

        if not output_dir:
            model_name = args.manim_model.replace("openrouter/", "").replace("/", "_")
            output_dir = (
                f"output/{model_name}_{short_file_desc}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            )
            if not args.headless:
                print("File descriptor: " + short_file_desc)
        # Gemini models support vision by default
        # Force vision or enable by default for Gemini models
        vision_enabled = args.force_vision or "gemini" in args.manim_model.lower()

        # Display vision support as a table (unless headless)
        if not args.headless:
            table = Table(title="Vision Support Check")
            table.add_column("Component", style="cyan")
            table.add_column("Status", style="bold")
            table.add_row(
                "Main Model",
                f"[green]{'Enabled' if vision_enabled else 'Disabled'}[/green]",
            )
            table.add_row(
                "Review Model",
                f"[green]{'Enabled' if vision_enabled else 'Disabled'}[/green]",
            )
            table.add_row(
                "Combined",
                f"[green]{'Enabled' if vision_enabled else 'Disabled'}[/green]",
            )
            self.console.print(table)

        # Build reasoning config
        reasoning_config = {}
        if args.reasoning_effort:
            reasoning_config["effort"] = args.reasoning_effort
        if args.reasoning_max_tokens:
            reasoning_config["max_tokens"] = args.reasoning_max_tokens
        if args.reasoning_exclude:
            reasoning_config["exclude"] = True

        # Build config from arguments
        return {
            "manim_model": args.manim_model,
            "review_model": args.review_model,
            "review_cycles": args.review_cycles,
            "output_dir": output_dir,
            "manim_logs": args.manim_logs,
            "streaming": args.streaming,
            "temperature": args.temperature,
            "vision_enabled": vision_enabled,
            "reasoning": reasoning_config if reasoning_config else None,
            "provider": args.provider,
            "success_threshold": args.success_threshold,
            "frame_extraction_mode": args.frame_extraction_mode,
            "frame_count": args.frame_count,
            "headless": args.headless,
            "scene_timeout": None if args.scene_timeout == 0 else args.scene_timeout,
            # Audio configuration
            "enable_audio": args.enable_audio,
            "tts_provider": args.tts_provider,
            "tts_voice": args.tts_voice,
            "tts_model": args.tts_model,
            "audio_model": args.audio_model,
            "audio_temperature": args.audio_temperature,
            "audio_speed": args.audio_speed,
            "max_retries": args.max_retries if args.max_retries > 0 else float("inf"),
            "retry_backoff": args.retry_backoff,
        }
