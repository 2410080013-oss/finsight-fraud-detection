
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.schemas import TransactionInput, FraudPrediction
from backend.ml_predictor import predict_fraud_ml


app = FastAPI(
    title="FinSight Fraud Detection API",
    description="An ML-powered transaction fraud detection platform.",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to FinSight Fraud Detection API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "FinSight",
        "model": "Machine Learning"
    }


@app.post("/predict", response_model=FraudPrediction)
def detect_fraud(transaction: TransactionInput):

    features = {
        "Time": transaction.time,
        "Amount": transaction.amount,
    }

    for i in range(1, 29):
        features[f"V{i}"] = getattr(transaction, f"v{i}")

    return predict_fraud_ml(features)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "backend.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
