from Primary_tracker import get_all_exercise_names, get_primary_verdicts, get_progress_advice
from Secondary_set_fatigue_tracker import detect_fatigue_flags, calculate_weekly_first_secondary_set, Red_Flag, Early_Watch


def build_report_data (sessions, target_min, target_max):
    report_data = {}
    secondary_weekly = calculate_weekly_first_secondary_set(sessions)
    for exercise_name in get_all_exercise_names(sessions):
        secondary_values = secondary_weekly.get(exercise_name, {})
        report_data[exercise_name] = {
            "Verdict": get_primary_verdicts(sessions, exercise_name, target_min),
            "Progress advice": get_progress_advice(sessions, exercise_name, target_max),
            "Secondary E1rm": secondary_values,
            "Fatigue flags": detect_fatigue_flags(secondary_values)
            }
    return report_data

def get_flagged_weeks(data):
    flagged_weeks = []
    for week, result in data["Verdict"].items():
        if result["verdict"] in ["Regressed", "Overreached"]:
            flagged_weeks.append(week)

    for week, flag in data["Fatigue flags"]["by_week"].items():
        if flag in [Red_Flag, Early_Watch] and week not in flagged_weeks:
            flagged_weeks.append(week)

    flagged_weeks.sort()
    return flagged_weeks

def get_exercise_week_notes(sessions, exercise_name, week_number):
    notes = []
    for session in sessions:
        if session["Week"] == week_number and exercise_name in session["exercises"]:
            note = session["exercises"][exercise_name].get("note", "")
            if note.strip() != "":
                notes.append(note)
    return notes
            
def get_session_notes_by_week(sessions):
    notes_by_week = {}
    for session in sessions:
        note = session.get("Note", "")
        if note.strip() != "":
            week = session["Week"]
            if week not in notes_by_week:
                notes_by_week[week] = []
            notes_by_week[week].append(note)
    return notes_by_week





