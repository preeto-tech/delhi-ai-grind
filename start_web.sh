#!/bin/bash

# Start the web interface for manim-generator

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

echo "🌐 Starting Manim Generator Web Interface..."
echo ""
echo "📝 Open http://localhost:5000 in your browser"
echo "Press Ctrl+C to stop"
echo ""

# Check if uv is available
if command -v uv &> /dev/null; then
    uv run python web_interface.py
else
    # Check if virtual environment exists
    if [ -d ".venv" ]; then
        source .venv/bin/activate
        python web_interface.py
    else
        python web_interface.py
    fi
fi

