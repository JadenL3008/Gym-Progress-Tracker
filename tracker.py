import json

import os

import sys

from Primary_tracker import describe_change

from report import build_report_data, get_flagged_weeks, get_exercise_week_notes, get_session_notes_by_week

if os.path.exists("gym_data.json"):
     with open("gym_data.json", "r") as file:
          existing_lines = file.readlines()
else:
     existing_lines = []



past_sessions = []
for line in existing_lines:
     session_data = json.loads(line)
     past_sessions.append(session_data)



target_min = 5
target_max = 9

def show_summary(sessions):
     if len(sessions) == 0:
          print("No sessions logged yet.")
          return

     report_data = build_report_data(sessions, target_min, target_max)

     print("\n--- SUMMARY CHECK ---")
     
     session_notes_by_week = get_session_notes_by_week(sessions)
     print("\nSession notes:")
     if len(session_notes_by_week) == 0:
         print("  No session notes.")
     for week in sorted(session_notes_by_week):
         print(f"  Week {week}:")
         for note in session_notes_by_week[week]:
             print(f"    - {note}")
     
     for report_name, data in report_data.items():
         print(f"\n{report_name}")
     
         if len(data["Verdict"]) == 0:
             print("  Not enough data yet (need two different weeks).")
     
         for week, result in sorted(data["Verdict"].items()):
              change_text = describe_change(result["weight_change"], result["rep_change"])
              print(f"  Week {result['vs_week']} -> Week {week}: {result['verdict']} ({change_text})")
     
         print(f"  Advice: {data['Progress advice']}")
     
         for week in sorted(data["Secondary E1rm"]):
             flag = data["Fatigue flags"]["by_week"].get(week, "Starting point")
             print(f"  Week {week} (secondary e1RM {data['Secondary E1rm'][week]:.2f}): {flag}")
         print(f"  Overall fatigue: {data['Fatigue flags']['overall']}")
     
         flagged_weeks = get_flagged_weeks(data)
         if len(flagged_weeks) > 0:
             print("Notes for flagged weeks: ")
             for week in flagged_weeks:
                 print(f" Week {week}: ")
                 notes = get_exercise_week_notes(sessions, report_name, week)
                 if len(notes) == 0:
                     print("No notes")
                 for note in notes:
                     print(f"{note}")



print(f"You have {len(past_sessions)} session(s) already logged. ")

if len(past_sessions) > 0: 
     previous_week = past_sessions[-1]["Week"]
else:
     previous_week = None

current_week = None

while current_week is None:
     print("\n---GYM TRACKER---")
     if previous_week is None:
          print("1. Enter week number (1 - 4) to log a session")
     else:
          print(f"1. Enter week number (1-4) to log a session. (Previous week was {previous_week})")
     print("2. Enter SUM  to view progress report")
     print("3. Enter OVER to exit log")
     choice = input("Your choice?: ").strip().lower()

     if choice == "over":
          print("Session Log Cancelled.")
          input('Press Enter to close...')
          sys.exit()
     elif choice == "sum":
          show_summary(past_sessions)
     elif choice.isdigit() and 1 <= int(choice) <= 4:
          answer = input(f"You have entered week {choice}. Confirm? (yes/no): ")
          if answer.strip().lower() == "yes":
               current_week = int(choice)
     else:
          print("INPUT ONLY WEEK NUMBER (1-4), SUM, OR OVER")
               
     

new_block = False
if previous_week is not None and current_week < previous_week:
    answer = input(f"Week {current_week} is lower than the previous week ({previous_week}). Start a new block? This DELETES your {len(past_sessions)} saved session(s). (yes/no): ")
    if answer.strip().lower() == "yes":
        new_block = True
        print("Old data will be deleted when this session is saved.")
    else:
        print("Keeping old data.")



all_exercises = {}
session_over = False

while True:
     exercise_name = input("Enter exercise name or 'Over': ")
     exercise_name = exercise_name.lower().strip().replace(" ", "")
     if exercise_name.lower() == "over":
          break

     while True:
          num_set_text = input("Enter number of sets: ")
          num_sets = int(num_set_text)

          top_reps_text = input("Primary set reps: ")
          top_reps = int(top_reps_text)
          top_weight_text = input("Primary set weight: ")
          top_weight = float(top_weight_text) 

          remaining_sets = []
          num_remaining_sets = num_sets - 1

          for i in range(num_remaining_sets):
               set_number = i + 2
               remaining_reps_text = input(f" Set {set_number} reps: ")
               remaining_reps = int (remaining_reps_text)
               remaining_weight_text = input(f" Set {set_number} weight: ")
               remaining_weight = float(remaining_weight_text)
               remaining_sets.append({"reps": remaining_reps, "weight": remaining_weight})
            
          exercise_entry = {"Primary_set": {"reps": top_reps, "weight": top_weight}, "remaining_sets": remaining_sets}

          print(f"Logged {exercise_name}: Primary_set = {top_reps} reps @ {top_weight}kg")
          for s in remaining_sets:
               print(f" Remaining set: {s['reps']} reps @ {s['weight']}kg")
    
          Confirm = input("Confirmed? (yes/no): ")
          if Confirm.lower() == "yes":
               break
          else:
               print("Last exercise log restarted.")
               exercise_name = input("Enter exercise name or 'Over': ")
               exercise_name = exercise_name.lower().strip().replace(" ", "")
               if exercise_name.lower() == "over":
                  session_over = True
                  break

     if session_over:
           break

     exercise_note = input("Enter exercise note or press enter to skip: ")
     exercise_entry["note"] = exercise_note.strip()

     all_exercises[exercise_name] = exercise_entry



while True: 
    session_note_text = input("Any notes for this session? ")
    Confirm = input("Session notes confirmed? (yes/no): ")
    session_note = (session_note_text)
    if Confirm.lower() == "yes":
        break 
    else:
        print("Session note wiped.")
        


session_entry = {"Week":current_week,
                      "Note": session_note,
                      "exercises": all_exercises}
     
print("\nSession complete. Here's your log :): ")
print(f"Week: {session_entry['Week']} ")
print(f"Session Note: {session_entry['Note']}")
for name, entry in session_entry['exercises'].items():
     print(f"\n{name} ")
     print(f" Primary_set: {entry['Primary_set']['reps']} reps @ {entry['Primary_set']['weight']}kg")
     for s in entry ['remaining_sets']: 
          print(f" Remaining set: {s['reps']} reps @ {s['weight']}kg")
     print(f" Note: {entry['note']}")



if new_block:
     os.remove("gym_data.json")
     past_sessions = []
     print ("Old data deleted. Starting new block.")

with open("gym_data.json", "a") as file:
     json.dump(session_entry, file)
     file.write("\n")
     


all_sessions = past_sessions + [session_entry]
show_summary(all_sessions)

input('Press Enter to close...')