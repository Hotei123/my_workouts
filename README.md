# GZCLP

A one-page logger for [GZCLP](https://thefitness.wiki/gzclp/), Cody LeFever’s beginner linear progression. Open `index.html` in a browser. There is no build step and no server. Sessions, weights, and the next workout stay in this browser (`localStorage`, key `gzclp-app-v2`).

## Workouts

Four days, three lifts each. Leave at least one rest day between sessions. On a Monday / Wednesday / Friday week the days rotate, so Monday is not always Day 1.

|        | Day 1         | Day 2           | Day 3         | Day 4           |
|--------|---------------|-----------------|---------------|-----------------|
| Tier 1 | Squat         | Overhead Press  | Bench Press   | Deadlift        |
| Tier 2 | Bench Press   | Deadlift        | Squat         | Overhead Press  |
| Tier 3 | Lat Pulldown  | Dumbbell Row    | Lat Pulldown  | Dumbbell Row    |

|        | Tier 1 | Tier 2 | Tier 3 |
|--------|--------|--------|--------|
| Stage 1 | 5×3+  | 3×10   | 3×15+  |
| Stage 2 | 6×2+  | 3×8    | —      |
| Stage 3 | 10×1+ | 3×6    | —      |
| Rest    | 3–5 min | 2–3 min | 1–1.5 min |

A plus means the last set is as many reps as possible, stopping with 1–2 reps left when the bar slows down.

## What the page does

- **Today.** The next day, with weight, stage, and a row per set. Check a set off, change the reps if you come up short, and start a rest timer. The timer chimes when it ends. Finish the day with the date and body weight.
- **Days.** All four workouts and the weights they currently call for.
- **Log.** Newest session first, in the same shape as `workouts.txt`. **Copy log** puts that text on the clipboard.
- **Progress.** One chart for each day and tier, plus body weight, drawn from dated sessions stored in the browser.
- **Rules.** The progression, and the kilogram jumps the app adds. **Reset to Day 1** clears the browser log and returns to the first session’s weights.

Finishing a day updates the next weights:

- Hit the reps on Tier 1 or 2 and the same stage comes back heavier. Defaults are 2 kg for bench and overhead press, and 4 kg for squat and deadlift.
- Miss and the weight stays, moving to the next stage.
- Miss the last Tier 1 stage and the next session is a 5-rep max. The new cycle starts at 85% of that weight, back on 5×3+.
- Miss the last Tier 2 stage and Stage 1 starts again, at the last Stage 1 weight plus 8 kg.
- Tier 3 adds 1 kg when the last set reaches 25 reps. Until then the weight stays. A short set is repeated.

Change those jumps under **Rules**. The app adds them in kilograms. The original write-up uses pounds (5 lb upper body, 10 lb lower body, about 15–20 lb on a Tier 2 restart).

## workouts.txt

The text log lives beside the page. The app does not read or write this file. Paste a copied log in if you want the record in git. `plot_workouts.py` only reads the part before the first line of asterisks, so the program notes at the top are skipped.

A session looks like this:

```
Day 1

20/09/2025, body weight: 76.7 kg
Squat: 48 kg, 3-3-3-3-9
Bench press: 26 kg, 10-10-10
Lat Pulldown: 4 kg, 15-15-15
```

The first lift is Tier 1, the second Tier 2, the third Tier 3.

```
python plot_workouts.py
```

That writes `workouts_progress.png`: Tier 1, Tier 2, Tier 3, and body weight. It needs Python 3 and matplotlib.

```
python plot_weights.py
```

That writes `weight_progress.png` for body weight only. It also needs pandas.

Older sessions from before the in-browser restart are in `archive/`. The page does not read that folder.
