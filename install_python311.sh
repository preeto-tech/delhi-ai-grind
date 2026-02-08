#!/bin/bash

# Install Python 3.11 and set up the environment

echo "🐍 Installing Python 3.11..."
echo ""

# Check if Homebrew is installed
if ! command -v brew &> /dev/null; then
    echo "❌ Homebrew not found. Please install Homebrew first:"
    echo "   /bin/bash -c \"\$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\""
    exit 1
fi

# Install Python 3.11
echo "Installing Python 3.11 via Homebrew..."
brew install python@3.11

# Verify installation
if command -v python3.11 &> /dev/null; then
    echo "✓ Python 3.11 installed successfully"
    python3.11 --version
else
    echo "❌ Python 3.11 installation failed"
    exit 1
fi

echo ""
echo "Installing dependencies with Python 3.11..."

# Install dependencies
python3.11 -m pip install --upgrade pip
python3.11 -m pip install flask flask-cors redis rq
python3.11 -m pip install rich manim litellm opencv-python python-dotenv

echo ""
echo "✅ Setup complete!"
echo ""
echo "Now use python3.11 instead of python3:"
echo "  python3.11 api_server.py"
echo "  python3.11 worker.py"
echo ""
