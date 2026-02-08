#!/bin/bash

# Run the API server

echo "🚀 Starting Manim Video Generation API..."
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
echo ""

# Set default port if not set
export API_PORT=${API_PORT:-5001}
echo "Starting API on port $API_PORT"
echo ""

# Run the API server
$PYTHON_CMD api_server.py
