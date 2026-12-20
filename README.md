🌙 NightGuard AI

Adaptive Low-Light Road Hazard Detection System

📌 Project Overview

NightGuard AI is an AI-powered road video analysis system designed to detect people and vehicles from uploaded road footage. It uses computer vision and deep learning techniques to identify road users and generate visual detection results.

The system analyzes video frames and displays detected objects with bounding boxes, labels, and confidence scores.

🎯 Problem Statement

Road environments with limited visibility can make it difficult to identify pedestrians and vehicles. NightGuard AI demonstrates how AI-based object detection can support road-scene analysis using video footage.

💡 Proposed Solution

NightGuard AI processes uploaded road videos using a YOLOv8 object detection model. It identifies supported road users and provides detection summaries and analytics through an interactive web application.

✨ Key Features

- 🎥 Upload and analyze road videos.
- 🚶 Detect people.
- 🚗 Detect cars, buses, and trucks.
- 🏍️ Detect motorcycles and bicycles.
- 🎯 Display bounding boxes and object labels.
- 📊 View detection summaries and analytics.
- 📥 Download detection reports as CSV.
- 🖥️ Interactive Streamlit dashboard.

🛠️ Technology Stack

- Python
- Streamlit
- OpenCV
- YOLOv8
- ByteTrack
- Pandas
- Computer Vision

📂 Project Structure

NightGuard-AI/
│
├── app.py
├── modules/
│   └── detector.py
├── requirements.txt
├── README.md
└── yolov8n.pt

⚙️ Installation and Setup

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the project folder

cd NightGuard-AI

3. Install dependencies

pip install -r requirements.txt

4. Run the application

streamlit run app.py

📊 Application Modules

- Dashboard: System overview and detection modules.
- Video Detection: Upload and analyze road videos.
- Results: View detection records and download reports.
- Analytics: Explore category-wise detection statistics.
- About: Project description and technology details.

🚀 Future Scope

- Improved low-light image enhancement.
- Real-time video analysis.
- Improved road hazard classification.
- Integration with advanced road safety monitoring systems.

⚠️ Disclaimer

NightGuard AI is an educational prototype. It is not a certified road-safety system or a real-time warning system.

👩‍💻 Project

NightGuard AI – Adaptive Low-Light Road Hazard Detection System
