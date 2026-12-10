

# FinSight — Explainable Fraud Detection Platform



An end-to-end machine learning project that analyzes financial transactions and estimates fraud probability using Python, Scikit-learn, and FastAPI.



## Overview



FinSight uses supervised machine learning to identify potentially fraudulent transactions.



### Key Features

- Data preprocessing and feature scaling

- Logistic Regression with class balancing

- Fraud probability prediction

- Risk-level classification

- REST API using FastAPI

- Automated testing using Pytest



## Architecture



```text

Credit Card Dataset

&#x20;       |

Data Preprocessing

&#x20;       |

Train / Test Split

&#x20;       |

StandardScaler

&#x20;       |

Logistic Regression

&#x20;       |

Saved ML Pipeline

&#x20;       |

FastAPI Prediction API

&#x20;       |

Fraud Probability + Risk Level

```



## Technology Stack



| Technology | Purpose |

|---|---|

| Python | Core programming |

| Pandas & NumPy | Data processing |

| Scikit-learn | Machine learning |

| Joblib | Model persistence |

| FastAPI | REST API |

| Pydantic | Input validation |

| Pytest | Automated testing |



## Dataset



Source: [Credit Card Fraud Detection — Kaggle](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)



Download `creditcard.csv` and place it inside the `data/` directory.



The dataset and trained model are excluded from GitHub.



## Model Performance



Initial evaluation using a stratified 80/20 train-test split:



| Metric | Result |

|---|---:|

| ROC-AUC | 0.9721 |

| PR-AUC | 0.7190 |

| Fraud Recall | 0.92 |

| Fraud Precision | 0.06 |



**Model limitation:** The model detects most fraud cases in this evaluation, but its low fraud precision means it also flags many legitimate transactions. Threshold tuning and further validation are required.



## Installation



Clone the repository:



```bash

git clone https://github.com/2410080013-oss/finsight-fraud-detection.git

cd finsight-fraud-detection

```



Install dependencies:



```bash

pip install -r requirements.txt

```



Place the dataset at:



```text

data/creditcard.csv

```



## Train the Model



```bash

python -m ml.train --data data/creditcard.csv

```



The trained model is saved at:



```text

models/fraud_pipeline.joblib

```



## Run the API



```bash

python -m uvicorn backend.main:app --reload

```



API documentation:



http://127.0.0.1:8000/docs

## Run with Docker

Make sure you have downloaded the dataset, trained the model, and generated `models/fraud_pipeline.joblib` before building the Docker image.

Build the Docker image:

```bash
docker build -t finsight-fraud-detection:v1 .
```

Start the container:

```bash
docker run -d --name finsight-api -p 8000:8000 finsight-fraud-detection:v1
```

Open the API documentation:

http://localhost:8000/docs

Check the container:

```bash
docker ps
```

View container logs:

```bash
docker logs finsight-api
```

Stop the container:

```bash
docker stop finsight-api
```

The dataset and trained model are kept out of the Git repository. Users must generate the model locally before building the Docker image.



## API Endpoints



| Method | Endpoint | Description |

|---|---|---|

| GET | `/` | Welcome message |

| GET | `/health` | Health check |

| POST | `/predict` | Fraud prediction |



## Run Tests



```bash

python -m pytest -v

```



Latest local test result: **9 tests passed.**



## Future Improvements



- Interactive analytics dashboard

- Model threshold optimization

- Explainable AI using SHAP

- Model comparison

- Secure deployment



## Disclaimer



This project is for educational and research purposes. Predictions are estimates and should not be treated as definitive financial decisions.



## License



MIT License.
