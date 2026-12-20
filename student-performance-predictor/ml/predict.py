"""Loads the saved model and predicts one student's performance level.

Uses only numpy/scikit-learn (no pandas) so the Vercel bundle stays small.
If model.pkl can't be loaded (for example a scikit-learn version mismatch),
it retrains from the CSV in about a second instead of crashing.
"""
import csv
import os
import joblib
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE, "..", "data", "students.csv")
MODEL_PATH = os.path.join(BASE, "..", "model", "model.pkl")

FEATURES = ["previous_score", "attendance", "study_hours", "assignment_completion"]
_model = None


def _read_csv():
    with open(DATA_PATH, newline="") as f:
        rows = list(csv.DictReader(f))
    X = np.array([[float(r[c]) for c in FEATURES] for r in rows])
    y = np.array([r["performance"] for r in rows])
    return X, y


def _retrain():
    from sklearn.ensemble import RandomForestClassifier
    X, y = _read_csv()
    return RandomForestClassifier(n_estimators=100, max_depth=6, random_state=42).fit(X, y)


def get_model():
    global _model
    if _model is None:
        try:
            _model = joblib.load(MODEL_PATH)
        except Exception:
            _model = _retrain()
    return _model


def predict_performance(previous_score, attendance, study_hours, assignment_completion):
    """Returns (label, {label: probability %}) for one student."""
    model = get_model()
    x = np.array([[previous_score, attendance, study_hours, assignment_completion]])
    label = str(model.predict(x)[0])
    probs = {str(c): round(float(p) * 100, 1)
             for c, p in zip(model.classes_, model.predict_proba(x)[0])}
    return label, probs


def class_averages():
    """Average habits of Low/Average/High students in the training data (for charts)."""
    X, y = _read_csv()
    out = {}
    for label in ["Low", "Average", "High"]:
        out[label] = [round(float(v), 1) for v in X[y == label].mean(axis=0)]
    return out
