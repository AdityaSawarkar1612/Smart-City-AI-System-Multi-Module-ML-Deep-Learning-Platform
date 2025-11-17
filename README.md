# 🚀 Smart City AI – Unified Intelligent City Management System

Smart City AI is an integrated platform that combines **Air Quality Prediction**, **Traffic Flow Forecasting**, **Smart Routing**, and **CCTV Object Detection** using modern AI/ML models.  
This project showcases a complete **end-to-end production-ready system** with:

- 🔹 FastAPI backend  
- 🔹 Streamlit UI dashboard  
- 🔹 ML models (Regression, LSTM, YOLOv8)  
- 🔹 Geospatial routing using OSM (OpenStreetMap)  
- 🔹 Clean modular architecture  

---

## 🏛 System Architecture

User → Streamlit Dashboard → FastAPI Backend → ML Models → Results


Modules:
- 🌫 Air Quality Prediction (AQI Model)
- 🚗 Traffic Flow Prediction (LSTM)
- 🗺 GPS-Based Smart Routing System
- 📹 CCTV Object Detection (YOLOv8)

---

## 📦 Features

### 1️⃣ **Air Quality Prediction**
- Predicts **AQI value** based on gas sensor readings  
- Inputs: CO, NOx, NO₂, Temperature, Humidity, Absolute Humidity  
- Output: Predicted AQI  
- Model: Scikit-learn Regression  

---

### 2️⃣ **Traffic Flow Forecasting (LSTM Model)**
- Predict vehicle traffic volume  
- Inputs: Lag features, rolling means, hour, day, month  
- Model: Deep Learning (LSTM)  
- Output: Predicted vehicle count  

---

### 3️⃣ **Smart GPS Routing (Shortest Path)**
- Uses OpenStreetMap graph  
- Backend algorithm: **Dijkstra**  
- Input: Source & destination GPS coordinates  
- Output: Distance (km) + Node Path  
- Visual: Clean distance summary  

---

### 4️⃣ **CCTV Anomaly Detection (YOLOv8)**
- Upload CCTV frame  
- Detects objects: persons, cars, bikes, etc.  
- Shows bounding boxes + confidence scores  
- Model: YOLOv8n (Ultralytics)

---

## 🖥 Project Demo Screenshots

| Module | Screenshot |
|--------|------------|
| Air Quality | ✔ Prediction output |
| Traffic Prediction | ✔ LSTM predicted flow |
| Smart Routing | ✔ Distance (KM) + path |
| CCTV YOLO Detection | ✔ Object detection table |



---

## 📁 Project Structure

Smart_City_AI/
│── backend/
│ ├── main.py
│ ├── models/
│ ├── routers/
│ │ ├── air.py
│ │ ├── traffic.py
│ │ ├── routing.py
│ │ └── anomaly.py
│ └── utils/
│
│── frontend/
│ ├── streamlit_dashboard.py
│ ├── assets/
│
│── models/
│ ├── air_quality_model.pkl
│ ├── traffic_lstm.h5
│ └── yolov8n.pt
│
└── README.md




---

## ⚙️ Installation & Setup



### 1️⃣ Clone this repository
```bash
git clone https://github.com/adityasawarkar12/smart-city-ai-system.git
cd smart-city-ai-system


2️⃣ Create virtual environment
python -m venv env
env\Scripts\activate   

3️⃣ Install dependencies
pip install -r requirements.txt

### Run Backend (FastAPI)

uvicorn main:app --reload

Visit Swagger UI:

http://127.0.0.1:8000/docs


🖥️ Run Frontend (Streamlit)
streamlit run streamlit_dashboard.py

Dashboard URL:
http://localhost:8501

🧠 Technologies Used

Python (FastAPI + Streamlit)

Machine Learning (Scikit-Learn)

Deep Learning (TensorFlow/Keras)

YOLOv8 (Ultralytics)

OSMnx + NetworkX (Routing)

Pandas / NumPy

OpenCV

📝 Future Scope

Live AQI monitoring

Drone-based traffic surveillance

Real-time camera streaming YOLO detection

Deployment on AWS/GCP

🙋‍♂️ Author

Aditya Sawarkar
Data Scientist | AI Engineer
Skills: Python, SQL, Power BI, ML, DL, NLP, LLMs