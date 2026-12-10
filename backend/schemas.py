
from pydantic import BaseModel, Field


class TransactionInput(BaseModel):
    amount: float = Field(
        gt=0,
        le=10000000,
        description="Transaction amount"
    )

    transactions_last_24h: int = Field(
        ge=0,
        le=1000
    )

    account_age_days: int = Field(
        ge=0
    )

    is_foreign_transaction: bool

    failed_attempts: int = Field(
        ge=0,
        le=100
    )


class FraudPrediction(BaseModel):
    is_fraud: bool
    risk_score: float
    risk_level: str
    reasons: list[str]
