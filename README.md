# 🖐️ Hand Gesture Control System

A real-time hand gesture recognition system built using **MediaPipe** and **OpenCV**, allowing users to control system actions like volume and media playback using simple hand gestures via webcam.


## Features

* Real-time hand tracking using MediaPipe
* Gesture classification (Fist, Open Palm, Thumbs Up)
* Control system actions:

  * ✊ Fist → Play/Pause
  * 👍 Thumbs Up → Volume Up
  * 🖐️ Open Palm → Volume Down
* Smooth detection with cooldown handling
* Live webcam interface



##  Technologies Used

* Python
* OpenCV
* MediaPipe
* PyAutoGUI



##  Project Structure

```
hand-gesture-control-system/
│
├── gesture_control.py   # Main script
├── README.md            # Project documentation
```



##  Installation

### 1. Clone the repository

```
git clone https://github.com/your-username/hand-gesture-control-system.git
cd hand-gesture-control-system
```

### 2. Install dependencies

```
pip install mediapipe==0.10.9 opencv-python pyautogui numpy
```



##  How to Run

```
python gesture_control.py
```

* Press **Q** to exit the webcam window.



##  How It Works

* MediaPipe detects 21 hand landmarks.
* Finger positions are analyzed to determine gesture.
* Each gesture is mapped to a system action using PyAutoGUI.


##  Future Improvements

* Add AI-based gesture classification (CNN model)
* Mouse control using hand tracking
* Improved gesture accuracy and smoothing
* Custom gesture training





