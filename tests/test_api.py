
from fastapi.testclient import TestClient

from backend.main import app


client = TestClient(app)


def get_transaction_data():
    data = {
        "time": 0.0,
        "amount": 149.62
    }

    for i in range(1, 29):
        data[f"v{i}"] = 0.0

    return data


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_predict_endpoint(monkeypatch):
    def fake_predict(features):
        return {
            "is_fraud": False,
            "fraud_probability": 0.2,
            "risk_level": "Medium"
        }

    monkeypatch.setattr(
        "backend.main.predict_fraud_ml",
        fake_predict
    )

    response = client.post(
        "/predict",
        json=get_transaction_data()
    )

    assert response.status_code == 200
    assert response.json()["is_fraud"] is False
    assert response.json()["fraud_probability"] == 0.2
    assert response.json()["risk_level"] == "Medium"


def test_invalid_transaction():
    data = get_transaction_data()
    data["amount"] = -1

    response = client.post("/predict", json=data)

    assert response.status_code == 422


def test_missing_feature():
    data = get_transaction_data()
    del data["v1"]

    response = client.post("/predict", json=data)

    assert response.status_code == 422
