
import argparse
from pathlib import Path

import joblib
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    average_precision_score,
    classification_report,
    confusion_matrix,
    roc_auc_score
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


ROOT_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = ROOT_DIR / "models"


def train_model(data_path):
    print("Loading transaction dataset...")

    data = pd.read_csv(data_path)

    if "Class" not in data.columns:
        raise ValueError("Dataset must contain a 'Class' column.")

    if data.isnull().any().any():
        raise ValueError("Dataset contains missing values. Clean it first.")

    if set(data["Class"].unique()) != {0, 1}:
        raise ValueError("Class column must contain both 0 and 1.")

    X = data.drop(columns=["Class"])
    y = data["Class"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    model = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression(
            class_weight="balanced",
            max_iter=1000,
            random_state=42
        ))
    ])

    print("Training fraud detection model...")
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]

    print("\nClassification Report:")
    print(classification_report(
        y_test,
        predictions,
        zero_division=0
    ))

    print("Confusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    print(
        "ROC-AUC:",
        round(roc_auc_score(y_test, probabilities), 4)
    )

    print(
        "PR-AUC:",
        round(average_precision_score(y_test, probabilities), 4)
    )

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    model_path = MODEL_DIR / "fraud_pipeline.joblib"
    joblib.dump(model, model_path)

    print(f"\nModel saved to: {model_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Train the FinSight fraud detection model."
    )

    parser.add_argument(
        "--data",
        required=True,
        help="Path to the transaction CSV dataset."
    )

    args = parser.parse_args()
    train_model(args.data)
