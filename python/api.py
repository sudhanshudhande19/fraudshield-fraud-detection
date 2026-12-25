import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="FraudShield API")
bundle = joblib.load("models/fraud_model.pkl")


class Transaction(BaseModel):
    amt: float
    hour: int
    day: int          # 0 = Monday, 6 = Sunday
    age: int
    distance_km: float
    category: str
    txns_24h: int
    amt_vs_avg: float


@app.get("/")
def home():
    return {"message": "FraudShield API is running"}


@app.post("/predict")
def predict(t: Transaction):
    if t.category not in bundle["categories"]:
        raise HTTPException(400, f"category must be one of {bundle['categories']}")

    row = t.model_dump()
    row["category_code"] = bundle["categories"].index(row.pop("category"))
    X = pd.DataFrame([row])[list(bundle["model"].feature_names_in_)]

    prob = float(bundle["model"].predict_proba(X)[0, 1])
    return {"fraud_probability": round(prob, 4),
            "is_fraud": prob >= bundle["threshold"]}
