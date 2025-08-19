#!/bin/bash

# Build and publish script for mcp-server-akshare

set -e

echo "=== Building and Publishing mcp-server-akshare ==="

# Check if we're in the right directory
if [ ! -f "pyproject.toml" ]; then
    echo "Error: pyproject.toml not found. Please run this script from the project root."
    exit 1
fi

# Install build dependencies
echo "Installing build dependencies..."
pip install build twine

# Clean previous builds
echo "Cleaning previous builds..."
rm -rf dist/ build/ *.egg-info/

# Build the package
echo "Building package..."
python -m build

# Check the package
echo "Checking package..."
twine check dist/*

echo "Package built successfully!"
echo ""
echo "Files created:"
ls -la dist/

echo ""
echo "=== Next Steps ==="
echo ""
echo "1. Test upload to TestPyPI (recommended first):"
echo "   twine upload --repository-url https://test.pypi.org/legacy/ dist/*"
echo ""
echo "2. Production upload to PyPI:"
echo "   twine upload dist/*"
echo ""
echo "3. After publishing, users can install with:"
echo "   pip install mcp-server-akshare"
echo "   uvx mcp-server-akshare"
echo ""
echo "4. Configure in MCP clients:"
echo '   {"command": "uvx", "args": ["mcp-server-akshare"]}'
