# 🎯 Object Tracker (Color Segmentation) using OpenCV
A real-time object tracking tool built with OpenCV that uses color segmentation to detect and track objects based on their color.
You can dynamically adjust the Hue, Saturation, and Value (HSV) parameters via on-screen trackbars to fine-tune color detection using your webcam.

## 📸 Overview
This project captures live video from a webcam and allows you to isolate objects of a specific color range using HSV color segmentation.
By adjusting trackbars, you can tune color thresholds in real time to detect and track objects accurately.

## 🔧 Features
🎥 Real-time webcam capture

🎨 HSV color segmentation

🖱️ Interactive trackbars for fine-tuning detection

🪄 Displays three windows:

Original: Live camera feed

Mask: Binary image of detected color regions

Result: Original image with detected color overlay

## 🧩 Repository Structure
. 

├── .idea/ # IDE configuration files (optional) 

├── Requirements.txt # Python dependencies 

└── main.py # Main script for color-based tracking 

## 🛠️ Installation
1. Clone the repository
git clone https://github.com/alim0jahed/object-tracker.git cd object-tracker 
2. Create a virtual environment (optional)
python3 -m venv venv source venv/bin/activate # macOS / Linux venv\Scripts\activate # Windows 
3. Install dependencies
pip install -r Requirements.txt 
Required packages:
opencv-python
numpy

## ▶️ Usage
Run the project with:

python main.py 

Once launched:

Adjust the Hue, Saturation, and Value sliders to target your object’s color.

The mask window will display white areas where the target color is detected.

The result window shows the tracked object on the original video feed.

Press q to quit the program.
