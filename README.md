# 🚁 AI-Driven UAV Wireless Network Analyzer
### Autonomous Dead Zone Detection, Rogue Access Point Identification and Intelligent UAV Navigation using Computer Vision & Artificial Intelligence

![Python](https://img.shields.io/badge/Python-3.12-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green)
![Pygame](https://img.shields.io/badge/Pygame-2.6-orange)
![NumPy](https://img.shields.io/badge/NumPy-Latest-blue)
![SciPy](https://img.shields.io/badge/SciPy-Latest-success)
![License](https://img.shields.io/badge/License-MIT-red)

---

## 📌 Project Overview

The **AI-Driven UAV Wireless Network Analyzer** is an intelligent autonomous aerial surveillance and wireless communication analysis platform that combines **Artificial Intelligence**, **Computer Vision**, **Graph Theory**, **Cyber Security**, and **Wireless Networking** to perform real-time inspection of communication infrastructure.

The system accepts **Google Maps or satellite imagery** as the operational environment, automatically identifies physical obstacles using computer vision, constructs obstacle boundaries using the **Convex Hull Algorithm**, generates an occupancy grid, computes an obstacle-free flight trajectory using the **A\* Search Algorithm**, and autonomously surveys the region.

During navigation, the UAV continuously performs wireless communication analysis by measuring Received Signal Strength (RSS), generating dynamic heat maps, identifying communication dead zones, and detecting rogue wireless access points.

The project demonstrates how AI-powered UAVs can be used for intelligent wireless infrastructure monitoring, cybersecurity assessment, military reconnaissance, smart city management, disaster response, and future 5G/6G communication systems.

---

# 🎯 Objectives

The major objectives of this project are:

- Develop an autonomous UAV navigation system
- Detect physical obstacles from satellite imagery
- Generate Convex Hull boundaries
- Construct occupancy grid maps
- Generate obstacle-free flight paths
- Survey the complete operational region
- Generate RSS heat maps
- Detect communication dead zones
- Detect rogue (fake) access points
- Visualize the complete mission in real time
- Build a scalable AI-enabled surveillance platform

---

# ✨ Key Features

## 🛰 Computer Vision

✔ Automatic obstacle detection

✔ Contour extraction

✔ Image segmentation

✔ Binary thresholding

✔ Convex Hull generation

✔ Occupancy Grid Mapping

---

## 🚁 Autonomous UAV Navigation

✔ A* Search Algorithm

✔ Intelligent obstacle avoidance

✔ Coverage path generation

✔ Waypoint navigation

✔ Interactive UAV movement

✔ Forward / Reverse traversal

---

## 📡 Wireless Network Analysis

✔ RSS calculation

✔ Communication quality estimation

✔ Coverage analysis

✔ Dynamic heatmap generation

✔ Wireless monitoring

---

## 📍 Dead Zone Detection

✔ Automatic dead zone identification

✔ Coordinate storage

✔ Real-time visualization

✔ Coverage statistics

---

## 🔒 Rogue Access Point Detection

✔ Legitimate AP database

✔ Rogue AP identification

✔ Coordinate localization

✔ Security alerts

✔ Rogue AP counter

---

## 🗺 Visualization

✔ Satellite map rendering

✔ UAV traversal path

✔ Convex Hull boundaries

✔ Heat map generation

✔ Interactive dashboard

✔ Live mission visualization

---

# 🏗 System Architecture
                    Google Maps Image
                            │
                            ▼
                 Image Preprocessing
                            │
                            ▼
                  Obstacle Detection
                            │
                            ▼
                   Contour Extraction
                            │
                            ▼
                   Convex Hull Creation
                            │
                            ▼
                    Occupancy Grid
                            │
                            ▼
                 A* Path Planning
                            │
                            ▼
               Complete Coverage Path
                            │
                            ▼
                    UAV Navigation
                            │
                            ▼
        ┌──────────────┬───────────────┐
        ▼              ▼               ▼
   RSS Analysis    Dead Zone      Rogue AP
                   Detection       Detection
        │              │               │
        └──────────────┴───────────────┘
                       │
                       ▼
              Interactive Dashboard
---

# 🔬 Technologies Used

| Category | Technologies |
|-----------|--------------|
| Programming Language | Python 3.12 |
| Computer Vision | OpenCV |
| Numerical Computing | NumPy |
| Scientific Computing | SciPy |
| Image Processing | Pillow |
| Visualization | Pygame |
| Plotting | Matplotlib |
| Algorithms | A*, Convex Hull |
| Concepts | AI, Graph Theory, Computer Vision, Wireless Networks |

---

# 🧠 Artificial Intelligence Components

The project integrates several AI-inspired modules.

- Intelligent Navigation
- Autonomous Mission Planning
- Computer Vision
- Adaptive Coverage
- Obstacle Avoidance
- Wireless Intelligence

Future versions may incorporate

- Deep Learning
- Reinforcement Learning
- Graph Neural Networks
- Deep Q Learning
- Multi-Agent Swarm Intelligence
- SLAM
- YOLO Object Detection

---

# 📂 Project Structure
AI-Driven-UAV-Wireless-Network-Analyzer
│
├── images/
│      map.png
│
├── database/
│      access_points.json
│
├── src/
│      main.py
│      navigation.py
│      obstacle_detection.py
│      heatmap.py
│      rogue_detection.py
│      visualization.py
│
├── outputs/
│      screenshots/
│      heatmaps/
│      reports/
│
├── algorithms/
│      pseudocode.pdf
│
├── report/
│      Final_Report.pdf
│
├── README.md
├── requirements.txt
└── LICENSE

---

# ⚙ Installation


## Clone Repository

Input

The simulator accepts:

Google Maps images
Satellite imagery
Drone survey images
Aerial photographs

Simply replace
map.png

Controls
Key	Function
Right Arrow-	Move UAV Forward
Left Arrow-	Move UAV Backward
ESC-	Exit

Outputs

The simulator generates:

UAV traversal path
Convex Hull obstacle boundaries
RSS Heat Maps
Dead Zone Locations
Rogue Access Point Alerts
Live Dashboard
Communication Statistics

Applications:
Smart Cities
Defense Surveillance
Military Communication
Border Security
Disaster Response
Wireless Site Survey
Industrial Inspection
Cyber Security Auditing
Airport Surveillance
University Campus Monitoring
IoT Infrastructure
Telecom Planning

Future Enhancements:
Google Maps Live API
LiDAR Integration
Digital Elevation Models
PX4 Integration
ArduPilot
ROS2
DroneKit
MAVLink
Real Wi-Fi Packet Capture
Software Defined Radio
5G/6G Signal Analysis
Reinforcement Learning Navigation
Multi-UAV Swarm Coordination
YOLO-based Object Detection
Edge AI using NVIDIA Jetson

Research Contributions:
This project combines

Artificial Intelligence
Computer Vision
Graph Theory
Computational Geometry
Cyber Security
Wireless Networking
UAV Navigation

into a single autonomous surveillance platform suitable for academic research, industrial applications, and defense-oriented intelligent systems.


Citation:
If you use this work in your research, please cite:

Abhipsa Chatterjee,
AI-Driven UAV Wireless Network Analyzer for Autonomous Dead Zone Detection and Rogue Access Point Identification, 2026.

License:
This project is released under the MIT License.

Author
Abhipsa Chatterjee

B.Tech (Computer Science and Engineering)

SRM Institute of Science and Technology, Kattankulathur

Research Interests:

Artificial Intelligence
Cyber Security
UAV Systems
Computer Vision
Wireless Communication
Defense Technologies

Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the repository

📝 Open issues

🤝 Contribute improvements



