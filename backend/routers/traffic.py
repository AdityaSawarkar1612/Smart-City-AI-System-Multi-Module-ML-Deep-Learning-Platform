# backend/routers/traffic.py

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from pathlib import Path
import numpy as np
import torch
import torch.nn as nn

from torch.serialization import add_safe_globals
from sklearn.preprocessing import MinMaxScaler

# FastAPI ke checkpoint me scaler ko pickle se load karne ke liye
add_safe_globals([MinMaxScaler])

router = APIRouter(prefix="/traffic", tags=["Traffic Prediction"])

# ---------------------------------------------------------
# MODEL PATH AUTO-DETECT  (backend/models OR project_root/models)
# ---------------------------------------------------------
def find_model_file() -> Path | None:
    backend_path = Path(__file__).resolve().parents[1] / "models" / "traffic_model.pth"
    root_path    = Path(__file__).resolve().parents[2] / "models" / "traffic_model.pth"

    print("\n[MODEL PATH CHECK]")
    print(f"Checking backend/models: {backend_path} -> {backend_path.exists()}")
    print(f"Checking root/models:   {root_path} -> {root_path.exists()}")

    if backend_path.exists():
        return backend_path
    if root_path.exists():
        return root_path
    return None


MODEL_PATH = find_model_file()

model: nn.Module | None = None
scaler: MinMaxScaler | None = None
feature_cols: list[str] | None = None

if MODEL_PATH is None:
    print("[TRAFFIC] ERROR: No traffic_model.pth found.")
else:
    print("[MODEL FOUND]", MODEL_PATH)

# ---------------------------------------------------------
# LSTM Architecture (same as training)
# ---------------------------------------------------------
class TrafficLSTM(nn.Module):
    def __init__(self, input_size, hidden_size=64, num_layers=2, output_size=1):
        super().__init__()
        self.lstm = nn.LSTM(
            input_size=input_size,
            hidden_size=hidden_size,
            num_layers=num_layers,
            batch_first=True,
        )
        self.fc = nn.Linear(hidden_size, output_size)

    def forward(self, x):
        out, _ = self.lstm(x)
        out = out[:, -1, :]      # last timestep
        out = self.fc(out)
        return out


# ---------------------------------------------------------
# Load model (IMPORTANT: weights_only=False for old-style checkpoint)
# ---------------------------------------------------------
try:
    if MODEL_PATH is None:
        raise FileNotFoundError("traffic_model.pth not found in any folder.")

    # 👉 yaha pe main fix hai
    checkpoint = torch.load(MODEL_PATH, map_location="cpu", weights_only=False)

    feature_cols = checkpoint["feature_cols"]
    scaler = checkpoint["scaler"]

    model = TrafficLSTM(input_size=len(feature_cols))
    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()

    print("[TRAFFIC] Model loaded successfully.")

except Exception as e:
    print("[TRAFFIC] ERROR loading model:", e)
    model = None
    scaler = None
    feature_cols = None


# ---------------------------------------------------------
# Request / Response Schema
# ---------------------------------------------------------
class TrafficRequest(BaseModel):
    vehicle_count: float
    lag_1: float
    lag_2: float
    lag_6: float
    roll_mean_3: float
    roll_mean_6: float
    hour: int
    day_of_week: int
    month: int


class TrafficResponse(BaseModel):
    predicted_vehicle_count: float


# ---------------------------------------------------------
# Predict API
# ---------------------------------------------------------
@router.post("/predict", response_model=TrafficResponse)
def predict_traffic(data: TrafficRequest):

    if model is None or scaler is None:
        raise HTTPException(status_code=500, detail="Traffic model not loaded.")

    try:
        # 1-row feature vector
        sample = np.array([
            data.vehicle_count,
            data.lag_1,
            data.lag_2,
            data.lag_6,
            data.roll_mean_3,
            data.roll_mean_6,
            data.hour,
            data.day_of_week,
            data.month,
        ]).reshape(1, -1)

        # scale using training scaler
        sample_scaled = scaler.transform(sample)

        # LSTM input shape: (batch=1, seq_len=1, features=n)
        lstm_input = torch.tensor(sample_scaled, dtype=torch.float32).unsqueeze(1)

        with torch.no_grad():
            pred = model(lstm_input).item()

        return TrafficResponse(predicted_vehicle_count=round(pred, 2))

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Traffic prediction failed: {e}",
        )
