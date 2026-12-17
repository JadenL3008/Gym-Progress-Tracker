## Download and run (Windows)

1. Go to the **Releases** page of this repository and download `tracker.exe`.
2. Put it in a folder of its own (for example, on your Desktop).
3. Double-click it.
4. Windows may show a blue "Windows protected your PC" box because the program is not signed. Click **More info**, then **Run anyway**.

No Python or other software is needed.

## How to use it

- Type a week number (1 to 4) to log a session, then enter each exercise: number of sets, reps and weight (in kg) for each set, and an optional note.
- Type `sum` to see your progress report.
- Type `over` to exit.

## Report Contents

- Whether the primary set of each exercise Progressed, Stagnated, Regressed or Overreached compared with the previous week
- Gives advice such as "Ready to increase weight" or "Keep building reps"
- A fatigue signal from your first secondary set: "No Flag", "Early Watch" (an indicator for possible incoming regression) or "Red flag" (regression in secondary sets)
- Your exercise notes for any week that was Regressed, Overreached or fatigue-flagged

## Example output

```
--- SUMMARY CHECK ---

Session notes:
  Week 1:
    - Slept poorly the night before
  Week 2:
    - Felt more energetic
    - Had more to eat for breakfast
  Week 4:
    - Slept 8 hours the night before

chestpress
  Week 1 -> Week 2: Progressed (+1 rep)
  Week 2 -> Week 3: Overreached (+2.5 kg, -3 reps)
  Week 3 -> Week 4: Progressed (+1 rep)
  Advice: Keep building reps
  Week 1 (secondary e1RM 64.17): Starting point
  Week 2 (secondary e1RM 67.83): No flag
  Week 3 (secondary e1RM 64.21): Early watch
  Week 4 (secondary e1RM 65.17): No flag
  Overall fatigue: Early watch
Notes for flagged weeks: 
 Week 3: 
Decided to just go for the weight increase
felt strain in shoulder

latpulldown
  Week 1 -> Week 2: Stagnant (no change)
  Advice: Keep building reps
  Week 1 (secondary e1RM 35.00): Starting point
  Week 2 (secondary e1RM 35.00): No flag
  Overall fatigue: No flag

tbarrow
  Week 1 -> Week 2: Progressed (+1 rep)
  Week 2 -> Week 3: Progressed (+5.0 kg, -3 reps)
  Week 3 -> Week 4: Stagnant (no change)
  Advice: Keep building reps
  Week 1 (secondary e1RM 31.67): Starting point
  Week 2 (secondary e1RM 32.08): No flag
  Week 3 (secondary e1RM 36.00): No flag
```

## Your data

Your sessions are saved in a file called `gym_data.json`, which the program creates next to itself the first time you save a session. Keep the program and that file in the same folder. Delete the file to start fresh.

## Known limitations

- Typing anything but a number (e.g. letters or the enter key) at the sets, reps or weight prompts, crashes the program and that session is lost.
- Logging a week number lower than your previous one start a new training block, after confirmation of this action, it deletes previous saved sessions.
- Built for Windows only.

## Demo Video

https://github.com/user-attachments/assets/9c1eec7c-b94e-49f4-b755-c64aeb1273b1




