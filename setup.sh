#!/bin/bash

# Setup script for manim-generator
# This script checks and installs all required dependencies

set -e  # Exit on error

echo "🚀 Setting up manim-generator..."
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Python version
echo "📋 Checking Python version..."
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)

if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 10 ]); then
    echo -e "${RED}❌ Python 3.10+ is required. Found Python $PYTHON_VERSION${NC}"
    echo "Please install Python 3.10 or higher:"
    echo "  macOS: brew install python@3.11"
    echo "  Or download from: https://www.python.org/downloads/"
    exit 1
else
    echo -e "${GREEN}✓ Python $PYTHON_VERSION found${NC}"
fi

# Check for uv (preferred package manager)
echo ""
echo "📦 Checking for uv (preferred package manager)..."
# Add common uv installation paths to PATH
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
if command -v uv &> /dev/null; then
    echo -e "${GREEN}✓ uv is installed${NC}"
    USE_UV=true
else
    echo -e "${YELLOW}⚠ uv not found. Will use pip instead.${NC}"
    echo "  To install uv: curl -LsSf https://astral.sh/uv/install.sh | sh"
    USE_UV=false
fi

# Check for ffmpeg
echo ""
echo "🎬 Checking for ffmpeg..."
if command -v ffmpeg &> /dev/null; then
    echo -e "${GREEN}✓ ffmpeg is installed${NC}"
else
    echo -e "${RED}❌ ffmpeg is not installed${NC}"
    echo "Please install ffmpeg:"
    echo "  macOS: brew install ffmpeg"
    echo "  Linux: sudo apt-get install ffmpeg"
    echo "  Windows: choco install ffmpeg"
    exit 1
fi

# Check for manim (will be installed via pip/uv)
echo ""
echo "🎨 Checking for manim..."
if command -v manim &> /dev/null; then
    echo -e "${GREEN}✓ manim is installed${NC}"
    MANIM_INSTALLED=true
else
    echo -e "${YELLOW}⚠ manim not found. Will be installed with dependencies.${NC}"
    MANIM_INSTALLED=false
fi

# Check for pkg-config and cairo (required for pycairo on macOS)
echo ""
echo "🔧 Checking for build dependencies..."
if command -v pkg-config &> /dev/null || command -v pkgconf &> /dev/null; then
    echo -e "${GREEN}✓ pkg-config found${NC}"
    # Set PKG_CONFIG_PATH for Homebrew on macOS
    if [[ "$OSTYPE" == "darwin"* ]]; then
        export PKG_CONFIG_PATH="/opt/homebrew/lib/pkgconfig:/usr/local/lib/pkgconfig:$PKG_CONFIG_PATH"
    fi
else
    echo -e "${YELLOW}⚠ pkg-config not found. Installing...${NC}"
    if [[ "$OSTYPE" == "darwin"* ]]; then
        if command -v brew &> /dev/null; then
            brew install pkg-config cairo 2>/dev/null || echo -e "${YELLOW}⚠ Could not install pkg-config automatically. Please run: brew install pkg-config cairo${NC}"
            export PKG_CONFIG_PATH="/opt/homebrew/lib/pkgconfig:/usr/local/lib/pkgconfig:$PKG_CONFIG_PATH"
        else
            echo -e "${RED}❌ Homebrew not found. Please install pkg-config and cairo manually.${NC}"
        fi
    fi
fi

# Install Python dependencies
echo ""
echo "📚 Installing Python dependencies..."
if [ "$USE_UV" = true ]; then
    echo "Using uv to install dependencies..."
    # Ensure PATH includes uv location and PKG_CONFIG_PATH is set
    export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
    if [[ "$OSTYPE" == "darwin"* ]]; then
        export PKG_CONFIG_PATH="/opt/homebrew/lib/pkgconfig:/usr/local/lib/pkgconfig:$PKG_CONFIG_PATH"
    fi
    uv sync
    echo -e "${GREEN}✓ Dependencies installed with uv${NC}"
    echo ""
    echo "To activate the virtual environment, run:"
    echo "  source .venv/bin/activate"
    echo ""
    echo "Or use uv run for commands:"
    echo "  uv run manim-generate --help"
else
    echo "Using pip to install dependencies..."
    pip install -e .
    echo -e "${GREEN}✓ Dependencies installed with pip${NC}"
fi

# Check for .env file
echo ""
echo "🔐 Checking for .env file..."
if [ -f .env ]; then
    echo -e "${GREEN}✓ .env file exists${NC}"
else
    echo -e "${YELLOW}⚠ .env file not found${NC}"
    if [ -f .env.example ]; then
        echo "Creating .env from .env.example..."
        cp .env.example .env
        echo -e "${GREEN}✓ Created .env file${NC}"
        echo -e "${YELLOW}⚠ Please edit .env and add your API keys!${NC}"
    else
        echo -e "${YELLOW}⚠ .env.example not found. Creating basic .env template...${NC}"
        cat > .env << EOF
# OpenRouter API Key
# Get your API key from: https://openrouter.ai/keys
OPENROUTER_API_KEY=your_api_key_here

# Alternative: Use other LiteLLM supported providers
# OPENAI_API_KEY=your_openai_key_here
# ANTHROPIC_API_KEY=your_anthropic_key_here
EOF
        echo -e "${GREEN}✓ Created .env file${NC}"
        echo -e "${YELLOW}⚠ Please edit .env and add your API keys!${NC}"
    fi
fi

# Verify installation
echo ""
echo "🔍 Verifying installation..."
if [ "$USE_UV" = true ]; then
    if uv run python -m manim_generator --help &> /dev/null; then
        echo -e "${GREEN}✓ Installation verified!${NC}"
    else
        echo -e "${YELLOW}⚠ Installation may have issues. Try running manually.${NC}"
    fi
else
    if python -m manim_generator --help &> /dev/null; then
        echo -e "${GREEN}✓ Installation verified!${NC}"
    else
        echo -e "${YELLOW}⚠ Installation may have issues. Try running manually.${NC}"
    fi
fi

# Final instructions
echo ""
echo -e "${GREEN}✅ Setup complete!${NC}"
echo ""
echo "Next steps:"
echo "1. Edit .env file and add your API keys"
echo "2. Run the generator:"
if [ "$USE_UV" = true ]; then
    echo "   uv run manim-generate --video-data \"Your video description here\""
    echo ""
    echo "   Or activate the virtual environment first:"
    echo "   source .venv/bin/activate"
    echo "   manim-generate --video-data \"Your video description here\""
else
    echo "   python -m manim_generator.main --video-data \"Your video description here\""
    echo ""
    echo "   Or use the installed command:"
    echo "   manim-generate --video-data \"Your video description here\""
fi
echo ""
echo "For more options, run:"
if [ "$USE_UV" = true ]; then
    echo "   uv run manim-generate --help"
else
    echo "   python -m manim_generator.main --help"
fi
echo ""


