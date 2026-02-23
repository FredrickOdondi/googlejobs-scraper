#!/bin/bash

# Google Jobs Scraper Startup Script

echo "🚀 Starting Google Jobs Scraper..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

echo ""
echo "✅ Dependencies installed!"
echo ""
echo "🌐 Starting server at http://localhost:8000"
echo "Press Ctrl+C to stop the server"
echo ""

# Start the server
python main.py
