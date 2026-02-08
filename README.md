# AI-Powered Manim Video Generator

An intelligent system that automatically generates educational and explanatory videos using AI and the Manim animation library. The system uses Large Language Models (LLMs) to create, review, and refine animated video code, producing high-quality visual content with optional narration.

## What is This Project?

This project automates the creation of animated educational videos. You provide a text description (e.g., "Explain the Pythagorean theorem"), and the system:

1. **Generates Manim Code**: Uses an LLM to write Python code for the Manim animation library
2. **Reviews & Refines**: Another LLM reviews the code, checks for errors, and suggests improvements
3. **Renders Video**: Executes the code to create animated video scenes
4. **Adds Narration** (optional): Generates synchronized audio narration using text-to-speech
5. **Produces Final Video**: Combines everything into a polished educational video

The system uses an iterative review process where the code is tested, reviewed, and improved multiple times until it produces a working video.

## Key Features

- **AI-Powered Code Generation**: Automatically creates Manim animation code from natural language descriptions
- **Intelligent Review System**: Multi-cycle review process that fixes errors and improves visual quality
- **Multi-Model Support**: Works with various LLM providers (OpenAI, Anthropic, Google, etc.) via LiteLLM
- **Optional Audio Narration**: Generates synchronized voice narration using multiple TTS providers
- **Visual Feedback**: Uses vision-capable models to review rendered frames and improve animations
- **Flexible Configuration**: Extensive command-line options for customization

## Quick Start

**New to the project?** Run the automated setup script:

```bash
./setup.sh
```

This will check dependencies, install Python packages, and create the `.env` file.

For detailed manual setup, see [QUICKSTART.md](QUICKSTART.md) or continue reading below.

## Installation

### 1. Install the project

Navigate to the project directory and install dependencies.

With `uv` (recommended):

```bash
uv sync
```

Or using pip directly:

```bash
pip install -e .
```

### 2. Install System Dependencies

Install ffmpeg and, if you plan to render LaTeX, a LaTeX distribution.

**Windows** (using Chocolatey):

```bash
choco install ffmpeg
choco install miktex
```

**macOS** (using Homebrew):

```bash
brew install ffmpeg
brew install --cask mactex
```

**Linux** (Debian/Ubuntu):

```bash
sudo apt-get update
sudo apt-get install ffmpeg texlive texlive-latex-extra texlive-fonts-extra texlive-science
```

### 3. Configure Environment Variables

Create a `.env` file from the provided template:

```bash
cp .env.example .env
```

Then edit `.env` and add your API keys. Providers available via OpenRouter are supported through LiteLLM.

## Usage

### Basic Usage

With uv (recommended):

```bash
uv run manim-generate --video-data "Explain the Pythagorean theorem"
```

Or if you've activated the virtual environment:

```bash
source .venv/bin/activate
manim-generate --video-data "Explain the Pythagorean theorem"
```

Or using Python directly:

```bash
python -m manim_generator.main --video-data "Explain the Pythagorean theorem"
```

### Interactive Mode

For a guided experience:

```bash
uv run manim-interactive
```

### Web Interface

Launch a web-based interface:

```bash
uv run manim-web
```

### CLI Arguments

The script supports extensive command-line arguments:

#### Video Data Input

| Argument            | Description                                        | Default          |
| ------------------- | -------------------------------------------------- | ---------------- |
| `--video-data`      | Description of the video to generate (text string) | -                |
| `--video-data-file` | Path to file containing video description          | "video_data.txt" |

#### Model Configuration

| Argument         | Description                                                                              | Default                                |
| ---------------- | ---------------------------------------------------------------------------------------- | -------------------------------------- |
| `--manim-model`  | Model to use for generating Manim code                                                   | "gemini/gemini-2.5-flash"              |
| `--review-model` | Model to use for reviewing code                                                          | "gemini/gemini-2.5-flash"              |
| `--streaming`    | Enable streaming responses from the model                                                | False                                  |
| `--temperature`  | Temperature for the LLM Model                                                            | 0.4                                    |
| `--force-vision` | Adds images to the review process, regardless if LiteLLM reports vision is not supported | -                                      |
| `--provider`     | Specific provider to use for OpenRouter requests (e.g., 'anthropic', 'openai')           | -                                      |

#### Process Configuration

| Argument                  | Description                                                                                 | Default                                        |
| ------------------------- | ------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| `--review-cycles`         | Number of review cycles to perform                                                          | 4                                              |
| `--manim-logs`            | Show Manim execution logs                                                                   | False                                          |
| `--output-dir`            | Directory for generated artifacts (overrides auto-naming)                                   | Auto (e.g., `model_description_20250101_120000`) |
| `--success-threshold`     | Percentage of scenes that must render successfully to trigger enhanced visual review mode   | 100                                            |
| `--frame-extraction-mode` | Frame extraction mode: highest_density (single best frame) or fixed_count (multiple frames) | "highest_density"                              |
| `--frame-count`           | Number of frames to extract when using fixed_count mode                                     | 3                                              |
| `--scene-timeout`         | Maximum seconds allowed for a single scene render (set to 0 to disable)                     | 120                                            |
| `--headless`              | Suppress most output and show only a single progress bar                                    | False                                          |

#### Audio Generation (Optional)

| Argument              | Description                                                      | Default   |
| --------------------- | ---------------------------------------------------------------- | --------- |
| `--enable-audio`      | Enable audio generation with narration (requires TTS API key)    | False     |
| `--tts-provider`     | TTS provider (openai/google/azure/elevenlabs/system)            | "openai"  |
| `--tts-voice`         | TTS voice to use (provider-specific)                             | "alloy"   |
| `--tts-model`         | TTS model to use (provider-specific)                             | "tts-1"   |
| `--audio-model`       | LLM model for narration script generation (defaults to manim-model) | -         |
| `--audio-temperature` | Temperature for narration script generation                       | 0.7       |
| `--audio-speed`       | Audio speed multiplier (1.0 = normal)                            | 1.0       |

#### Reasoning Tokens Configuration

| Argument                 | Description                                                                                  | Default |
| ------------------------ | -------------------------------------------------------------------------------------------- | ------- |
| `--reasoning-effort`     | Reasoning effort level for OpenAI-style models (choices: "minimal", "low", "medium", "high") | -       |
| `--reasoning-max-tokens` | Maximum tokens for reasoning (Anthropic-style)                                               | -       |
| `--reasoning-exclude`    | Exclude reasoning tokens from response (model still uses reasoning internally)               | -       |

> Note: You cannot use both `--reasoning-effort` and `--reasoning-max-tokens` at the same time.

### Examples

**Basic video generation:**

```bash
uv run manim-generate --video-data "Explain the concept of neural networks with visual examples"
```

**With custom models and review cycles:**

```bash
uv run manim-generate \
  --video-data "Explain quantum mechanics" \
  --manim-model "gemini/gemini-2.5-flash" \
  --review-model "gemini/gemini-2.5-flash" \
  --review-cycles 3
```

**With audio narration:**

```bash
uv run manim-generate \
  --video-data "Explain the Pythagorean theorem" \
  --enable-audio \
  --tts-provider openai \
  --tts-voice alloy
```

**Using a file for video description:**

```bash
uv run manim-generate --video-data-file bench_prompts/llm_explainer.txt
```

**Headless mode (minimal output):**

```bash
uv run manim-generate --video-data "Create a simple animation" --headless
```

## How It Works

1. **Code Generation**: An LLM analyzes your video description and generates Manim Python code
2. **Initial Execution**: The code is executed to render test frames
3. **Review Cycles**: Another LLM reviews the code and rendered frames, identifying errors and suggesting improvements
4. **Iterative Refinement**: The code is revised based on feedback, tested again, and improved over multiple cycles
5. **Final Rendering**: Once the code works correctly, it's rendered at high quality
6. **Audio Generation** (optional): If enabled, narration is generated and synchronized with the video

## Project Structure

- `src/manim_generator/` - Main source code
  - `main.py` - CLI entry point
  - `workflow.py` - Core workflow orchestration
  - `utils/` - Utility modules (LLM, rendering, audio, etc.)
- `prompts/` - Prompt templates for LLM interactions
- `output/` - Generated videos and artifacts
- `bench_prompts/` - Example prompts for testing
- `video_data.txt` - Default video description file

## Audio Generation

The system includes advanced audio generation capabilities:

- **Script Generation**: LLM creates scene-by-scene narration scripts
- **Text-to-Speech**: Multiple TTS providers supported (OpenAI, Google, Azure, ElevenLabs, System)
- **Synchronization**: Audio is precisely timed to match video scenes
- **Quality Control**: Automatic speed adjustment to match scene durations

See [docs/AUDIO_ARCHITECTURE.md](docs/AUDIO_ARCHITECTURE.md) for detailed documentation.

## Configuration

### Environment Variables

Required API keys (add to `.env` file):

- `OPENROUTER_API_KEY` - For OpenRouter model access
- `OPENAI_API_KEY` - For OpenAI TTS (if using OpenAI audio)
- `ELEVENLABS_API_KEY` - For ElevenLabs TTS (if using ElevenLabs)
- `AZURE_SPEECH_KEY` - For Azure TTS (if using Azure)
- `GOOGLE_APPLICATION_CREDENTIALS` - For Google Cloud TTS (if using Google)

### Model Support

The system works with any LLM provider supported by LiteLLM, including:
- OpenAI (GPT models)
- Anthropic (Claude models)
- Google (Gemini models)
- And many others via OpenRouter

## Contributing

Focus areas include prompt improvements, review loop refinements, code quality, and new features or optimizations.

### Known Issues

- **Streaming**: Current streaming implementation does not provide syntax highlighting
- **Prompting / environment setup**: The selected LLM version may not match the local installation

## Documentation

- [QUICKSTART.md](QUICKSTART.md) - Detailed setup and usage guide
- [AGENTS.md](AGENTS.md) - Development guidelines and architecture
- [docs/AUDIO_ARCHITECTURE.md](docs/AUDIO_ARCHITECTURE.md) - Audio generation system documentation

## License

MIT License
