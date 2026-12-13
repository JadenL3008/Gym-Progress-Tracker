Secondary_Tolerance = 0.03

Insufficient_Data = "Insufficient data"
No_Flag = "No flag"
Early_Watch = "Early watch"
Red_Flag = "Red flag"

def calculate_e1rm(weight, reps):
    if weight is None or reps is None:
        return None
    if weight <= 0 or reps <= 0:
        return None
    return weight * (1 + reps / 30)

def get_first_secondary_set(exercise_entry):
    remaining_sets = exercise_entry.get("remaining_sets", [])
    if len(remaining_sets) == 0:
        return None
    return remaining_sets[0]

def calculate_weekly_first_secondary_set(sessions):
    collected = {}
    for session in sessions:    
        week = session["Week"]
        for exercise_name, exercise_entry in session["exercises"].items():
            secondary_set = get_first_secondary_set(exercise_entry)
            if secondary_set is None:
                continue

            e1rm = calculate_e1rm(weight = secondary_set["weight"], reps = secondary_set["reps"])
            if e1rm is None:
                continue

            if exercise_name not in collected:
                collected[exercise_name] = {}
            if week not in collected[exercise_name]:
                collected[exercise_name][week] = []
                
            collected[exercise_name][week].append(e1rm) 

    weekly_averages = {}
    for exercise_name, weeks in collected.items():
        weekly_averages[exercise_name] = {}
        for week, values in weeks.items():
              weekly_averages[exercise_name][week] = sum(values) / len(values)

    return weekly_averages

def classify_secondary_set_trend(current_week, previous_week):
    if current_week is None or previous_week is None or previous_week <= 0:
        return Insufficient_Data

    percent_change = (current_week - previous_week) / previous_week * 100
    tolerance_percent = Secondary_Tolerance * 100

    if percent_change > tolerance_percent:
        return "Up"
    elif percent_change < -tolerance_percent:
        return "Down"
    else:
        return "Stable"

def detect_fatigue_flags(weekly_secondary_values):
    weeks = sorted(weekly_secondary_values)

    trends = {}
    for position in range(1, len(weeks)):
        previous_trained_week = weeks[position - 1] 
        week =  weeks[position]
        trends[week] = classify_secondary_set_trend(current_week=weekly_secondary_values[week], previous_week=weekly_secondary_values[previous_trained_week])   
    if len(trends) == 0:
        return {"overall": Insufficient_Data, "by_week": {}}


    by_week = {}
    previous_trend = None
    for week in sorted(trends):
        trend = trends[week]
        if trend == "Down": 
            if previous_trend == "Down":
                by_week[week] = Red_Flag
            else: 
                by_week[week] = Early_Watch
        else:
            by_week[week] = No_Flag
        previous_trend = trend

    flags_found = list(by_week.values())

    if Red_Flag in flags_found:
            overall = Red_Flag
    elif Early_Watch in flags_found: 
            overall = Early_Watch
    else: 
            overall = No_Flag         
    return {"overall": overall, "by_week": by_week} 



