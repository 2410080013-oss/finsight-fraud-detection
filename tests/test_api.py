
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_predict_endpoint():
    response = client.post("/predict", json={
        "amount": 500,
        "transactions_last_24h": 1,
        "account_age_days": 365,
        "is_foreign_transaction": False,
        "failed_attempts": 0
    })

    assert response.status_code == 200
    assert response.json()["risk_level"] == "Low"


def test_invalid_amount():
    response = client.post("/predict", json={
        "amount": -1,
        "transactions_last_24h": 1,
        "account_age_days": 365,
        "is_foreign_transaction": False,
        "failed_attempts": 0
    })

    assert response.status_code == 422
