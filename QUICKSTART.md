# Quick Start Guide

This guide will help you get the manim-generator project up and running quickly using terminal commands.

## Prerequisites

Before starting, ensure you have:
- **Python 3.10+** (check with `python3 --version`)
- **ffmpeg** (for video processing)
- **Homebrew** (macOS) or appropriate package manager for your OS

## Step 1: Install System Dependencies

### macOS
```bash
# Install ffmpeg
brew install ffmpeg

# Optional: Install LaTeX for mathematical expressions (if needed)
brew install --cask mactex
```

### Linux (Debian/Ubuntu)
```bash
# Install ffmpeg
sudo apt-get update
sudo apt-get install ffmpeg

# Optional: Install LaTeX (if needed)
sudo apt-get install texlive texlive-latex-extra texlive-fonts-extra texlive-science
```

### Windows
```bash
# Using Chocolatey
choco install ffmpeg
choco install miktex
```

## Step 2: Install Python Dependencies

### Option A: Using uv (Recommended)

First, install uv if you don't have it:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then install project dependencies:
```bash
cd /Users/aadityasingh/Documents/manim-generator
uv sync
```

Activate the virtual environment:
```bash
source .venv/bin/activate
```

### Option B: Using pip

```bash
cd /Users/aadityasingh/Documents/manim-generator
pip install -e .
```

## Step 3: Configure API Keys

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` and add your API key:
```bash
# For macOS/Linux
nano .env
# or
vim .env

# For Windows
notepad .env
```

3. Add your OpenRouter API key (get one from https://openrouter.ai/keys):
```
OPENROUTER_API_KEY=your_actual_api_key_here
```

## Step 4: Run the Generator

### Using uv (Recommended)
```bash
# Make sure you're in the project directory
cd /Users/aadityasingh/Documents/manim-generator

# Run with uv (no need to activate venv)
uv run manim-generate --video-data "Create a simple animation showing a circle transforming into a square"

# Or activate the venv first
source .venv/bin/activate
manim-generate --video-data "Create a simple animation showing a circle transforming into a square"
```

### Using pip
```bash
# Activate virtual environment if using one
source .venv/bin/activate  # or: python -m venv .venv && source .venv/bin/activate

# Run the generator
python -m manim_generator.main --video-data "Create a simple animation showing a circle transforming into a square"

# Or use the installed command
manim-generate --video-data "Create a simple animation showing a circle transforming into a square"
```

### Using a video data file
```bash
# Edit video_data.txt with your description, then:
uv run manim-generate --video-data-file video_data.txt
```

## Common Commands

### View all options
```bash
uv run manim-generate --help
# or
python -m manim_generator.main --help
```

### Example with custom models
```bash
uv run manim-generate \
  --video-data "Explain neural networks visually" \
  --manim-model "openrouter/anthropic/claude-sonnet-4" \
  --review-model "openrouter/anthropic/claude-sonnet-4" \
  --review-cycles 3
```

### Run in headless mode (minimal output)
```bash
uv run manim-generate \
  --video-data "Create a simple animation" \
  --headless
```

### Use a benchmark prompt
```bash
uv run manim-generate --video-data-file bench_prompts/llm_explainer.txt
```

## Manual Rendering (High Quality)

After a successful run, you can re-render at high quality:

```bash
# Navigate to the output directory
cd output/<your_output_directory>

# Run manual render
uv run manim-render
# or
python -m manim_generator.cli
```

## Troubleshooting

### Python version too old
If you get an error about Python version:
```bash
# Check your Python version
python3 --version

# Install Python 3.10+ (macOS)
brew install python@3.11

# Then use the new Python
python3.11 -m pip install -e .
```

### Command not found
If `manim-generate` command is not found:
```bash
# Use the module directly
python -m manim_generator.main --help

# Or ensure you're in the virtual environment
source .venv/bin/activate
```

### API Key Issues
- Make sure your `.env` file is in the project root
- Check that the API key is correct (no extra spaces)
- Verify the API key has sufficient credits

### Manim/ffmpeg not found
- Ensure system dependencies are installed (see Step 1)
- Verify with: `which manim` and `which ffmpeg`
- On macOS, you may need to add Homebrew paths to your PATH

## Project Structure

- `src/manim_generator/` - Main source code
- `prompts/` - Prompt templates
- `output/` - Generated videos and artifacts
- `video_data.txt` - Default video description file
- `.env` - Your API keys (not committed to git)

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [AGENTS.md](AGENTS.md) for development guidelines
- Explore `bench_prompts/` for example prompts
- Customize prompts in `prompts/` directory


