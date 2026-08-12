import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import joblib
import warnings

# Suppress specific warnings if needed
warnings.filterwarnings('ignore')

def train_and_evaluate():
    print("Loading dataset...")
    try:
        df = pd.read_csv('dataset.csv')
    except FileNotFoundError:
        print("Error: dataset.csv not found. Please run generate_dataset.py first.")
        return

    X = df.drop(columns=['url', 'label'])
    y = df['label']

    print("Splitting dataset...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000),
        "Decision Tree": DecisionTreeClassifier(random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
        "Naive Bayes": GaussianNB(),
        "SVM": SVC(probability=True, random_state=42),
        "XGBoost": XGBClassifier(eval_metric='logloss', random_state=42)
    }

    best_model = None
    best_accuracy = 0
    best_name = ""

    print("\nTraining and comparing models...\n")
    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        
        print(f"--- {name} ---")
        print(f"Accuracy: {acc:.4f}")
        
        if acc > best_accuracy:
            best_accuracy = acc
            best_model = model
            best_name = name

    print("\n" + "="*40)
    print(f"Best Model: {best_name} with Accuracy: {best_accuracy:.4f}")
    print("="*40)

    # Detailed report for the best model
    print("\nDetailed Report for Best Model:")
    y_pred_best = best_model.predict(X_test)
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred_best))
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred_best))

    # Save the best model
    print(f"\nSaving {best_name} as 'model.pkl'...")
    joblib.dump(best_model, 'model.pkl')
    print("Model saved successfully!")

if __name__ == "__main__":
    train_and_evaluate()
