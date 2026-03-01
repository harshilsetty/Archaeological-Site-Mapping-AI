# 🏛️ Archaeological Site Mapping AI

An AI system that detects archaeological features from satellite imagery using YOLO object detection.

## 🔍 Features

- Detects ruins, vegetation, boulders, structures
- Works on satellite images
- Offline inference supported
- Simple user interface using Streamlit

## 📊 Dataset

Images collected from:

- Hampi
- Nalanda
- Khajuraho
- Pattadakal

Total images: 128+

Annotated using Roboflow.

## 🤖 Model

YOLO-based object detection model trained on custom dataset.

## 🚀 How to Run

1. Install dependencies:

pip install -r requirements.txt


2. Run the app:

streamlit run demo_app.py


3. Upload a satellite image and click Detect.

## 📌 Output

The system highlights detected archaeological features with bounding boxes and confidence scores.

---

Developed as part of Infosys Springboard Internship — Milestone 1