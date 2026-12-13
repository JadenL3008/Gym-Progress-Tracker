def find_primary_session(sessions, week_number, exercise_name):
    matching_sessions = []
    for session in sessions:
        if session["Week"] == week_number and exercise_name in session["exercises"]:
            matching_sessions.append(session["exercises"][exercise_name])

    if len(matching_sessions) == 0:
        return None

    best = matching_sessions[0]
    for candidate in matching_sessions[1:]:
        if candidate["Primary_set"]["weight"] > best["Primary_set"]["weight"]:
            best = candidate
        elif candidate["Primary_set"]["weight"] == best["Primary_set"]["weight"]:
            if candidate["Primary_set"]["reps"] > best["Primary_set"]["reps"]:
                best = candidate

    return best


def classify_progress(prev_exercise, curr_exercise, target_min):
    prev_weight = prev_exercise["Primary_set"]["weight"]
    prev_reps = prev_exercise["Primary_set"]["reps"]
    curr_weight = curr_exercise["Primary_set"]["weight"]
    curr_reps = curr_exercise["Primary_set"]["reps"]

    if curr_weight > prev_weight:
        if curr_reps < target_min:
            return "Overreached"
        else:
            return "Progressed"
    elif curr_weight == prev_weight:
        if curr_reps > prev_reps:
            return "Progressed"
        elif curr_reps == prev_reps:
            return "Stagnant"
        else:
            return "Regressed"
    else:
        return "Regressed"


def get_all_exercise_names(sessions):
    names = []
    for session in sessions:
        for exercise_name in session["exercises"]:
            if exercise_name not in names:
                names.append(exercise_name)
    return names


def get_exercise_weeks(sessions, exercise_name):
    weeks = []
    for session in sessions:
        if exercise_name in session["exercises"] and session["Week"] not in weeks:
            weeks.append(session["Week"])
    weeks.sort()
    return weeks


def get_primary_verdicts(sessions, exercise_name, target_min):
    weeks = get_exercise_weeks(sessions, exercise_name)
    

    verdicts = {}
    for position in range(1, len(weeks)):
        previous_week = weeks[position - 1]
        week = weeks[position]

        prev_exercise = find_primary_session(sessions, previous_week, exercise_name)
        curr_exercise = find_primary_session(sessions, week, exercise_name)

        weight_change = round(curr_exercise["Primary_set"]["weight"] - prev_exercise["Primary_set"]["weight"], 2)
        rep_change = curr_exercise["Primary_set"]["reps"] - prev_exercise["Primary_set"]["reps"]

        verdicts[week] = {
            "vs_week": previous_week,
            "verdict": classify_progress(prev_exercise, curr_exercise, target_min),
            "weight_change": weight_change,
            "rep_change": rep_change
        }

    return verdicts


def get_progress_advice(sessions, exercise_name, target_max):
    weeks = get_exercise_weeks(sessions, exercise_name)

    if len(weeks) == 0:
        return None

    latest_week = weeks[-1]
    latest_exercise = find_primary_session(sessions, latest_week, exercise_name)

    if latest_exercise["Primary_set"]["reps"] >= target_max:
        return "Ready to increase weight"
    else:
        return "Keep building reps"

def describe_change(weight_change, rep_change):
    parts = []

    if weight_change != 0:
        parts.append(f"{weight_change:+} kg")

    if rep_change != 0:
        if abs(rep_change) == 1:
            word = "rep"
        else:
            word = "reps"
        parts.append(F"{rep_change:+} {word}")

    if len(parts) == 0:
        return "no change"

    return ", ".join(parts)

