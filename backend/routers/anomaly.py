from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import List
import numpy as np
import cv2
import os
from ultralytics import YOLO

router = APIRouter(
    prefix="/anomaly",
    tags=["Anomaly / CCTV"],
)

# Load YOLO model (ensure yolov8n.pt exists)
MODEL_PATH = "yolov8n.pt"
yolo_model = YOLO(MODEL_PATH)


# -------- Health Check --------
@router.get("/health")
def anomaly_health():
    return {"status": "running"}


# -------- Main Detection API --------
@router.post("/detect")
async def detect_anomaly(file: UploadFile = File(...)):
    """
    Upload a CCTV frame and detect people/vehicles.
    """

    # Validate file
    if not file.filename.lower().endswith((".jpg", ".jpeg", ".png")):
        raise HTTPException(status_code=400, detail="Upload a valid image file")

    # Read image as bytes
    image_bytes = await file.read()

    # Convert to OpenCV
    np_image = np.frombuffer(image_bytes, np.uint8)
    frame = cv2.imdecode(np_image, cv2.IMREAD_COLOR)

    # Run YOLO
    results = yolo_model(frame)[0]

    detections = []
    for box in results.boxes:
        cls = int(box.cls[0])
        conf = float(box.conf[0])
        x1, y1, x2, y2 = map(lambda x: float(x), box.xyxy[0])

        detections.append({
            "class": results.names[cls],
            "confidence": round(conf, 3),
            "bbox": [x1, y1, x2, y2]
        })

    return {
        "count": len(detections),
        "detections": detections
    }
