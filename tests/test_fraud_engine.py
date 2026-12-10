
from unittest.mock import patch

import numpy as np
import pytest

from backend.ml_predictor import predict_fraud_ml


class FakeModel:
    feature_names_in_ = [
        "Time",
        "Amount",
        *[f"V{i}" for i in range(1, 29)]
    ]

    def predict_proba(self, data):
        return np.array([[0.8, 0.2]])


def get_transaction_features():
    features = {
        "Time": 0.0,
        "Amount": 149.62
    }

    for i in range(1, 29):
        features[f"V{i}"] = 0.0

    return features


@patch("backend.ml_predictor.load_model")
def test_ml_prediction_returns_expected_fields(mock_load):
    mock_load.return_value = FakeModel()

    result = predict_fraud_ml(get_transaction_features())

    assert "is_fraud" in result
    assert "fraud_probability" in result
    assert "risk_level" in result


@patch("backend.ml_predictor.load_model")
def test_fraud_probability_is_valid(mock_load):
    mock_load.return_value = FakeModel()

    result = predict_fraud_ml(get_transaction_features())

    assert 0 <= result["fraud_probability"] <= 1


@patch("backend.ml_predictor.load_model")
def test_risk_level_is_valid(mock_load):
    mock_load.return_value = FakeModel()

    result = predict_fraud_ml(get_transaction_features())

    assert result["risk_level"] in ["Low", "Medium", "High"]


@patch("backend.ml_predictor.load_model")
def test_missing_features_are_rejected(mock_load):
    mock_load.return_value = FakeModel()

    features = get_transaction_features()
    del features["V1"]

    with pytest.raises(ValueError, match="Missing features"):
        predict_fraud_ml(features)
