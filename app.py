from flask import Flask, request, jsonify, render_template
import joblib
import traceback
from feature_extraction import extract_features
import os
import pandas as pd

app = Flask(__name__)

# Load the trained model
MODEL_PATH = 'model.pkl'
if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
else:
    model = None
    print(f"Warning: {MODEL_PATH} not found. Please train the model first.")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    global model

    if model is None:
        # Try loading again in case it was trained after server start
        if os.path.exists(MODEL_PATH):
            model = joblib.load(MODEL_PATH)
        else:
            return jsonify({
                'error': 'Model is not trained yet. Please train the model first.'
            }), 500

    try:
        data = request.json
        url = data.get('url', '')

        if not url:
            return jsonify({'error': 'URL is required'}), 400

        if not url.startswith('http://') and not url.startswith('https://'):
            url = 'http://' + url

        features = extract_features(url)

        # Expected feature order based on training
        feature_order = [
            'url_length', 'has_ip', 'num_dots', 'is_https',
            'has_at_symbol', 'num_subdomains', 'is_shortened',
            'has_hyphen', 'digit_count', 'special_char_count',
            'has_suspicious_keyword'
        ]

        # Create DataFrame with exact column order
        feature_df = pd.DataFrame([features], columns=feature_order)

        # Predict
        prediction = model.predict(feature_df)[0]

        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba(feature_df)[0]
            confidence = float(max(probabilities) * 100)

            if prediction == 1:
                phishing_prob = probabilities[1] * 100
            else:
                phishing_prob = probabilities[1] * 100 if len(probabilities) > 1 else 0
        else:
            confidence = 100.0
            phishing_prob = 100.0 if prediction == 1 else 0.0

        if prediction == 1:
            result_label = 'Phishing'
            risk_level = 'High'
        else:
            if phishing_prob > 30:
                result_label = 'Suspicious'
                risk_level = 'Medium'
                confidence = float(phishing_prob)
            else:
                result_label = 'Safe'
                risk_level = 'Low'

        return jsonify({
            'url': url,
            'prediction': result_label,
            'confidence': round(confidence, 2),
            'risk_level': risk_level,
            'features': features
        })

    except Exception as e:
        print(traceback.format_exc())
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False, use_reloader=False, port=5000)
