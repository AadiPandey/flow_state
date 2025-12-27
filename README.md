# Flow State

A hands-free Spotify controller(currently) that uses hand gestures and face tracking to manage your music while you work. The system automatically pauses music when you're distracted and resumes when you're focused—helping you maintain deep work sessions.

## Features

### 🖐️ Hand Gesture Controls
- **☝️ One Finger**: Play music
- **✌️ Two Fingers** (hold 2s): Next track
- **🤟 Three Fingers**: Pause music
- **🖖 Four Fingers** (hold 2s): Previous track
- **🤏 Pinch & Hold**: Drag to adjust volume (vertical control)

### Smart Focus Detection
- **Auto-Pause**: Automatically pauses music when you look away or leave the screen
- **Smart Resume**: Waits 5 seconds for you to settle back before resuming (prevents false triggers)
- **Grace Period**: 1.5-second buffer before pausing (ignores quick glances away)
- **Task Tracking**: Set your focus task and track session time

### Visual Interface
- Real-time gesture feedback
- Live volume control slider
- Progress indicators for held gestures
- Session timer
- Focus status display

## Getting Started

### Prerequisites
- macOS (uses AppleScript for Spotify control)
- Python 3.7+
- Spotify desktop app installed and running
- Webcam

### Installation

#### Quick Setup (Recommended)

1. **Clone the repository**
```bash
git clone https://github.com/AadiPandey/flow_state.git
cd flow_state
```

2. **Run the setup script**
```bash
chmod +x setup.sh
./setup.sh
```

The script will automatically:
- Create a virtual environment
- Install all Python dependencies
- Download MediaPipe model files

#### Manual Setup

<details>
<summary>Click to expand manual installation steps</summary>

1. **Clone the repository**
```bash
git clone https://github.com/AadiPandey/flow_state.git
cd flow_state
```

2. **Create and activate virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install opencv-python mediapipe numpy
```

4. **Download MediaPipe models**

Download these two files and place them in the project root:
- [hand_landmarker.task](https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task)
- [face_landmarker.task](https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task)

```bash
# Quick download commands
curl -o hand_landmarker.task https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task

curl -o face_landmarker.task https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task
```

</details>

### Usage

#### Quick Run
```bash
./run.sh
```

#### Manual Run
1. **Start Spotify** on your Mac
2. **Activate virtual environment** (if not already active)
```bash
source venv/bin/activate
```
3. **Run the controller**
```bash
python main.py
```
4. **Set your task** (optional) when prompted
5. **Position yourself** in front of the webcam
5. **Use gestures** to control playback
6. Press **'q'** to quit

## Configuration

Adjust settings in [modules/config.py](modules/config.py):

```python
# Timing
COOLDOWN_ACTION = 1.5      # Seconds between gesture commands
HOLD_DURATION = 2.0        # Seconds to hold for next/prev track
SETTLING_TIME = 5.0        # Seconds to wait before auto-resume
GRACE_PERIOD = 1.5         # Seconds before auto-pause triggers

# Sensitivity
YAW_THRESHOLD = 0.35       # How far you can look away (lower = stricter)
PINCH_THRESHOLD = 0.05     # Pinch detection sensitivity
```

## Project Structure

```
spotify_controller/
├── main.py                 # Main application entry point
├── hand_landmarker.task    # MediaPipe hand detection model
├── face_landmarker.task    # MediaPipe face detection model
├── modules/
│   ├── config.py          # Configuration and constants
│   ├── spotify.py         # Spotify control via AppleScript
│   ├── state.py           # Application state management
│   ├── ui.py              # Visual interface rendering
│   └── vision.py          # Hand and face detection logic
└── README.md
```

## How It Works

1. **Vision Layer**: Uses MediaPipe to detect hand gestures and face orientation in real-time
2. **Logic Layer**: Processes gestures and focus state to determine actions
3. **Control Layer**: Sends commands to Spotify via AppleScript
4. **UI Layer**: Renders visual feedback with OpenCV

The focus detection uses head yaw (left/right rotation) to determine if you're looking at the screen. When you look away for more than 1.5 seconds, music auto-pauses. Upon returning, the system waits 5 seconds for you to settle before resuming.

## Troubleshooting

**Camera not working:**
- Check System Preferences → Security & Privacy → Camera
- Make sure Terminal/iTerm has camera access

**Spotify not responding:**
- Ensure Spotify desktop app is running
- Check that Spotify is not in a restricted state

**Gestures not detected:**
- Ensure good lighting
- Keep hand within camera frame
- Try adjusting `CONFIDENCE` in config.py

**Models not loading:**
- Verify `.task` files are in the root directory
- Check file names match exactly: `hand_landmarker.task` and `face_landmarker.task`

## Contributing

Feel free to open issues or submit pull requests with improvements!

## License

MIT License - feel free to use this project however you'd like.

## Credits

- Built with [MediaPipe](https://mediapipe.dev/) for gesture/face detection
- Uses [OpenCV](https://opencv.org/) for video processing
- macOS Spotify control via AppleScript

---

**Made with ❤️ to stop myself from getting distracted, ended up getting distracted by this for a whole day**
