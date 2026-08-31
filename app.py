from flask import Flask, render_template, request, jsonify
import os
import joblib
import numpy as np

app = Flask(__name__)

MODEL_PATH = "models/fraud_model.pkl"

def load_model():
    if not os.path.exists(MODEL_PATH):
        return None
    return joblib.load(MODEL_PATH)

model = load_model()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    global model

    if model is None:
        return jsonify({
            "error": "Model not found. Run: python train_model.py"
        }), 500

    try:
        data = request.get_json()

        amount = float(data.get("Amount", 0))
        time = float(data.get("Time", 0))

        features = [time]
        for i in range(1, 29):
            features.append(float(data.get(f"V{i}", 0)))
        features.append(amount)

        X = np.array(features, dtype=float).reshape(1, -1)

        prediction = int(model.predict(X)[0])
        probability = float(model.predict_proba(X)[0][1])

        result = "Fraudulent Transaction" if prediction == 1 else "Legitimate Transaction"

        return jsonify({
            "prediction": prediction,
            "result": result,
            "fraud_probability": round(probability * 100, 2),
            "risk_level": (
                "High" if probability >= 0.70
                else "Medium" if probability >= 0.30
                else "Low"
            )
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True)
