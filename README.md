<<<<<<< HEAD
### Smart City AI – Unified Intelligent City Management System

Smart City AI is a unified end-to-end intelligent city management platform combining:

🌫 Air Quality Prediction (AutoML with CatBoost)

🚗 Traffic Flow Forecasting (LSTM + Transformer Auto-Selection)

🗺 Smart GPS Routing (OSMnx + Dijkstra)

📹 CCTV Object Detection (YOLOv8)

This project demonstrates a production-ready AI system using:

⚡ FastAPI backend

🖥 Streamlit dashboard

🤖 Machine Learning + Deep Learning models

🌍 Real geospatial routing

🔒 Clean modular enterprise architecture

🏛 System Architecture
User → Streamlit Dashboard → FastAPI Backend → ML/DL Models → Output

Modules Included:

🌫 Air Quality Prediction (CatBoost Best Model)

🚗 Traffic Forecasting (Transformer Best Model)

🗺 Smart Routing (Shortest Path Calculation)

📹 CCTV Object Detection (YOLOv8)

📦 Features (Updated)
1️⃣ Air Quality Prediction (AutoML Pipeline)

A powerful AutoML-style pipeline that trains these models:

Linear Regression

Ridge

Lasso

Decision Tree

Random Forest

Gradient Boosting

Support Vector Regression

XGBoost

LightGBM

CatBoost (Best Performer)

✔ Automatically selects the best model using lowest RMSE
✔ Final selected model: CatBoost

Inputs:
CO(GT), NOx(GT), NO₂(GT), Temperature (T), Relative Humidity (RH), Absolute Humidity (AH)

Output:
Predicted Benzene concentration (C6H6 GT) → AQI proxy

2️⃣ Traffic Flow Forecasting (LSTM + Transformer)

A dual-model deep-learning pipeline:

LSTM Model

Transformer Encoder Model

✔ Both models are trained & evaluated
✔ System selects best model automatically
✔ Transformer outperformed LSTM (higher R², lower RMSE)

Inputs:
Lag features, rolling window features, hour, weekday, month

Output:
Predicted vehicle count

3️⃣ Smart GPS Routing (Shortest Path)

✔ Real-world routing using OpenStreetMap (OSM)
✔ Shortest path computed using Dijkstra algorithm
✔ Output includes:

Total route distance

Ordered list of GPS nodes

Path rendering on dashboard

4️⃣ CCTV Object Detection (YOLOv8)

✔ Supports any CCTV frame
✔ Detects objects: Person, Car, Bike, Bus, Truck
✔ Shows: bounding boxes + class + confidence
✔ Powered by YOLOv8n (Ultralytics)

🖼 Demo Screenshots
Module	Screenshot
Air Quality	✔ CatBoost prediction output
Traffic	✔ Transformer predicted traffic flow
Routing	✔ Distance (KM) + route path
YOLO	✔ Object detection preview
📂 Project Structure
Smart_City_AI/
│── backend/
│   ├── main.py
│   ├── models/
│   │   ├── air_quality.pkl
│   │   ├── best_traffic_model.pth
│   │   └── yolov8n.pt
│   ├── routers/
│   │   ├── air.py
│   │   ├── traffic.py
│   │   ├── routing.py
│   │   └── anomaly.py
│   └── utils/
│
│── frontend/
│   ├── streamlit_dashboard.py
│   └── assets/
│
│── notebooks/
│   ├── air_quality_training.ipynb
│   ├── traffic_training.ipynb
│   └── routing_utils.ipynb
│
│── requirements.txt
│── README.md

⚙️ Installation & Setup
1️⃣ Clone the project
git clone https://github.com/adityasawarkar12/smart-city-ai-system.git
cd smart-city-ai-system

2️⃣ Create virtual environment
python -m venv env
env\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

🚀 Run Backend (FastAPI)
uvicorn main:app --reload


Open API Docs:
👉 http://127.0.0.1:8000/docs

🖥 Run Frontend (Streamlit)
streamlit run streamlit_dashboard.py


Dashboard:
👉 http://localhost:8501

🧠 Technologies Used
Machine Learning

CatBoost

XGBoost

LightGBM

Scikit-Learn

Deep Learning

LSTM (PyTorch)

Transformer Encoder (PyTorch)

Computer Vision

YOLOv8

OpenCV

Routing

OSMnx

NetworkX

Geopy

Backend & Frontend

FastAPI

Streamlit

Python

📝 Future Enhancements

Live AQI sensor integration

Real-time drone-based traffic detection

Multi-camera YOLO tracking

Cloud deployment (AWS / GCP / Azure)

Notification alerts for anomalies

Smart resource allocation (emergency services)

🙋‍♂️ Author

Aditya Sawarkar
Data Scientist | AI Engineer
Skills: Python, SQL, ML, DL, NLP, LLMs, Transformers, YOLO, RAG
=======
# Smart-City-AI-System-Multi-Module-ML-Deep-Learning-Platform
>>>>>>> 5ae74323b5b4d36f14792760b65fbc2cdfac07cd
