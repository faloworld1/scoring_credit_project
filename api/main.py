# api/main.py
import mlflow
from fastapi import FastAPI, HTTPException
from .schemas import CreditRequest, CreditResponse
import pandas as pd

app = FastAPI(title="Credit Scoring API", version="1.0.0")

MODEL_URI = "models:/credit-scoring-lightgbm/Production"
model = mlflow.sklearn.load_model(MODEL_URI)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict", response_model=CreditResponse)
def predict(request: CreditRequest):
    try:
        df = pd.DataFrame([request.model_dump()])
        proba = model.predict_proba(df)[0][1]
        score = int((1 - proba) * 1000)  # Score 0-1000, style FICO
        return CreditResponse(
            probability_default=round(proba, 4),
            score=score,
            decision="REFUS" if proba > 0.5 else "ACCORD",
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))