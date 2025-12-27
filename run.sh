#!/bin/bash

# Quick run script for Flow State

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run ./setup.sh first."
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if models exist
if [ ! -f "hand_landmarker.task" ] || [ ! -f "face_landmarker.task" ]; then
    echo "❌ MediaPipe models not found. Please run ./setup.sh first."
    exit 1
fi

# Run the application
echo "🎵 Starting Flow State..."
python main.py
