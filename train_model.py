import os
import numpy as np
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score

DATASET = "creditcard.csv"
MODEL_DIR = "models"
MODEL_PATH = os.path.join(MODEL_DIR, "fraud_model.pkl")

os.makedirs(MODEL_DIR, exist_ok=True)

def make_demo_dataset(n=12000, random_state=42):
    """
    Creates a small demo dataset so the project can run immediately.
    For a CV/project submission, replace it with the real Kaggle
    Credit Card Fraud Detection dataset and rerun this script.
    """
    rng = np.random.default_rng(random_state)

    fraud = rng.random(n) < 0.08
    X = rng.normal(0, 1, (n, 28))

    # Create a learnable fraud pattern for the demo.
    X[fraud, 0] += 2.4
    X[fraud, 3] -= 2.0
    X[fraud, 9] += 1.7
    X[fraud, 14] -= 1.5

    time = rng.uniform(0, 172800, n)
    amount = np.exp(rng.normal(3.4, 1.2, n))
    amount[fraud] *= rng.uniform(1.3, 4.0, fraud.sum())

    columns = ["Time"] + [f"V{i}" for i in range(1, 29)] + ["Amount"]
    df = pd.DataFrame(
        np.column_stack([time, X, amount]),
        columns=columns
    )
    df["Class"] = fraud.astype(int)
    return df

if os.path.exists(DATASET):
    print(f"Loading real dataset: {DATASET}")
    df = pd.read_csv(DATASET)
else:
    print("creditcard.csv not found.")
    print("Using a generated demo dataset. Add creditcard.csv and rerun for real data.")
    df = make_demo_dataset()

required = ["Time"] + [f"V{i}" for i in range(1, 29)] + ["Amount", "Class"]
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f"Dataset is missing columns: {missing}")

X = df[["Time"] + [f"V{i}" for i in range(1, 29)] + ["Amount"]]
y = df["Class"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(
        class_weight="balanced",
        max_iter=2000,
        random_state=42
    ))
])

pipeline.fit(X_train, y_train)

pred = pipeline.predict(X_test)
prob = pipeline.predict_proba(X_test)[:, 1]

print("\nClassification Report:")
print(classification_report(y_test, pred, digits=4))

print("Confusion Matrix:")
print(confusion_matrix(y_test, pred))

print(f"ROC-AUC: {roc_auc_score(y_test, prob):.4f}")

joblib.dump(pipeline, MODEL_PATH)
print(f"\nModel saved to: {MODEL_PATH}")
