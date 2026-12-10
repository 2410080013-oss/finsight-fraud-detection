
from backend.ml_predictor import predict_fraud_ml


def get_transaction_features():
    features = {
        "Time": 0.0,
        "Amount": 149.62
    }

    for i in range(1, 29):
        features[f"V{i}"] = 0.0

    return features


def test_ml_prediction_returns_expected_fields():
    result = predict_fraud_ml(get_transaction_features())

    assert "is_fraud" in result
    assert "fraud_probability" in result
    assert "risk_level" in result


def test_fraud_probability_is_valid():
    result = predict_fraud_ml(get_transaction_features())

    assert 0 <= result["fraud_probability"] <= 1


def test_risk_level_is_valid():
    result = predict_fraud_ml(get_transaction_features())

    assert result["risk_level"] in ["Low", "Medium", "High"]


def test_missing_features_are_rejected():
    features = get_transaction_features()
    del features["V1"]

    try:
        predict_fraud_ml(features)
        assert False, "Expected ValueError for missing feature"
    except ValueError:
        assert True
