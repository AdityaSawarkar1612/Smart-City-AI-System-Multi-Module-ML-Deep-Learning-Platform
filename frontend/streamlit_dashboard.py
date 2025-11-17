import streamlit as st
import requests
from PIL import Image

# --------------------------------------------------
# CONFIG
# --------------------------------------------------
BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Smart City AI", layout="wide")
st.title("🚀 Smart City AI Dashboard")


# --------------------------------------------------
# SIDEBAR MENU
# --------------------------------------------------
menu = st.sidebar.radio(
    "Modules",
    ["Home", "Air Quality", "Traffic Prediction", "Routing", "CCTV Anomaly"],
)


# Backend helper
def call_backend(method, url, **kwargs):
    try:
        res = requests.request(method, url, **kwargs)

        try:
            data = res.json()
        except Exception:
            st.error("Backend did not return JSON")
            st.write(res.text)
            return None

        if res.status_code != 200:
            st.error(f"Backend Error (Status {res.status_code})")
            st.json(data)
            return None

        return data

    except Exception as e:
        st.error("Backend not reachable!")
        st.error(str(e))
        return None


# --------------------------------------------------
# HOME
# --------------------------------------------------
if menu == "Home":
    st.header("🏙 Welcome to Smart City AI")
    st.markdown(
        """
        ### Available Modules:
        - 🌫 **Air Quality Prediction**
        - 🚗 **Traffic Flow Forecast**
        - 🗺 **Smart Routing System**
        - 📹 **CCTV Object Detection (YOLO)**
        """
    )


# --------------------------------------------------
# AIR QUALITY MODULE
# Backend returns: { "predicted_aqi": <float>, "units": "AQI" }
# --------------------------------------------------
elif menu == "Air Quality":
    st.header("🌫 Air Quality Prediction (AQI Model)")

    col1, col2 = st.columns(2)

    with col1:
        co = st.number_input("CO (mg/m³)", 0.0)
        nox = st.number_input("NOx (µg/m³)", 0.0)
        no2 = st.number_input("NO₂ (µg/m³)", 0.0)

    with col2:
        temp = st.number_input("Temperature (°C)", 0.0, 60.0, 29.0)
        rh = st.number_input("Humidity (%)", 0.0, 100.0, 0.0)
        ah = st.number_input("Absolute Humidity", 0.0)

    if st.button("Predict Air Quality"):
        payload = {
            "co": co,
            "nox": nox,
            "no2": no2,
            "temperature": temp,
            "humidity": rh,
            "absolute_humidity": ah,
        }

        data = call_backend("POST", f"{BACKEND_URL}/air/predict", json=payload)

        if data:
            if "predicted_aqi" not in data:
                st.error("❌ Backend key mismatch: 'predicted_aqi' missing!")
                st.json(data)
            else:
                st.success(f"Predicted AQI: {data['predicted_aqi']}")
                st.info(f"Units: {data.get('units', 'N/A')}")


# --------------------------------------------------
# TRAFFIC PREDICTION MODULE
# --------------------------------------------------
elif menu == "Traffic Prediction":
    st.header("🚗 Traffic Flow Prediction (LSTM)")

    col1, col2 = st.columns(2)

    with col1:
        vehicle_count = st.number_input("Current Vehicle Count", 0.0)
        lag1 = st.number_input("Lag 1", 0.0)
        lag2 = st.number_input("Lag 2", 0.0)
        lag6 = st.number_input("Lag 6", 0.0)

    with col2:
        roll3 = st.number_input("Rolling Mean 3", 0.0)
        roll6 = st.number_input("Rolling Mean 6", 0.0)
        hour = st.number_input("Hour (0–23)", 0, 23)
        day = st.number_input("Day of Week (0–6)", 0, 6)
        month = st.number_input("Month (1–12)", 1, 12)

    if st.button("Predict Traffic"):
        payload = {
            "vehicle_count": vehicle_count,
            "lag_1": lag1,
            "lag_2": lag2,
            "lag_6": lag6,
            "roll_mean_3": roll3,
            "roll_mean_6": roll6,
            "hour": hour,
            "day_of_week": day,
            "month": month,
        }

        data = call_backend("POST", f"{BACKEND_URL}/traffic/predict", json=payload)

        if data:
            pred = data.get("predicted_vehicle_count")
            if pred is None:
                st.error("❌ Key 'predicted_vehicle_count' not found.")
                st.json(data)
            else:
                st.success(f"Predicted Traffic: {pred}")


# --------------------------------------------------
# ROUTING MODULE
# Backend returns: {best_route, total_weight}
# --------------------------------------------------
elif menu == "Routing":
    st.header("🗺 Smart Routing System")
    st.markdown("Enter GPS coordinates to calculate shortest route")

    col1, col2 = st.columns(2)

    with col1:
        src_lat = st.number_input("Source Latitude", value=19.0760, format="%.6f")
        src_lng = st.number_input("Source Longitude", value=72.8777, format="%.6f")

    with col2:
        dst_lat = st.number_input("Destination Latitude", value=19.2350, format="%.6f")
        dst_lng = st.number_input("Destination Longitude", value=73.1300, format="%.6f")

    if st.button("Get Best Route"):
        payload = {
            "source_lat": src_lat,
            "source_lng": src_lng,
            "dest_lat": dst_lat,
            "dest_lng": dst_lng,
        }

        data = call_backend("POST", f"{BACKEND_URL}/routing/route", json=payload)

        if data:
            st.subheader("Route Result")

            # Only distance shown in clean UI
            distance_m = data.get("distance_meters") or data.get("total_weight")
            if distance_m:
                distance_km = round(float(distance_m) / 1000, 2)
                st.success(f"🛣 Total Distance: **{distance_km} km**")

            # Path hidden inside expander for debug only
            path = data.get("path_nodes") or data.get("best_route")
            with st.expander("Show Raw Path Nodes (Debug Only)"):
                st.write(path)

            with st.expander("Raw backend response"):
                st.json(data)


# --------------------------------------------------
# CCTV ANOMALY MODULE
# --------------------------------------------------
elif menu == "CCTV Anomaly":
    st.header("📹 CCTV Anomaly Detection (YOLO)")

    uploaded = st.file_uploader("Upload CCTV Image", type=["jpg", "jpeg", "png"])

    if uploaded:
        img = Image.open(uploaded)
        st.image(img, caption="Uploaded Image", width=450)

        if st.button("Detect Objects"):
            files = {
                "file": (uploaded.name, uploaded.getvalue(), uploaded.type)
            }

            data = call_backend("POST", f"{BACKEND_URL}/anomaly/detect", files=files)

            if data:
                st.subheader("Detection Results")
                st.write(f"Total Detections: {data.get('count', 0)}")
                st.table(data.get("detections", []))
