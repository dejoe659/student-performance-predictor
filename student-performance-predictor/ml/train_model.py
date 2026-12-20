"""Trains the Random Forest and saves it to model/model.pkl.

Run:  python ml/train_model.py
"""
import os
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

BASE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE, "..", "data", "students.csv")
MODEL_PATH = os.path.join(BASE, "..", "model", "model.pkl")

FEATURES = ["previous_score", "attendance", "study_hours", "assignment_completion"]
TARGET = "performance"


def train():
    df = pd.read_csv(DATA_PATH)
    X, y = df[FEATURES].values, df[TARGET].values

    # 80% to learn from, 20% kept hidden to test honestly
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)

    model = RandomForestClassifier(n_estimators=100, max_depth=6, random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print(f"Accuracy on unseen students: {accuracy:.1%}\n")
    print(classification_report(y_test, predictions))

    print("Which habits matter most to the model:")
    for name, score in sorted(zip(FEATURES, model.feature_importances_), key=lambda p: -p[1]):
        print(f"  {name:<22} {score:.2f}")

    joblib.dump(model, MODEL_PATH)
    print("\nModel saved to", os.path.abspath(MODEL_PATH))
    return accuracy


if __name__ == "__main__":
    train()
