import json

import keras
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="SmartGym API")

# Dimuat sekali saat server start
model = keras.models.load_model("smartgym_model.h5", compile=False)

with open("scaler_params.json") as f:
    _s = json.load(f)
MEAN = np.array(_s["mean"], dtype="float32")
SCALE = np.array(_s["scale"], dtype="float32")

# Urutan sesuai LabelEncoder saat training
LABELS = ["Defisit (Fat Loss)", "Maintenance", "Surplus (Bulking)"]


class PredictRequest(BaseModel):
    tinggi_badan: float = Field(..., gt=50, lt=260, description="cm")
    berat_badan: float = Field(..., gt=20, lt=400, description="kg")
    usia: float = Field(..., gt=0, lt=120, description="tahun")
    gender: int = Field(..., ge=0, le=1, description="0 = Pria, 1 = Wanita")


@app.get("/")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(req: PredictRequest):
    # Urutan fitur HARUS sama dengan saat training
    x = np.array(
        [[req.tinggi_badan, req.berat_badan, req.usia, req.gender]],
        dtype="float32",
    )
    x = (x - MEAN) / SCALE  # sama dengan StandardScaler.transform

    probs = model.predict(x, verbose=0)[0]
    idx = int(np.argmax(probs))

    warnings = []
    if not 18 <= req.usia <= 49:
        warnings.append(
            "Usia di luar rentang data training (18-49 tahun); "
            "hasil prediksi kurang dapat diandalkan."
        )

    return {
        "prediction": LABELS[idx],
        "class_index": idx,
        "probabilities": {LABELS[i]: float(p) for i, p in enumerate(probs)},
        "warnings": warnings,
    }
