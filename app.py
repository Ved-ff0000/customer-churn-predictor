from flask import Flask, request, jsonify
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load("notebooks/churn_pipeline.pkl")

@app.route('/')
def home():
    return "Welcome to the Customer Churn Prediction API!"

@app.route('/predict', methods=['POST'])
def predict():

    data = request.json

    input_df = pd.DataFrame([data])

    prediction = model.predict(input_df)

    return jsonify({
        "prediction": int(prediction[0])
    })

if __name__ == "__main__":
    app.run(debug=True)

