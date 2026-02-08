#!/bin/bash

# Run RQ workers

echo "🔧 Starting Manim Video Generation Workers..."
echo ""

# Check Python version
PYTHON_CMD="python3"
if command -v python3.11 &> /dev/null; then
    PYTHON_CMD="python3.11"
    echo "✓ Using Python 3.11"
elif command -v python3.10 &> /dev/null; then
    PYTHON_CMD="python3.10"
    echo "✓ Using Python 3.10"
else
    PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
    echo "⚠️  Using Python $PYTHON_VERSION"
    echo "⚠️  Python 3.10+ recommended. Install with: brew install python@3.11"
fi

# Load environment variables
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

# Check if Redis is running
if ! redis-cli ping &> /dev/null; then
    echo "❌ Redis is not running. Please start Redis first."
    echo "   macOS: brew services start redis"
    echo "   Linux: sudo systemctl start redis-server"
    exit 1
fi

echo "✓ Redis is running"
echo "✓ Starting workers..."
echo ""

# Run workers (you can run multiple workers in parallel)
$PYTHON_CMD worker.py
