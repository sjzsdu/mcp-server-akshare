#!/bin/bash

# AkShare MCP Server Setup Script

echo "=== Setting up AkShare MCP Server ==="

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is required but not found"
    exit 1
fi

echo "✓ Python 3 found"

# Install dependencies
echo "Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed successfully"
else
    echo "✗ Failed to install dependencies"
    exit 1
fi

# Make scripts executable
chmod +x main.py
chmod +x test.py

echo "✓ Scripts made executable"

# Run tests
echo "Running tests..."
python3 test.py

if [ $? -eq 0 ]; then
    echo "✓ Tests passed"
else
    echo "✗ Tests failed"
    exit 1
fi

echo ""
echo "=== Setup Complete! ==="
echo ""
echo "To start the server:"
echo "  python3 main.py"
echo ""
echo "To configure with Claude Desktop, add this to your config:"
echo "  $(cat mcp-config.json)"
echo ""
