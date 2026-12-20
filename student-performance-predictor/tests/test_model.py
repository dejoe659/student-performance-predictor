import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app import app, validate
from ml.predict import predict_performance

GOOD = {"name": "Ada", "previous_score": 85, "attendance": 95, "study_hours": 4, "assignment_completion": 90}


def test_strong_student_is_high():
    assert predict_performance(88, 96, 5, 92)[0] == "High"


def test_weak_student_is_low():
    assert predict_performance(30, 45, 0.5, 25)[0] == "Low"


def test_probabilities_sum_to_100():
    _, probs = predict_performance(60, 70, 2, 60)
    assert abs(sum(probs.values()) - 100) < 0.5


def test_validation_accepts_good_input():
    clean, errors = validate(GOOD)
    assert not errors and clean["attendance"] == 95


def test_validation_rejects_bad_input():
    _, errors = validate({"name": "", "previous_score": "abc", "attendance": 150, "study_hours": -1})
    assert set(errors) == {"name", "previous_score", "attendance", "study_hours", "assignment_completion"}


def test_pages_work():
    c = app.test_client()
    assert c.get("/").status_code == 200
    assert c.post("/predict", data=GOOD).status_code == 200
    assert c.post("/predict", data={**GOOD, "attendance": "500"}).status_code == 400
    r = c.post("/api/predict", json=GOOD)
    assert r.status_code == 200 and r.get_json()["level"] in ("Low", "Average", "High")
    assert c.post("/api/predict", data="nope").status_code == 400
