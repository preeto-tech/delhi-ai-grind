# Terminal Commands Reference

This document provides all terminal commands needed to run the manim-generator project.

## Initial Setup

### 1. Run Automated Setup (Recommended)
```bash
cd /Users/aadityasingh/Documents/manim-generator
./setup.sh
```

### 2. Manual Setup Steps

#### Install System Dependencies (macOS)
```bash
brew install ffmpeg
brew install --cask mactex  # Optional, for LaTeX support
```

#### Install Python Dependencies

**Option A: Using uv (Recommended)**
```bash
# Install uv if not installed
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install project dependencies
uv sync

# Activate virtual environment
source .venv/bin/activate
```

**Option B: Using pip**
```bash
pip install -e .
```

#### Configure API Keys
```bash
# Copy example file
cp .env.example .env

# Edit with your preferred editor
nano .env
# Add your API key: OPENROUTER_API_KEY=your_key_here
```

## Running the Generator

### Method 1: Using the run script (Easiest)
```bash
./run.sh --video-data "Create a simple animation"
```

### Method 2: Using uv (Recommended)
```bash
# Without activating venv
uv run manim-generate --video-data "Create a simple animation"

# Or activate venv first
source .venv/bin/activate
manim-generate --video-data "Create a simple animation"
```

### Method 3: Using Python directly
```bash
python -m manim_generator.main --video-data "Create a simple animation"
```

### Method 4: Using installed command
```bash
# After pip install -e .
manim-generate --video-data "Create a simple animation"
```

## Common Command Examples

### Basic usage with video data file
```bash
uv run manim-generate --video-data-file video_data.txt
```

### Custom models and settings
```bash
uv run manim-generate \
  --video-data "Explain neural networks visually" \
  --manim-model "openrouter/anthropic/claude-sonnet-4" \
  --review-model "openrouter/anthropic/claude-sonnet-4" \
  --review-cycles 3 \
  --temperature 0.4
```

### Headless mode (minimal output)
```bash
uv run manim-generate \
  --video-data "Create animation" \
  --headless
```

### With custom output directory
```bash
uv run manim-generate \
  --video-data "Create animation" \
  --output-dir my_custom_output
```

### Using benchmark prompts
```bash
uv run manim-generate --video-data-file bench_prompts/llm_explainer.txt
```

### Show all options
```bash
uv run manim-generate --help
```

## Manual High-Quality Rendering

After a successful run, render at high quality:

```bash
# Navigate to output directory
cd output/<your_output_directory>

# Run manual render
uv run manim-render
# or
python -m manim_generator.cli
```

## Verification Commands

### Check Python version
```bash
python3 --version  # Should be 3.10+
```

### Check if dependencies are installed
```bash
which manim
which ffmpeg
which uv  # Optional
```

### Test installation
```bash
uv run python -m manim_generator --help
# or
python -m manim_generator.main --help
```

### Check environment variables
```bash
# macOS/Linux
cat .env

# Verify API key is set (don't show the actual key)
grep -q "OPENROUTER_API_KEY" .env && echo "API key configured" || echo "API key missing"
```

## Troubleshooting Commands

### Reinstall dependencies
```bash
# With uv
uv sync --reinstall

# With pip
pip install -e . --force-reinstall
```

### Check for Python issues
```bash
python3 --version
which python3
python3 -m pip --version
```

### Verify virtual environment
```bash
# Check if venv is activated
which python  # Should point to .venv/bin/python if activated

# Activate venv
source .venv/bin/activate
```

### Check system dependencies
```bash
manim --version
ffmpeg -version
```

### View logs
```bash
# Check output directory for logs
ls -la output/*/steps/*/logs.txt

# View a specific log
cat output/<output_dir>/steps/initial/logs.txt
```

## Project Structure Commands

### List project files
```bash
ls -la
```

### View source code structure
```bash
tree src/  # If tree is installed
# or
find src -type f -name "*.py" | head -20
```

### Check git status
```bash
git status
```

### View configuration
```bash
cat pyproject.toml
cat requirements.txt
```

## Environment Management

### Create new virtual environment (if not using uv)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

### Update dependencies
```bash
# With uv
uv sync

# With pip
pip install -e . --upgrade
```

### Export environment (for debugging)
```bash
env | grep -E "(OPENROUTER|OPENAI|ANTHROPIC)" | head -5
```

## All-in-One Setup Command

For a fresh clone, run these commands in order:

```bash
# 1. Navigate to project
cd /Users/aadityasingh/Documents/manim-generator

# 2. Install system deps (macOS)
brew install ffmpeg

# 3. Install uv (if not installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 4. Install Python deps
uv sync

# 5. Setup environment
cp .env.example .env
nano .env  # Add your API key

# 6. Test
uv run manim-generate --help
```

## Notes

- All commands assume you're in the project root directory: `/Users/aadityasingh/Documents/manim-generator`
- Replace `uv run` with `python -m manim_generator.main` if not using uv
- Always ensure `.env` file exists and contains valid API keys before running
- Use `--help` flag with any command to see available options


