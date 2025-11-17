# backend/routers/air_quality.py

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from pathlib import Path
import joblib
import pandas as pd
import numpy as np

router = APIRouter(prefix="/air", tags=["Air Quality"])

# ---------- Model load ----------

BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = BASE_DIR / "artifacts" / "air_quality.pkl"

try:
    bundle = joblib.load(MODEL_PATH)
    model = bundle["model"]
    scaler_x = bundle["scaler_x"]
    feature_cols = bundle["features"]
    print("[AIR] Model loaded successfully.")
except Exception as e:
    print(f"[AIR] Error loading model bundle: {e}")
    model = None
    scaler_x = None
    feature_cols = None


# ---------- Request schema ----------
class AirQualityRequest(BaseModel):
    co: float                 # CO(GT)
    nox: float                # NOx(GT)
    no2: float                # NO2(GT)
    temperature: float        # T
    humidity: float           # RH
    absolute_humidity: float  # AH


# ---------- Correct Response → predicted AQI ----------
class AirQualityResponse(BaseModel):
    predicted_aqi: float
    units: str = "AQI"


# ---------- Helper ----------
def build_feature_row(payload: AirQualityRequest) -> np.ndarray:
    if feature_cols is None:
        raise RuntimeError("Air quality model not loaded")

    base = {
        "CO(GT)": payload.co,
        "NOx(GT)": payload.nox,
        "NO2(GT)": payload.no2,
        "T": payload.temperature,
        "RH": payload.humidity,
        "AH": payload.absolute_humidity,
    }

    df = pd.DataFrame([base])
    df = df.reindex(columns=feature_cols)  # ensure correct feature order
    return df.values


# ---------- Predict route ----------
@router.post("/predict", response_model=AirQualityResponse)
def predict_air_quality(data: AirQualityRequest):

    if model is None or scaler_x is None:
        raise HTTPException(
            status_code=500,
            detail="Air quality model is not loaded."
        )

    try:
        sample = build_feature_row(data)
        sample_scaled = scaler_x.transform(sample)
        pred = model.predict(sample_scaled)[0]

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {e}"
        )

    return AirQualityResponse(
        predicted_aqi=float(round(pred, 2))
    )

