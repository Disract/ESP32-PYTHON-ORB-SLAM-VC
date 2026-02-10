# ESP32-PYTHON-ORB-SLAM-VC

This repository demonstrates a visual SLAM pipeline using an ESP32 camera module as the video source and a Python-based ORB feature tracking system on the host machine.

The project focuses on streaming live video from an ESP32 device, processing frames in Python, and performing ORB-based visual tracking and mapping concepts.

## Overview

The system consists of two main components:

1. An ESP32 camera firmware that streams video frames over the network.
2. A Python application that receives the stream, extracts ORB features, and performs visual tracking.

This is not a full implementation of ORB-SLAM2 or ORB-SLAM3. It is a custom experimental pipeline inspired by ORB-based visual SLAM techniques.

## Repository Structure
```
ESP32-PYTHON-ORB-SLAM-VC/
├── sketch_aug31a.ino
├── camera_index.h
└── final2.py
```

### File Descriptions

- `sketch_aug31a.ino`  
  Arduino firmware for the ESP32-CAM. Handles camera initialization and video streaming.

- `camera_index.h`  
  Camera pin configuration and hardware definitions for the ESP32 module.

- `final2.py`  
  Python script that connects to the ESP32 video stream, processes frames, and performs ORB-based feature detection and tracking.

## Requirements

### Hardware
- ESP32-CAM module
- USB-to-Serial adapter (for flashing)
- Host machine with Python support

### Software
- Arduino IDE with ESP32 board support
- Python 3.8+

### Python Dependencies
```bash
pip install opencv-python numpy
```

## Setup

### ESP32 Firmware
1. Open `sketch_aug31a.ino` in the Arduino IDE.
2. Select the correct ESP32 board and port.
3. Configure Wi-Fi credentials inside the sketch if required.
4. Flash the firmware to the ESP32-CAM.
5. Note the IP address assigned to the ESP32.

### Python Client
1. Open `final2.py`.
2. Update the ESP32 stream URL or IP address.
3. Run the script:
```bash
python final2.py
```

## Functionality
- Connects to a live ESP32 camera stream
- Captures frames in real time
- Extracts ORB features
- Performs basic visual tracking and visualization

## Limitations
- No loop closure
- No global map optimization
- No multi-threaded SLAM backend
- Performance is limited by ESP32 stream quality and network latency

This project is intended for experimentation and learning, not production robotics use.

## Output
- Real-time visualization of ORB feature tracking
- Optional video recordings or GIFs can be generated externally

## Notes
- ESP32 video streams are low resolution and compressed; results may vary.
- For full SLAM capabilities, refer to established C++ implementations such as ORB-SLAM2 or ORB-SLAM3.

## License
Specify a license before redistribution.
