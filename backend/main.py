
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.schemas import TransactionInput, FraudPrediction
from backend.fraud_engine import predict_fraud

app = FastAPI(
    title="FinSight Fraud Detection API",
    description="An explainable transaction fraud detection platform.",
    version="1.0.0"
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
        "project": "FinSight"
    }


@app.post("/predict", response_model=FraudPrediction)
def detect_fraud(transaction: TransactionInput):
    return predict_fraud(transaction)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)
