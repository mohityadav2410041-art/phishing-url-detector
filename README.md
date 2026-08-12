# 🛡️ PhishGuard — AI Phishing URL Detection

PhishGuard is a machine learning-powered web application that detects phishing URLs in real time. It analyzes a URL's structural features and classifies it as **Safe**, **Suspicious**, or **Phishing** using a trained ML model served through a Flask backend.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python) ![Flask](https://img.shields.io/badge/Flask-2.x-lightgrey?logo=flask) ![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange?logo=scikit-learn) ![XGBoost](https://img.shields.io/badge/XGBoost-included-green)

---

## ✨ Features

- **Real-time URL scanning** — paste any URL and get an instant threat assessment
- **11 extracted features** — including IP detection, HTTPS usage, subdomain count, suspicious keywords, and more
- **Multi-model training** — automatically selects the best model from Logistic Regression, Decision Tree, Random Forest, Naive Bayes, SVM, and XGBoost
- **Confidence score & risk level** — percentage confidence and Low / Medium / High risk rating
- **Dark/Light mode** — toggle between themes with persistent preference
- **Glassmorphism UI** — modern, animated interface built with Bootstrap 5

---

## 🗂️ Project Structure

```
phishguard/
│
├── app.py                  # Flask server & /predict API endpoint
├── feature_extraction.py   # URL feature engineering logic
├── generate_dataset.py     # Synthetic dataset generator
├── train_model.py          # Model training & evaluation script
├── dataset.csv             # Generated training dataset
├── model.pkl               # Saved best-performing model
├── requirements.txt        # Python dependencies
│
└── templates/
    └── index.html          # Frontend UI
└── static/
    ├── style.css           # Styling (glassmorphism, dark/light theme)
    └── script.js           # Frontend logic & API calls
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/mohityadav2410041-art/phishing-url-detector.git
cd phishing-url-detector
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Generate the dataset

```bash
python generate_dataset.py
```

### 4. Train the model

This will train six models, print a comparison, and save the best one as `model.pkl`.

```bash
python train_model.py
```

### 5. Run the app

```bash
python app.py
```

Then open your browser and go to `http://localhost:5000`.

---

## 🔍 How It Works

### Feature Extraction

Every URL is broken down into 11 features before classification:

| Feature | Description |
|---|---|
| `url_length` | Total character length of the URL |
| `has_ip` | Whether the URL contains an IP address instead of a domain |
| `num_dots` | Number of dots in the URL |
| `is_https` | Whether the URL uses HTTPS |
| `has_at_symbol` | Presence of `@` (can redirect browsers) |
| `num_subdomains` | Number of subdomain levels |
| `is_shortened` | Whether the URL uses a shortening service (bit.ly, tinyurl, etc.) |
| `has_hyphen` | Hyphen in the domain name |
| `digit_count` | Total digits in the URL |
| `special_char_count` | Count of `?`, `=`, `&`, `%`, `#`, `_`, `~` |
| `has_suspicious_keyword` | Presence of keywords like `login`, `verify`, `bank`, `secure`, etc. |

### Model Selection

`train_model.py` trains and evaluates all six models on an 80/20 train-test split and automatically saves the highest-accuracy model as `model.pkl`.

### Prediction Logic

| Result | Condition |
|---|---|
| **Phishing** 🔴 | Model predicts class `1` |
| **Suspicious** 🟡 | Model predicts class `0` but phishing probability > 30% |
| **Safe** 🟢 | Model predicts class `0` and phishing probability ≤ 30% |

---

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| ML | scikit-learn, XGBoost, joblib |
| Feature Engineering | tldextract, urllib, re |
| Frontend | HTML5, Bootstrap 5, Vanilla JS |
| Fonts & Icons | Google Fonts (Outfit), Font Awesome |

---

## 📦 Requirements

```
Flask
scikit-learn
pandas
numpy
xgboost
joblib
tldextract
requests
```

Install all with:

```bash
pip install -r requirements.txt
```

---

## ⚠️ Disclaimer

PhishGuard is a demonstration project trained on a synthetic dataset. It is **not intended for production security use**. For real-world phishing detection, consider integrating with threat intelligence APIs (e.g., Google Safe Browsing, VirusTotal).

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
