
import unittest

from backend.schemas import TransactionInput
from backend.fraud_engine import predict_fraud


class TestFraudEngine(unittest.TestCase):

    def test_low_risk_transaction(self):
        transaction = TransactionInput(
            amount=500,
            transactions_last_24h=1,
            account_age_days=365,
            is_foreign_transaction=False,
            failed_attempts=0
        )

        result = predict_fraud(transaction)

        self.assertEqual(result["risk_level"], "Low")
        self.assertFalse(result["is_fraud"])

    def test_high_risk_transaction(self):
        transaction = TransactionInput(
            amount=100000,
            transactions_last_24h=15,
            account_age_days=2,
            is_foreign_transaction=True,
            failed_attempts=5
        )

        result = predict_fraud(transaction)

        self.assertEqual(result["risk_level"], "High")
        self.assertTrue(result["is_fraud"])

    def test_risk_score_never_exceeds_100(self):
        transaction = TransactionInput(
            amount=100000,
            transactions_last_24h=20,
            account_age_days=1,
            is_foreign_transaction=True,
            failed_attempts=10
        )

        result = predict_fraud(transaction)

        self.assertLessEqual(result["risk_score"], 100)


if __name__ == "__main__":
    unittest.main()
