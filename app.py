from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import pandas as pd
import os

app = Flask(__name__)

# Load model and scaler
MODEL_PATH = 'models/best_model.pkl'
SCALER_PATH = 'models/scaler.pkl'

model = None
scaler = None

def load_resources():
    global model, scaler
    if os.path.exists(MODEL_PATH) and os.path.exists(SCALER_PATH):
        model = joblib.load(MODEL_PATH)
        scaler = joblib.load(SCALER_PATH)
        return True
    return False

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if model is None or scaler is None:
        if not load_resources():
            return jsonify({'error': 'Model not trained yet. Please run training script first.'}), 500
            
    try:
        data = request.json
        gender = 1 if data['gender'] == 'Male' else 0
        age = float(data['age'])
        attendance = float(data['attendance'])
        quiz = float(data['quiz'])
        assignment = float(data['assignment'])
        mid = float(data['mid'])
        
        # Prepare input for prediction (Gender, Age, Attendance, Quiz, Assignment, Mid)
        features = np.array([[gender, age, attendance, quiz, assignment, mid]])
        features_scaled = scaler.transform(features)
        
        prediction = model.predict(features_scaled)[0]
        
        # Ensure prediction is within 0-100 range
        prediction = max(0, min(100, prediction))
        
        return jsonify({
            'prediction': round(float(prediction), 2),
            'status': 'success'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    load_resources()
    app.run(debug=True, port=5000)
