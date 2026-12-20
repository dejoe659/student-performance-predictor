"""Turns a student's numbers into plain-language advice."""

TARGETS = {
    "previous_score": 70,
    "attendance": 85,
    "study_hours": 3,
    "assignment_completion": 85,
}


def get_recommendations(level, previous_score, attendance, study_hours, assignment_completion):
    tips = []
    if attendance < TARGETS["attendance"]:
        tips.append(f"Raise attendance from {attendance:g}% towards {TARGETS['attendance']}%. "
                    "Classes are where most exam topics are explained.")
    if study_hours < TARGETS["study_hours"]:
        tips.append(f"Study {TARGETS['study_hours']} hours a day instead of {study_hours:g}. "
                    "Short daily sessions beat last-minute cramming.")
    if assignment_completion < TARGETS["assignment_completion"]:
        tips.append(f"Finish more assignments (now {assignment_completion:g}%). "
                    "They are practice for the exam.")
    if previous_score < TARGETS["previous_score"]:
        tips.append("Review the topics lost marks in your last exam and ask your teacher about them.")

    if level == "High":
        lead = "Strong habits. Keep this routine going."
        if not tips:
            tips.append("Try helping classmates with difficult topics. Teaching strengthens your own understanding.")
    elif level == "Average":
        lead = "You are on track. A few improvements can move you up."
    else:
        lead = "Performance is at risk. Start with one change this week, then add the next."
    if not tips:
        tips.append("Maintain your current habits and keep revising regularly.")
    return lead, tips
