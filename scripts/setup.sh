#!/bin/bash
# Development Setup Script

set -e

echo "=== Arknights Logistics Skills API - Setup Script ==="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

echo "Python version:"
python3 --version
echo ""

# Install dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Install Playwright browsers
echo "Installing Playwright browsers..."
playwright install
echo "✓ Playwright browsers installed"
echo ""

echo "=== Setup Complete ==="
echo ""
echo "To start the development server, run:"
echo "  python -m uvicorn app.main:app --reload"
echo ""
echo "Or use the Makefile:"
echo "  make dev"
