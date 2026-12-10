
from pathlib import Path

import joblib
import pandas as pd


ROOT_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT_DIR / "models" / "fraud_pipeline.joblib"

model = joblib.load(MODEL_PATH)


def predict_fraud_ml(features: dict) -> dict:
    expected_features = list(model.feature_names_in_)

    missing_features = [
        feature for feature in expected_features
        if feature not in features
    ]

    extra_features = [
        feature for feature in features
        if feature not in expected_features
    ]

    if missing_features or extra_features:
        raise ValueError(
            f"Missing features: {missing_features}; "
            f"Unexpected features: {extra_features}"
        )

    input_data = pd.DataFrame(
        [[features[name] for name in expected_features]],
        columns=expected_features
    )

    probability = float(
        model.predict_proba(input_data)[0][1]
    )

    prediction = probability >= 0.5

    if probability >= 0.5:
        risk_level = "High"
    elif probability >= 0.2:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "is_fraud": bool(prediction),
        "fraud_probability": round(probability, 4),
        "risk_level": risk_level
    }
