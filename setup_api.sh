#!/bin/bash

# Setup script for Manim Video Generation API

set -e

echo "🚀 Setting up Manim Video Generation API..."
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if running on macOS or Linux
if [[ "$OSTYPE" == "darwin"* ]]; then
    OS="macos"
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    OS="linux"
else
    echo -e "${RED}❌ Unsupported operating system${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Detected OS: $OS${NC}"

# Check Python version
echo ""
echo "Checking Python version..."
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
REQUIRED_VERSION="3.10"

if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$REQUIRED_VERSION" ]; then
    echo -e "${RED}❌ Python 3.10+ required. Current version: $PYTHON_VERSION${NC}"
    echo "Install with: brew install python@3.11 (macOS) or apt-get install python3.11 (Linux)"
    exit 1
fi

echo -e "${GREEN}✓ Python version: $PYTHON_VERSION${NC}"

# Check Redis
echo ""
echo "Checking Redis..."
if command -v redis-server &> /dev/null; then
    echo -e "${GREEN}✓ Redis is installed${NC}"
else
    echo -e "${YELLOW}⚠ Redis not found. Installing...${NC}"
    if [ "$OS" == "macos" ]; then
        brew install redis
    else
        sudo apt-get update && sudo apt-get install -y redis-server
    fi
fi

# Check if Redis is running
if redis-cli ping &> /dev/null; then
    echo -e "${GREEN}✓ Redis is running${NC}"
else
    echo -e "${YELLOW}⚠ Starting Redis...${NC}"
    if [ "$OS" == "macos" ]; then
        brew services start redis
    else
        sudo systemctl start redis-server
    fi
    sleep 2
fi

# Check ffmpeg
echo ""
echo "Checking ffmpeg..."
if command -v ffmpeg &> /dev/null; then
    echo -e "${GREEN}✓ ffmpeg is installed${NC}"
else
    echo -e "${YELLOW}⚠ ffmpeg not found. Installing...${NC}"
    if [ "$OS" == "macos" ]; then
        brew install ffmpeg
    else
        sudo apt-get update && sudo apt-get install -y ffmpeg
    fi
fi

# Install Python dependencies
echo ""
echo "Installing Python dependencies..."
if [ -f "requirements-api.txt" ]; then
    pip3 install -r requirements-api.txt
    echo -e "${GREEN}✓ Dependencies installed${NC}"
else
    echo -e "${RED}❌ requirements-api.txt not found${NC}"
    exit 1
fi

# Check .env file
echo ""
echo "Checking environment configuration..."
if [ ! -f ".env" ]; then
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo -e "${YELLOW}⚠ Created .env file from .env.example${NC}"
        echo -e "${YELLOW}⚠ Please edit .env and add your API keys${NC}"
    else
        echo -e "${RED}❌ .env.example not found${NC}"
        exit 1
    fi
else
    echo -e "${GREEN}✓ .env file exists${NC}"
fi

# Check API keys
if grep -q "your_api_key_here" .env || ! grep -q "OPENROUTER_API_KEY" .env; then
    echo -e "${YELLOW}⚠ Please configure your API keys in .env file${NC}"
fi

# Create directories
echo ""
echo "Creating directories..."
mkdir -p generated_videos
mkdir -p output
echo -e "${GREEN}✓ Directories created${NC}"

# Make scripts executable
echo ""
echo "Making scripts executable..."
chmod +x run_api.sh 2>/dev/null || true
chmod +x run_worker.sh 2>/dev/null || true
chmod +x test_api.sh 2>/dev/null || true
echo -e "${GREEN}✓ Scripts are executable${NC}"

echo ""
echo -e "${GREEN}✅ Setup complete!${NC}"
echo ""
echo "Next steps:"
echo "1. Edit .env file and add your API keys"
echo "2. Start the API server: ./run_api.sh"
echo "3. Start workers (in another terminal): ./run_worker.sh"
echo "4. Test the API: ./test_api.sh"
echo ""
echo "Or use Docker:"
echo "  docker-compose up -d"
echo ""
