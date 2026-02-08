#!/bin/bash

# Simple wrapper script to run manim-generate
# Usage: ./run.sh "Your video description here"
# Or: ./run.sh --video-data-file video_data.txt

set -e

# Set up environment variables for macOS
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
if [[ "$OSTYPE" == "darwin"* ]]; then
    export PKG_CONFIG_PATH="/opt/homebrew/lib/pkgconfig:/usr/local/lib/pkgconfig:$PKG_CONFIG_PATH"
fi

# Check if we're in the right directory
if [ ! -f "pyproject.toml" ]; then
    echo "Error: Please run this script from the project root directory"
    exit 1
fi

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "Warning: .env file not found. Creating from template..."
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo "Created .env file. Please edit it and add your API keys!"
        exit 1
    else
        echo "Error: .env.example not found. Please create .env manually."
        exit 1
    fi
fi

# Check if uv is available
if command -v uv &> /dev/null; then
    echo "Using uv to run manim-generate..."
    uv run manim-generate "$@"
else
    echo "Using Python to run manim-generate..."
    # Check if virtual environment exists
    if [ -d ".venv" ]; then
        source .venv/bin/activate
        manim-generate "$@"
    else
        python -m manim_generator.main "$@"
    fi
fi


