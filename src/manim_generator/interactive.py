"""Interactive prompt interface for manim-generator."""

import sys
import subprocess
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt


def interactive_prompt():
    """Interactive terminal prompt for video generation."""
    # Load environment variables from .env file
    load_dotenv()
    
    console = Console()
    
    console.print(Panel.fit(
        "[bold cyan]🎬 Manim Generator - Interactive Mode[/bold cyan]",
        border_style="cyan"
    ))
    console.print()
    
    # Get video description
    console.print("[bold yellow]Enter your video description:[/bold yellow]")
    console.print("[dim]You can type multiple lines. Press Enter twice when done.[/dim]")
    console.print()
    
    lines = []
    empty_count = 0
    try:
        while True:
            try:
                line = input()
                if not line.strip():
                    empty_count += 1
                    if empty_count >= 1 and lines:  # Empty line after content means done
                        break
                else:
                    empty_count = 0
                    lines.append(line)
            except EOFError:
                break
    except (KeyboardInterrupt, EOFError):
        console.print("\n[red]Cancelled.[/red]")
        return
    
    if not lines:
        console.print("[red]No description provided. Exiting.[/red]")
        return
    
    video_data = "\n".join(lines).strip()
    
    if not video_data:
        console.print("[red]Empty description. Exiting.[/red]")
        return
    
    console.print()
    console.print(Panel(
        f"[bold]Your video description:[/bold]\n\n{video_data}",
        title="[green]✓ Description received[/green]",
        border_style="green"
    ))
    console.print()
    
    # Ask for optional settings
    console.print("[yellow]Optional settings (press Enter to use defaults):[/yellow]")
    
    model = Prompt.ask(
        "[cyan]Model[/cyan]",
        default="gemini/gemini-2.5-flash",
        show_default=True
    )
    
    review_cycles = Prompt.ask(
        "[cyan]Review cycles[/cyan]",
        default="4",
        show_default=True
    )
    
    try:
        review_cycles = int(review_cycles)
    except ValueError:
        review_cycles = 4
    
    # Ask about audio
    enable_audio = Prompt.ask(
        "[cyan]Enable audio narration?[/cyan]",
        default="no",
        choices=["yes", "no", "y", "n"],
        show_default=True
    )
    enable_audio = enable_audio.lower() in ["yes", "y"]
    
    # If audio is enabled, ask for TTS provider
    tts_provider = "system"
    if enable_audio:
        tts_provider = Prompt.ask(
            "[cyan]TTS Provider[/cyan]",
            default="system",
            choices=["system", "openai", "google", "azure", "elevenlabs"],
            show_default=True
        )
    
    console.print()
    console.print("[bold green]Starting generation...[/bold green]")
    console.print()
    
    # Set up environment
    env = os.environ.copy()
    env['PATH'] = f"{os.path.expanduser('~/.local/bin')}:{env.get('PATH', '')}"
    if os.name == 'posix' and 'darwin' in os.uname().sysname.lower():
        env['PKG_CONFIG_PATH'] = "/opt/homebrew/lib/pkgconfig:/usr/local/lib/pkgconfig"
    
    # Build command
    cmd = [
        "uv", "run", "manim-generate",
        "--video-data", video_data,
        "--manim-model", model,
        "--review-model", model,
        "--review-cycles", str(review_cycles),
    ]
    
    # Add audio flag if enabled
    if enable_audio:
        cmd.extend(["--enable-audio", "--tts-provider", tts_provider])
    
    # Check if uv is available, otherwise use python
    if not os.path.exists(os.path.expanduser("~/.local/bin/uv")):
        if os.path.exists(".venv/bin/activate"):
            cmd = [
                ".venv/bin/python", "-m", "manim_generator.main",
                "--video-data", video_data,
                "--manim-model", model,
                "--review-model", model,
                "--review-cycles", str(review_cycles),
            ]
            if enable_audio:
                cmd.extend(["--enable-audio", "--tts-provider", tts_provider])
        else:
            cmd = [
                "python", "-m", "manim_generator.main",
                "--video-data", video_data,
                "--manim-model", model,
                "--review-model", model,
                "--review-cycles", str(review_cycles),
            ]
            if enable_audio:
                cmd.extend(["--enable-audio", "--tts-provider", tts_provider])
    
    # Run the generator
    try:
        subprocess.run(cmd, env=env, cwd=os.getcwd())
    except KeyboardInterrupt:
        console.print("\n[red]Generation cancelled by user.[/red]")
    except Exception as e:
        console.print(f"\n[red]Error: {e}[/red]")


if __name__ == "__main__":
    interactive_prompt()

