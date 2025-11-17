# 🏙️ SMART CITY AI SYSTEM  
### *Integrated Multi-Module Artificial Intelligence Platform*

---

## 📄 **1. Introduction**

Rapid urbanization has created an urgent need for intelligent systems that can help manage the increasing complexities of modern cities. The “Smart City AI System” is an end-to-end Artificial Intelligence–powered platform designed to solve four major city-level challenges:

1. **Air Quality Prediction**  
2. **Traffic Flow Forecasting**  
3. **Smart GPS Routing**  
4. **CCTV Object & Anomaly Detection**

This project integrates multiple machine learning and deep learning models into a unified **FastAPI backend** and a highly interactive **Streamlit dashboard**, creating a real, functional smart-city simulation.

---

## 🎯 **2. Objectives**

The main objectives of the Smart City AI project include:

- Predicting air quality using real-time sensor inputs  
- Predicting vehicle traffic density using LSTM  
- Finding shortest routes using geospatial graph algorithms  
- Detecting anomalies and tracking objects using YOLOv8  
- Providing a central dashboard to city authorities to monitor conditions  

---

## 🧠 **3. System Overview**

### High-Level Architecture

User
↓
Streamlit Frontend
↓
FastAPI Backend
↓
ML/DL Models + OSM Routing + YOLO Detector
↓
Predictions / Results

yaml
Copy code

### Modules

| Module | Algorithm/Model | Purpose |
|--------|----------------|---------|
| Air Quality | ML Regression (Random Forest/Linear Regression) | Predict AQI |
| Traffic Prediction | LSTM | Forecast vehicle count |
| Smart Routing | Dijkstra + OSMnx | Compute shortest route |
| CCTV Detection | YOLOv8 | Detect cars, persons, bikes |

---

## 💾 **4. Technologies Used**

### ✔ Programming Language
- Python 3.10+

### ✔ Backend
- FastAPI  
- Uvicorn  
- Pydantic  

### ✔ Frontend
- Streamlit  
- HTML Rendering  
- spaCy Icons / Emoji UI  

### ✔ Machine Learning
- Scikit-Learn  
- TensorFlow/Keras  
- NumPy, Pandas  

### ✔ Computer Vision
- YOLOv8n (Ultralytics)  
- OpenCV  

### ✔ Geospatial Routing
- OSMnx  
- NetworkX  
- OpenStreetMap (Graph data)

---

## 🧪 **5. Module-Wise Implementation**

---

# 5.1 🌫 **Air Quality Prediction**

### 📌 Objective  
Predict the Air Quality Index (AQI) or Benzene concentration using environmental sensor readings.

### 📥 Input Features  
- CO (mg/m³)  
- NOx (µg/m³)  
- NO₂ (µg/m³)  
- Temperature (°C)  
- Humidity (%)  
- Absolute Humidity  

### 📤 Output  
- Predicted AQI  
- Units: AQI Index

### 🧠 Model  
A regression model trained on atmospheric gas sensor data.

### 🧮 Equation Simplified  
AQI = f(CO, NOx, NO2, Temp, Humidity, AH)

markdown
Copy code

### ✔ Testing Result  
Values:  
CO=2, NOx=3, NO2=2, RH=50, AH=55  
→ **Predicted AQI ≈ 10.31**

---

# 5.2 🚗 **Traffic Flow Prediction (LSTM)**

### 📌 Objective  
Forecast vehicle flow on the basis of past traffic patterns.

### 📥 Input Features  
- Current Vehicle Count  
- Lag 1  
- Lag 2  
- Lag 6  
- Rolling Mean 3  
- Rolling Mean 6  
- Hour  
- Day of Week  
- Month  

### 🧠 Model  
- Deep Learning LSTM (Long Short-Term Memory)  
- Trained on time-series traffic dataset  

### ✔ Backend Output Example  

Input Example:  
vehicle_count=45
lag1=43, lag2=40, lag6=35
roll3=42, roll6=39
hour=18, day=4, month=3

markdown
Copy code

Output:  
→ **Predicted Traffic = 44.83 vehicles**

---

# 5.3 🗺 **Smart Routing (Shortest Path System)**

### 📌 Objective  
Find the shortest route between 2 GPS points using graph algorithms.

### 📥 Input  
- Source Latitude & Longitude  
- Destination Latitude & Longitude  

### 🧩 Approach  
1. City map is downloaded using **OSMnx**  
2. Graph is converted into **NetworkX**  
3. **Dijkstra Algorithm** is applied  

### 🧠 Algorithm Used  
distance = shortest_path(G, source_node, destination_node)

yaml
Copy code

### ✔ Test Example  
Source: 19.076000, 72.877700  
Destination: 19.235000, 73.130000  

Output:  
→ **Total Distance: 16.05 km**

### ✔ Debug View  
Backend returns full list of nodes only in debug mode.

---

# 5.4 📹 **CCTV Object Detection (YOLOv8)**

### 📌 Objective  
Detect objects like cars, persons, buses, bikes in CCTV frames.

### 🔧 Model Used  
- YOLOv8n (Ultralytics)  
- Trained on COCO dataset  

### 📥 Input  
- JPG/PNG CCTV image  

### 📤 Outputs  
- Total objects detected  
- Class (person/car/motorcycle)  
- Bounding box coordinates  
- Confidence scores  

### ✔ Example  
Uploaded Image: Traffic Junction  
Detected Objects:  
- Cars: 5  
- Persons: 9  
- Motorcycles: 2  

---

## 🧰 **6. Backend Design (FastAPI)**

### Key Features
- Modular router structure  
- Async endpoints  
- Clean error handling  
- CORS enabled  

### Backend Folder  
backend/
│── main.py
│── routers/
│ ├── air.py
│ ├── traffic.py
│ ├── routing.py
│ └── anomaly.py
│── models/
│── utils/

yaml
Copy code

---

## 🖥 **7. Frontend Design (Streamlit)**

### UI Concepts  
- Clean sidebar navigation  
- Two-column input layout  
- Color-coded result boxes  
- Expanders for debugging  
- Error-safe backend calls  

### Dashboard Modules  
- Home  
- Air Quality  
- Traffic Flow  
- Routing  
- CCTV YOLO  

---

## 📊 **8. Results & Analysis**

### Module | Status
| Module | Result |
|--------|--------|
| Air Quality | ✔ Working |
| Traffic Prediction | ✔ Working |
| Routing | ✔ Working with Distance (KM) |
| CCTV YOLO | ✔ Working with detection table |

---

## 🧩 **9. Challenges Faced**

- Handling large OSM graph  
- Fixing Streamlit file upload for YOLO  
- Correcting CORS & JSON parsing errors  
- Path nodes too long → solved with debug mode  
- Matching frontend with backend schema  

---

## 🚀 **10. Future Enhancements**

- Real-time CCTV live feed YOLO  
- Cloud deployment (AWS/GCP/Azure)  
- Drone-based traffic monitoring  
- Multi-camera tracking  
- Heatmap visualization for AQI & traffic  
- Add database (MongoDB/Postgres)  

---

## 🏁 **11. Conclusion**

The Smart City AI system successfully integrates multiple AI technologies into a unified dashboard. The project demonstrates:

- Strong understanding of ML, DL, CV, and Routing  
- End-to-end production-like architecture  
- Experience with backend APIs + frontend UI  
- Ability to deliver real-world solutions  

This project is a complete, deployable smart city simulation.

---

## 👤 **12. Author**

**Aditya Sawarkar**  
Data Scientist | AI Engineer  
Skills: Python, Machine Learning, Deep Learning, NLP, Power BI, SQL  

---