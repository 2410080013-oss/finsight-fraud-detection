\# FinSight — Model Evaluation Report



\## 1. Overview



FinSight uses a Machine Learning pipeline to identify potentially fraudulent credit card transactions.



The model uses Logistic Regression with feature scaling through StandardScaler and class balancing to address the imbalance between legitimate and fraudulent transactions.



\## 2. Model Configuration



| Component | Configuration |

|---|---|

| Algorithm | Logistic Regression |

| Feature Scaling | StandardScaler |

| Class Imbalance | class\_weight="balanced" |

| Train-Test Split | 80:20 |

| Split Strategy | Stratified |

| Evaluation | Holdout test set |



\## 3. Evaluation Metrics



The following metrics were recorded during model evaluation:



| Metric | Result |

|---|---:|

| ROC-AUC | 0.9721 |

| PR-AUC | 0.7190 |

| Fraud Precision | 0.06 |

| Fraud Recall | 0.92 |



\## 4. Confusion Matrix



The recorded confusion matrix is:



| | Predicted Legitimate | Predicted Fraud |

|---|---:|---:|

| Actual Legitimate | 55,478 | 1,386 |

| Actual Fraud | 8 | 90 |



\### Interpretation



\- True Negatives: 55,478 legitimate transactions correctly identified.

\- False Positives: 1,386 legitimate transactions incorrectly flagged.

\- False Negatives: 8 fraudulent transactions missed.

\- True Positives: 90 fraudulent transactions correctly identified.



\## 5. Key Findings



\- The model achieved a ROC-AUC of 0.9721.

\- Fraud recall of 0.92 indicates that the model detected most fraudulent transactions in the evaluated test set.

\- Fraud precision of 0.06 indicates that many transactions flagged as fraud were actually legitimate.

\- The model demonstrates strong fraud detection sensitivity but produces a high number of false alarms.



\## 6. Limitations



\- Low fraud precision can lead to unnecessary transaction reviews.

\- The evaluation uses a particular train-test split and may not represent future transaction patterns.

\- Performance may change when the model encounters new or previously unseen fraud patterns.

\- The current model should not be considered production-ready without additional validation.



\## 7. Future Improvements



1\. Tune the classification threshold to balance precision and recall.

2\. Evaluate additional classification algorithms.

3\. Apply cross-validation for more reliable performance estimates.

4\. Monitor model performance on new transaction data.

5\. Investigate techniques to reduce false positives.

6\. Add explainability features to help understand individual predictions.



\## 8. Conclusion



The FinSight fraud detection model demonstrates promising ability to identify fraudulent transactions. However, its low precision highlights the need for further optimization.



Future improvements will focus on reducing false positives while maintaining strong fraud detection performance.

