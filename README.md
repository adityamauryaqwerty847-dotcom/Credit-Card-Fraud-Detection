# Credit Card Fraud Detection — Full-Stack ML Project

A web-based machine-learning project that predicts whether a credit-card transaction is potentially fraudulent.

## Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Flask
- HTML
- CSS
- JavaScript

## Project Structure

```text
credit_card_fraud_detection/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
├── creditcard.csv              # optional real dataset
│
├── models/
│   └── fraud_model.pkl         # generated after training
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## 1. Open the project

Open this folder in VS Code.

## 2. Create a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 4. Train the model

```bash
python train_model.py
```

If `creditcard.csv` is not present, the script creates a small demo dataset so you can test the complete application immediately.

For a proper portfolio/CV project, download the Kaggle Credit Card Fraud Detection dataset and place `creditcard.csv` in the project root, then run the training command again.

The expected dataset columns are:

```text
Time, V1, V2, ..., V28, Amount, Class
```

where `Class = 1` represents fraud and `Class = 0` represents a legitimate transaction.

## 5. Start the web application

```bash
python app.py
```

Open the address shown by Flask, normally:

```text
http://127.0.0.1:5000
```

## How prediction works

The frontend sends:

- Transaction Time
- Transaction Amount
- V1 through V28

to the Flask `/predict` endpoint.

The trained Scikit-learn pipeline:

1. Standardizes the numerical features.
2. Uses class-balanced Logistic Regression.
3. Predicts class 0 or 1.
4. Returns fraud probability and a Low/Medium/High risk level.

## Important note

The V1–V28 columns are anonymized PCA-transformed features in the common Credit Card Fraud Detection dataset. They are not ordinary fields such as card number, CVV, or customer name.

Do not use this demo as a real banking/fraud decision system. It is an educational portfolio project.

## CV description

**Credit Card Fraud Detection | Python, Pandas, Scikit-learn, Flask**

- Developed an end-to-end machine-learning application to classify potentially fraudulent credit-card transactions.
- Applied feature preprocessing and class-balancing using Scikit-learn's balanced Logistic Regression.
- Built a Flask-based web interface for real-time transaction prediction and fraud-probability scoring.
- Evaluated the model using precision, recall, F1-score, confusion matrix, and ROC-AUC.
