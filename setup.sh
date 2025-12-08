#!/bin/bash

echo "🚀 Setting up Ideafy-Ai CLI..."
echo ""

# Remove old broken virtual environment
if [ -d ".venv" ]; then
    echo "Removing old virtual environment..."
    rm -rf .venv
fi

# Check if python3-venv is available
if ! python3 -m venv --help &> /dev/null; then
    echo "❌ Error: python3-venv is not installed."
    echo "Please run: sudo apt install python3-venv python3-pip"
    exit 1
fi

# Create new virtual environment
echo "Creating new virtual environment..."
python3 -m venv .venv

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install package in editable mode
echo "Installing Ideafy-Ai CLI..."
pip install -e .

echo ""
echo "✅ Setup complete!"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "To use Ideafy-Ai, you have 2 options:"
echo ""
echo "OPTION 1 (Recommended): Always activate the virtual environment first"
echo "  source .venv/bin/activate"
echo "  ideafy --list-patterns"
echo "  ideafy summarize \"your text\""
echo ""
echo "OPTION 2: Use the run script (no activation needed)"
echo "  ./run_ideafy.sh --list-patterns"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
