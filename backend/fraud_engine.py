
from backend.schemas import TransactionInput


def predict_fraud(transaction: TransactionInput) -> dict:
    risk_score = 0
    reasons = []

    # Check unusually large transactions
    if transaction.amount >= 50000:
        risk_score += 30
        reasons.append("Unusually large transaction amount")

    elif transaction.amount >= 10000:
        risk_score += 15
        reasons.append("Higher-than-usual transaction amount")

    # Check transaction frequency
    if transaction.transactions_last_24h >= 10:
        risk_score += 20
        reasons.append("High transaction frequency")

    # Check foreign transactions
    if transaction.is_foreign_transaction:
        risk_score += 20
        reasons.append("Transaction originated from a foreign location")

    # Check failed attempts
    if transaction.failed_attempts >= 3:
        risk_score += 20
        reasons.append("Multiple failed transaction attempts")

    # Check account age
    if transaction.account_age_days < 7:
        risk_score += 15
        reasons.append("Account is relatively new")

    risk_score = min(risk_score, 100)

    if risk_score >= 60:
        risk_level = "High"
    elif risk_score >= 30:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "is_fraud": risk_level == "High",
        "risk_score": risk_score,
        "risk_level": risk_level,
        "reasons": reasons or ["No major risk indicators detected"]
    }
