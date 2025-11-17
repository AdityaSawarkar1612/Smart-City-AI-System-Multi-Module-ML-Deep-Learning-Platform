# backend/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import air_quality, traffic, routing, anomaly

app = FastAPI(title="Smart City AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow all (dev mode)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(air_quality.router)
app.include_router(traffic.router)
app.include_router(routing.router)
app.include_router(anomaly.router)

@app.get("/")
def root():
    return {"message": "Smart City AI backend running"}


