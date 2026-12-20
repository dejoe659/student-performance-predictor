"""Flask backend: shows the form, validates input, predicts, renders the dashboard."""
from flask import Flask, jsonify, render_template, request

from ml.predict import class_averages, predict_performance
from ml.recommendations import TARGETS, get_recommendations

app = Flask(__name__)

# name: (label, minimum, maximum)
FIELDS = {
    "previous_score": ("Previous exam score", 0, 100),
    "attendance": ("Attendance", 0, 100),
    "study_hours": ("Daily study hours", 0, 24),
    "assignment_completion": ("Assignment completion", 0, 100),
}


def validate(data):
    """Returns (clean_values, errors). Never trusts the browser."""
    errors, clean = {}, {}
    name = str(data.get("name", "")).strip()
    if not name:
        errors["name"] = "Enter the student's name."
    elif len(name) > 60:
        errors["name"] = "Name must be 60 characters or fewer."
    clean["name"] = name

    for key, (label, low, high) in FIELDS.items():
        raw = str(data.get(key, "")).strip()
        if raw == "":
            errors[key] = f"{label} is required."
            continue
        try:
            value = float(raw)
        except ValueError:
            errors[key] = f"{label} must be a number."
            continue
        if value != value or value in (float("inf"), float("-inf")):
            errors[key] = f"{label} must be a valid number."
        elif not low <= value <= high:
            errors[key] = f"{label} must be between {low} and {high}."
        else:
            clean[key] = value
    return clean, errors


def build_result(clean):
    level, probs = predict_performance(
        clean["previous_score"], clean["attendance"],
        clean["study_hours"], clean["assignment_completion"])
    lead, tips = get_recommendations(
        level, clean["previous_score"], clean["attendance"],
        clean["study_hours"], clean["assignment_completion"])
    return {"student": clean, "level": level, "probabilities": probs,
            "lead": lead, "tips": tips}


@app.route("/")
def index():
    return render_template("index.html", errors={}, values={})


@app.route("/predict", methods=["POST"])
def predict():
    clean, errors = validate(request.form)
    if errors:
        return render_template("index.html", errors=errors, values=request.form), 400
    try:
        result = build_result(clean)
    except Exception:
        app.logger.exception("Prediction failed")
        return render_template("index.html", errors={"form": "Prediction failed. Please try again."},
                               values=request.form), 500
    result["averages"] = class_averages()
    result["targets"] = [TARGETS["previous_score"], TARGETS["attendance"],
                         TARGETS["study_hours"], TARGETS["assignment_completion"]]
    return render_template("dashboard.html", r=result)


@app.route("/api/predict", methods=["POST"])
def api_predict():
    """JSON version, handy for testing:  curl -X POST -H 'Content-Type: application/json' ..."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object."}), 400
    clean, errors = validate(data)
    if errors:
        return jsonify({"errors": errors}), 400
    return jsonify(build_result(clean))


@app.errorhandler(404)
def not_found(_):
    return render_template("index.html", errors={"form": "Page not found."}, values={}), 404


if __name__ == "__main__":
    app.run(debug=True)
