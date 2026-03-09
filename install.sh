#!/bin/bash
# Installation script for Repository Indexer

set -e

echo "🚀 Repository Indexer Setup"
echo "============================"

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
else
    echo "✓ Virtual environment already exists"
fi

# Activate and install dependencies
echo "📦 Installing dependencies..."
source venv/bin/activate
pip install --upgrade pip
pip install -e .

echo ""
echo "✅ Installation complete!"
echo ""
echo "Next steps:"
echo "  1. Add .env with VOYAGE_API_KEY=your_key (or export it)"
echo "  2. Start Qdrant: docker-compose up -d"
echo "  3. Run from anywhere (with venv activated):"
echo "       index /path/to/repository"
echo "     Or: python indexer.py /path/to/repository"
echo ""
echo "The 'index' command uses the .env in this directory first."
echo ""
