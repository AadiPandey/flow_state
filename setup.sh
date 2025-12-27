#!/bin/bash

echo "🎵 Flow State Setup Script"
echo "=========================="
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7+ first."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv
echo "✓ Virtual environment created"
echo ""

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Install dependencies
echo "📥 Installing Python dependencies..."
pip install --upgrade pip
pip install opencv-python mediapipe numpy
echo "✓ Dependencies installed"
echo ""

# Download MediaPipe models
echo "🤖 Downloading MediaPipe models..."

if [ ! -f "hand_landmarker.task" ]; then
    echo "  Downloading hand_landmarker.task..."
    curl -L -o hand_landmarker.task https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task
    echo "  ✓ hand_landmarker.task downloaded"
else
    echo "  ✓ hand_landmarker.task already exists"
fi

if [ ! -f "face_landmarker.task" ]; then
    echo "  Downloading face_landmarker.task..."
    curl -L -o face_landmarker.task https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task
    echo "  ✓ face_landmarker.task downloaded"
else
    echo "  ✓ face_landmarker.task already exists"
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "To run the application:"
echo "  1. Make sure Spotify is running"
echo "  2. Activate the virtual environment: source venv/bin/activate"
echo "  3. Run: python main.py"
echo ""
echo "Or simply run: ./run.sh"
