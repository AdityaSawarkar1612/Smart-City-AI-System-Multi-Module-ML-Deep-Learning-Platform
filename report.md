🏙️ SMART CITY AI SYSTEM

Integrated Multi-Module Artificial Intelligence Platform (Updated 2025)
📄 1. Introduction

Urban environments are becoming increasingly complex, demanding intelligent systems that can automate monitoring, prediction, routing, and anomaly detection.
The Smart City AI System is a fully integrated AI-powered platform that solves four major city-level problems:

🌫 Air Quality Prediction (AutoML using CatBoost)

🚗 Traffic Flow Forecasting (LSTM + Transformer Auto-Selection)

🗺 Smart GPS Routing (OSMnx + Dijkstra)

📹 CCTV Object Detection (YOLOv8)

The system combines Machine Learning, Deep Learning, Geospatial, and Computer Vision models into a single platform using:

FastAPI backend

Streamlit frontend

Modular ML/DL pipeline

Geospatial OSM routing

YOLO-based object detection

It is a complete, production-like Smart City simulation.

🎯 2. Objectives

The key objectives of the Smart City AI System are:

Predict environmental air quality using a robust AutoML-based model

Predict traffic density using advanced sequence models

Provide optimized routing using geospatial shortest-path algorithms

Detect objects/anomalies from CCTV frames

Centralize city monitoring into a single dashboard

Demonstrate a scalable end-to-end AI architecture

🧠 3. System Overview
🔷 High-Level Architecture Flow
User  
↓  
Streamlit Frontend  
↓  
FastAPI Backend  
↓  
ML/DL Models + OSM Routing Engine + YOLO Detector  
↓  
Predictions / Results

🔷 Module Overview
Module	Final Model / Algorithm	Purpose
Air Quality	CatBoost (AutoML best)	Predict AQI / Benzene concentration
Traffic Flow	Transformer (Auto-selected)	Predict vehicle count
Smart Routing	Dijkstra + OSMnx	Compute shortest path
CCTV Detection	YOLOv8n	Detect objects in CCTV frames
💾 4. Technologies Used
✔ Programming

Python 3.10+

✔ Backend

FastAPI

Uvicorn

Pydantic

✔ Frontend

Streamlit

Custom theming + Layout Components

✔ Machine Learning

Scikit-Learn

XGBoost

LightGBM

CatBoost (Final AQ model)

✔ Deep Learning

PyTorch

LSTM

Transformer Encoder

✔ Computer Vision

YOLOv8n

OpenCV

✔ Geospatial Routing

OSMnx

NetworkX

Geopy

🧪 5. Module-Wise Implementation
5.1 🌫 Air Quality Prediction (AutoML Pipeline)
🎯 Objective

Predict Benzene concentration (C6H6 GT), which is used as an AQI proxy.

📥 Input Features

CO(GT)

NOx(GT)

NO₂(GT)

Temperature

Relative Humidity

Absolute Humidity

🧠 Updated Model Approach

A complete AutoML-style model comparison, testing 10+ algorithms:

Linear Regression

Ridge & Lasso

Decision Tree

Random Forest

Gradient Boosting

SVR

XGBoost

LightGBM

CatBoost (final selected model)

🔥 Why CatBoost?

Handles missing/irregular sensor values

Works well with non-linear pollutant behavior

Highest R² (~0.94) and lowest RMSE

📤 Output

Predicted Benzene concentration → Air Quality Index proxy.

✔ Example

Input: CO=2, NOx=3, NO2=2, RH=50, AH=55
Output → Predicted AQI ≈ 10.31

5.2 🚗 Traffic Flow Prediction (LSTM + Transformer Auto-Selection)
🎯 Objective

Predict traffic volume using time-series patterns.

📥 Input Features

Vehicle Count

Lag Features (lag1, lag2, lag6)

Rolling Mean (3, 6)

Hour

Day of Week

Month

🧠 Updated Model Approach

Two deep learning architectures are trained:

LSTM Model

Transformer Encoder Model

🔥 The system auto-selects the model with lowest RMSE.

📌 Final Selected Model: Transformer

Higher R² (0.993+)

Faster convergence

Better temporal feature learning

✔ Example

Input: (vehicle_count=45, lag1=43, hour=18…)
Output → Predicted Traffic ≈ 44.83

5.3 🗺 Smart GPS Routing (Dijkstra + OSMnx)
🎯 Objective

Find the shortest path between two GPS coordinates.

🧠 Process

Download city map via OSMnx

Convert to NetworkX graph

Compute shortest path via Dijkstra

Return:

Distance in KM

Ordered path nodes (for debug mode)

Simplified output for UI

✔ Example

Source: (19.0760, 72.8777)
Destination: (19.2350, 73.1300)
→ Distance ≈ 16.05 KM

5.4 📹 CCTV Object Detection (YOLOv8)
🎯 Objective

Detect and count moving objects (car, person, bike, truck, bus).

🔧 Model

YOLOv8n

Pre-trained on COCO

📤 Output

Total object count

Classes detected

Bounding boxes

Confidence %

✔ Example

Input Image → Junction CCTV frame
Output:

Cars: 5

Persons: 9

Bikes: 2

🧰 6. Backend Design (FastAPI)
✔ Highlights

Modular router-based architecture

Async endpoints

Model auto-loading at startup

CORS enabled

Clean exception handling

Backend Structure
backend/
│── main.py
│── routers/
│   ├── air.py
│   ├── traffic.py
│   ├── routing.py
│   └── anomaly.py
│── models/
│── utils/

🖥 7. Frontend Design (Streamlit Dashboard)
✔ Features

Sidebar-based navigation

Clean two-column layouts

Color-coded outputs

Error-safe backend API calls

Image upload handler for YOLO

Modules in UI

Home

Air Quality Prediction

Traffic Forecasting

Routing System

CCTV YOLO Detector

📊 8. Results & Validation
Module	Status	Notes
Air Quality	✔ Working	CatBoost selected automatically
Traffic Prediction	✔ Working	Transformer beats LSTM
Routing	✔ Working	Distance result validated
CCTV YOLO	✔ Working	High accuracy on vehicles/person detection
🧩 9. Challenges Faced

Handling large OSM graphs efficiently

Fixing CORS issues during API calls

Managing large YOLO model weights

Matching frontend schema with backend response

Improving ML model generalization

🚀 10. Future Enhancements

Live-stream YOLO inference

Real-time AQ monitoring via sensors

Drone-based traffic analytics

Traffic congestion heatmaps

Cloud deployment (AWS/GCP/Azure)

Database integration (Postgres/MongoDB)

🏁 11. Conclusion

The Smart City AI System successfully integrates Machine Learning, Deep Learning, Computer Vision, and Geospatial Intelligence into one unified dashboard.
It demonstrates:

Strong model engineering

Real-time API-driven architecture

Advanced routing algorithms

Industry-grade Smart City simulation

This project proves the ability to develop, integrate, and deploy multi-modal AI systems.

👤 12. Author

Aditya Sawarkar
Data Scientist | AI Engineer
Skills: Python, Machine Learning, Deep Learning, NLP, Power BI, SQL, Transformers, YOLO