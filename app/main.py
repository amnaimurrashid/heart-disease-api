from contextlib import asynccontextmanager
from pathlib import Path
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from app.schemas import HeartFeatures, PredictionResponse

MODEL_PATH = Path("model/heart_model.joblib")
artifact: dict = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    if not MODEL_PATH.exists():
        raise RuntimeError(f"Model file not found at {MODEL_PATH}")
    loaded = joblib.load(MODEL_PATH)
    if isinstance(loaded, dict):
        artifact["model"] = loaded["model"]
        artifact["features"] = loaded.get("features", list(HeartFeatures.model_fields.keys()))
    else:
        artifact["model"] = loaded
        artifact["features"] = list(HeartFeatures.model_fields.keys())
    yield
    artifact.clear()

app = FastAPI(title="Heart Disease Prediction API", version="1.0.0", lifespan=lifespan)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/info")
def info():
    model = artifact.get("model")
    return {
        "model_type": type(model).__name__ if model else None,
        "features": artifact.get("features", []),
    }

@app.post("/predict", response_model=PredictionResponse)
def predict(payload: HeartFeatures):
    model = artifact.get("model")
    features = artifact.get("features", [])
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")

    row = pd.DataFrame([[getattr(payload, f) for f in features]], columns=features)
    pred = int(model.predict(row)[0])
    prob = float(model.predict_proba(row)[0][1]) if hasattr(model, "predict_proba") else None

    return PredictionResponse(heart_disease=bool(pred == 1), probability=prob)
