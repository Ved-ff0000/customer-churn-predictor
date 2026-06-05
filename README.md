# Customer Churn Prediction System

## Overview

This project is an end-to-end Machine Learning application that predicts customer churn for a telecommunications company. The model analyzes customer demographics, service subscriptions, and billing information to determine whether a customer is likely to leave the service.

The solution includes data preprocessing, feature engineering, model training, evaluation, and deployment through a Flask REST API for real-time predictions.

---

## Features

* Data cleaning and preprocessing
* Feature engineering and encoding
* Random Forest and XGBoost model training
* Hyperparameter tuning
* Model evaluation using classification metrics
* Flask REST API for real-time predictions
* Deployment-ready architecture

---

## Dataset

Dataset: IBM Telco Customer Churn Dataset

* Records: 7,043 customers
* Features: Customer demographics, account information, services, and billing details
* Target Variable: Churn (Yes/No)

---

## Tech Stack

### Programming Language

* Python

### Libraries

* Pandas
* NumPy
* Scikit-learn
* XGBoost
* Joblib
* Flask

### Deployment

* Render

---

## Project Structure

```text
customer-churn-prediction/
│
├── app.py
├── churn_pipeline.pkl
├── requirements.txt
├── README.md
├── notebooks/
│   └── churn_analysis.ipynb
│
└── screenshots/
```

---

## Model Development

### Data Preprocessing

* Missing value handling
* Data type conversion
* Feature selection
* One-Hot Encoding using Scikit-learn Pipeline

### Models Evaluated

* Random Forest Classifier
* XGBoost Classifier

### Best Model

* Random Forest Classifier

---

## Model Performance

| Metric    | Score          |
| --------- | -------------- |
| Accuracy  | 87%            |
| Precision | Add Your Value |
| Recall    | Add Your Value |
| F1-Score  | Add Your Value |

---

## API Endpoint

### Predict Customer Churn

**POST** `/predict`

### Sample Request

```json
{
  "gender": "Male",
  "SeniorCitizen": 0,
  "Partner": "Yes",
  "Dependents": "No",
  "tenure": 12,
  "PhoneService": "Yes",
  "MultipleLines": "No",
  "InternetService": "Fiber optic",
  "OnlineSecurity": "No",
  "OnlineBackup": "Yes",
  "DeviceProtection": "Yes",
  "TechSupport": "No",
  "StreamingTV": "Yes",
  "StreamingMovies": "Yes",
  "Contract": "Month-to-month",
  "PaperlessBilling": "Yes",
  "PaymentMethod": "Electronic check",
  "MonthlyCharges": 80,
  "TotalCharges": 900
}
```

### Sample Response

```json
{
  "prediction": 1
}
```

* 1 = Customer likely to churn
* 0 = Customer likely to stay

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd customer-churn-prediction
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Flask application:

```bash
python app.py
```

---

## Future Improvements

* Streamlit dashboard for interactive predictions
* Probability-based churn risk scoring
* SHAP explainability visualizations
* Docker containerization
* CI/CD deployment pipeline
* Cloud database integration

---

## Author

Ved Srish B

Aspiring Data Analyst | Machine Learning Enthusiast | Python Developer
