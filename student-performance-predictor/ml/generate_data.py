"""Creates data/students.csv: 300 made-up students with a known performance level.

Run once:  python ml/generate_data.py
Real data is better, but this gives beginners a realistic starting point.
"""
import os
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
N = 300

previous_score = rng.normal(60, 18, N).clip(10, 100)
attendance = (previous_score * 0.4 + rng.normal(52, 14, N)).clip(30, 100)
study_hours = (previous_score / 100 * 4 + rng.normal(1.5, 1.0, N)).clip(0, 10)
assignments = (previous_score * 0.5 + rng.normal(45, 15, N)).clip(10, 100)

# Hidden "true" score that decides the label (the model has to discover this pattern)
index = (0.40 * previous_score + 0.20 * attendance
         + 0.20 * (study_hours * 10) + 0.20 * assignments
         + rng.normal(0, 3, N))

labels = np.where(index >= 68, "High", np.where(index >= 52, "Average", "Low"))

df = pd.DataFrame({
    "previous_score": previous_score.round(1),
    "attendance": attendance.round(1),
    "study_hours": study_hours.round(1),
    "assignment_completion": assignments.round(1),
    "performance": labels,
})
out = os.path.join(os.path.dirname(__file__), "..", "data", "students.csv")
df.to_csv(out, index=False)
print(df["performance"].value_counts())
print("Saved", os.path.abspath(out))
