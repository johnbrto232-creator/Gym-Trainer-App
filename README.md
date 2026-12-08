# AI GYM TRAINER

Local Windows fitness assistant (Python, SQLite, OpenCV, MediaPipe).
Status: local-first desktop app with SQLite tracking, a 28-day dashboard glimpse, archetype settings, a structured 60-exercise library, planner and resumable sessions, camera rep counting, progress charts, voice cues and commands, and a local-only coaching guide.

## Try the database layer
    pip install -r requirements.txt
    python -m pytest

## Quick start in Python
    from core.database import get_connection, init_db
    from core.repository import Repository
    conn = get_connection(); init_db(conn)
    repo = Repository(conn); repo.seed_exercises()
    print([e["name"] for e in repo.list_exercises()])

The database file is created at data/gym_trainer.db on first use.

## Run the app (Windows)
One-time setup, then run:

    setup.bat          (creates the single venv and installs requirements.txt)
    run.bat            (starts the app)

Or by hand:

    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python main.py

First launch asks for your name, then a short profile, then opens the dashboard.

## What's in the app
- **Dashboard**: streak, weekly count, today's plan, recent workouts, resumable workout card, 28-day activity heatmap and daily macro progress.
- **Profile**: name, age (10 to 100), optional height and weight, goal, experience, equipment, safety notice.
- **Exercise library**: 60 structured Push / Pull / Legs / Core exercises with search and filters for muscle group, equipment and movement pattern; "Add to my plan" opens the planner with that exercise selected.
- **Workout planner**: create, rename, activate and delete plans; add, **edit** and remove exercises. The
  add/edit form keeps what you typed when you switch screens, and status messages clear themselves.
- **Live session**: log sets, rest timer, hold stopwatch, optional camera counting. **Suspend** leaves a workout
  without ending it; resume it from this screen later, even after restarting the app.
- **Voice** (card on the Live session screen): spoken cues and push-to-talk voice commands, both optional
  (see Part 8 below).
- **Progress**: Matplotlib weekly workout / reps / volume charts with rolling averages, a body-weight trend,
  most-trained exercises, a 12-week training-consistency heatmap and clickable workout history.
- **Settings** and **Profile** are grouped at the bottom of the icon-led sidebar, with Profile last.
  Training style preferences expand at the bottom of Profile; Settings holds app-wide preferences.
- A compact **sun / moon icon** at the bottom of the sidebar toggles Light / Dark mode.
- Account identity and **Switch user** are on the Profile screen. Switching user while a workout is running
  asks before suspending it (nothing is lost).
- **Assistant**: fitness Q&A from a built-in local coaching guide and your saved workout data. No API key or online AI dependency. See Part 9 below.
- **Settings**: Appearance, voice and device preferences only. Beginner, Hypertrophy and Powerlifter options
  live in the expandable Training profile section at the bottom of Profile; no training-profile placeholder is shown in Settings.

## Rules the app enforces (one source of truth)
Limits live in `config.py` and are applied only through `core/validators.py`. Age is 10 to 100 everywhere,
matching the database `CHECK` constraint, so a value that passes validation can always be saved.

## Tests
    python -m pytest

Includes a scan that fails if any file in `ui/` contains a raw hex colour or a native message box, and
smoke tests (`tests/test_ui_smoke.py`) that build every screen against a strict fake of CustomTkinter and click
through the main flows. These do not check how the app looks; run it once on Windows for that.

## Camera rep counting (Part 7, optional)
The app works fully without the camera. To add it:

    setup_camera.bat        (installs requirements-camera.txt and downloads the model, needs internet)
    (or: venv\\Scripts\\python scripts\\setup_camera.py)

This also downloads MediaPipe's pose model (about 6 MB) into the `models` folder. It is the only
step that goes online, and only when you run it. If it fails, download `pose_landmarker_lite.task` from
the Models section of the MediaPipe Pose Landmarker page and save it in `models`.

Then, in a live session, select Bodyweight Squat, Push-up, Bicep Curl or Plank and press **Use camera**.
Press **Start camera** in the window that opens, get in position, and press **Log this set** when done.

Setup tips
- Film from the side for squat, push-up and plank (front or side for curls), about 2 metres away, with your
  whole body in the frame and good light. Plain clothing and a plain background help.
- Only one person should be in view.
- The window shows a live angle readout. If reps are missed or counted early, tune the threshold constants
  at the top of the matching file in `vision/exercises/`.

Privacy
- The camera is on only between Start and Stop. Video is shown live and is never recorded or saved.
- All pose detection runs on this PC. MediaPipe Tasks does send anonymous performance metrics (not images)
  to Google, per its privacy notice. If that matters for your report, say so there.

Limits
- Camera feedback is not medical advice and it can be wrong.
- Counting accuracy depends on camera angle, lighting and clothing. Always check the count before logging.

## Voice cues and commands (Part 8, optional)
The app works fully without voice. To add it:

    setup_voice.bat        (installs requirements-voice.txt and downloads the speech model, needs internet)
    (or: venv\\Scripts\\python scripts\\setup_voice.py)

This installs `pyttsx3` (spoken cues, uses your PC's own voices), `vosk` and `sounddevice` (offline voice
commands) and downloads the small English Vosk model (about 40 MB) into `models`. It is the only step that goes
online, and only when you run it. If the download fails, get `vosk-model-small-en-us-0.15.zip` from the Vosk
models page, unzip it, and put the folder in `models`.

Then, in a live session, use the **Voice** card:
- **Speak cues** (on by default): the app says the set you just logged and the rest time, "rest over" with
  what is next, and a wrap-up when you finish. **Test voice** plays a sample; the Speed menu sets
  Slow (140), Normal (170) or Fast (200) words per minute.
- **Voice commands** (off by default; ticking it is your permission to use the microphone): press **Listen**,
  say one command, and listening stops. Press **Stop listening** to cancel early.

Commands: `log set` (also "next set", "done"), `skip rest`, `add 15 seconds` (also "add a minute", "more rest"),
`pause`, `resume`, `next exercise`, `previous exercise`, `start hold`, `stop hold`, `what's next`,
`time left`, `undo`, and `finish workout`.

Safety design
- The whole phrase must be a command, so a command word inside a longer sentence does nothing.
- `finish workout` only asks; say `confirm` within 15 seconds to finish, or `cancel`. Any other command
  withdraws the request.
- There is no voice command to discard a workout or delete history. `undo` removes only the last set.
- Each user's voice settings are saved with their account (table `user_settings`, added by migration 2;
  older databases are backed up and upgraded automatically on start).

Privacy
- The microphone is open only while Listen is active (at most about 5 seconds waiting plus 6 seconds of
  speech), and it closes when you leave the screen or end the workout. Audio is processed on this PC by Vosk,
  and is never saved or sent anywhere.

Limits
- Recognition is tuned to the command words only and can still mishear, especially with background noise,
  gym music or a distant microphone. The commands that change data can be undone; check the screen.
- Part 8 was tested here with fake speech and microphone engines. Run the app once on your PC with a real
  microphone and speakers to confirm they work on your hardware.

## Assistant (Part 9) — local-only coach

The Assistant provides fitness Q&A for exercise technique, sets and repetitions, rest, warm-ups,
recovery, today's plan and saved progress. It uses a built-in coaching guide and local SQLite
data only. **There is no online AI integration, API key, or network request.**

- Messages about urgent symptoms, self-harm or dangerous dieting receive fixed local safety guidance.
- Questions about your plan and progress are answered from your saved workout data on this PC.
- The built-in knowledge covers common training topics and the exercise catalog; it is not a general-purpose AI.
- Conversations remain in memory only. **Clear chat** or switching user empties the conversation.
- This app is not medical advice. Stop exercising if you feel pain or unwell.

## Troubleshooting
- Voice card says setup is needed: run `setup_voice.bat` once (see above).
- "The microphone could not be opened": in Windows Settings > Privacy & security > Microphone, allow desktop
  apps to access the microphone, and check the right input device is the Windows default.
- No spoken cues: use **Test voice**; check the PC's volume and that a Windows text-to-speech voice is installed.
- "Camera setup needed" banner in the camera window: run `setup_camera.bat` once (see above).
- "Could not open the camera": close other apps using the webcam, and in Windows Settings > Privacy &
  security > Camera, allow desktop apps to access the camera. Change `CAMERA_INDEX` in `config.py` if you
  have several cameras.
- Reps are not counted: check the camera angle, add light, and watch the angle readout against the thresholds.
- Charts show "unavailable": run `setup.bat` again so matplotlib is installed in the venv.
- Age rejected: ages must be 10 to 100.


## Part 10 — Diet, preferences and hands-free rest listening

This update adds schema migrations through version 4. Existing databases are upgraded at startup and
backed up by the migration runner before schema changes.

### Diet & nutrition
Open **Diet & nutrition** to log meals and view daily calories, protein, carbohydrates and fat.
The nutrition service includes a Mifflin–St Jeor estimate with conservative bounds. Estimates are
general information, not medical or dietetic advice; users under 18 receive maintenance estimates only.

### Settings
Open **Settings** to persist the app appearance, voice profile, speech speed, default rest duration and
camera resolution preference. The selected default rest is used for exercises added to a live workout.
The selected camera resolution is passed to the OpenCV capture worker when the camera window starts (subject to webcam driver support).

### Offline voice
When voice commands are enabled in the Live session screen, the app can automatically listen for short
offline commands during rest periods. The microphone is opened only when the user has enabled voice
commands and a rest interval is active. Pressing Stop listening pauses automatic listening briefly.
Vosk and sounddevice must be installed and the offline model downloaded using `setup_voice.bat`.
Voice profiles select a matching installed operating-system voice when available; the default profile
uses the system default voice.

### Database
- Version 2: per-user voice settings (`user_settings`).
- Version 3: meal and macro history (`diet_logs`).
- Version 4: app-wide preferences (`app_settings`).

### Verification
The current full automated test suite passes: **472 tests**. The UI is covered by headless CustomTkinter
test doubles; camera, microphone and actual Windows speech voices still require manual testing on
the target PC. Part 11 connected FormCoach to live pose feedback; Part 12 moves those feedback updates
through a bounded queue so Tkinter labels and speech are handled on the UI thread.

## Part 11 integration additions

Part 11 applies the saved camera resolution to the live OpenCV capture, connects rate-limited spoken Form Coach feedback, adds custom daily macro targets and reusable meal templates, improves offline microphone preprocessing, and lets the local assistant summarize recent workouts and suggest conservative changes to today's plan. Database migration v5 adds the nutrition-goal and meal-template tables.

For real-device checks on Windows, run `python scripts/hardware_check.py` for the checklist, or add `--camera`, `--microphone`, and `--speak` to run the corresponding opt-in tests. Microphone testing records a short in-memory sample only; it is not saved.


## Part 12 — dashboard, training profiles and structured exercise library

Part 12 adds a 28-day activity heatmap, daily macro progress glimpses, and one-tap resumption of
open workout sessions. Macro progress is clamped to the 0–100% range for display. Profile now
contains an expandable Beginner, Hypertrophy and Powerlifter training-profile section with saved local
preferences; Settings contains app-wide preferences only. The exercise library is seeded with 60 structured entries (15 Push, 15 Pull, 20 Legs and 10 Core) and
can be filtered by muscle group, equipment and movement pattern.

Database migration v6 safely adds `equipment_type`, `movement_pattern` and `angle_rules_json` to
existing exercise tables and creates `user_training_profiles`. It uses `PRAGMA table_info` to
avoid duplicate columns and does not rebuild workout history or custom exercise rows. Camera pose
feedback now crosses from the worker to the Tkinter UI through a bounded, thread-safe queue polled
with `.after()`, keeping UI and speech updates on the main thread.



## Part 12.1 — UI polish and performance

- The sidebar uses icon-led navigation, with Settings and Profile grouped at the bottom and Profile last.
- Training archetypes are selected from an expandable section at the bottom of Profile; Settings is reserved
  for app-wide appearance, voice and device options.
- Progress uses Matplotlib for weekly metric bars with a rolling-average overlay, a smoothed-style weight
  trend presentation, a top-exercises chart and a 12-week activity heatmap. Theme-aware redraws are cached
  and old figures are disposed when replaced.
- Delete actions use an explicit Yes / No confirmation dialog on the first click instead of a two-click
  arming interaction.
- Diet, planner and library screens link to one another and surface today's nutrition and planned workout.
- Dashboard, planner, library and progress layouts adapt to narrower window widths.
- SQLite connections use bounded cache settings, a busy timeout, WAL for file-backed databases and
  `PRAGMA optimize` to reduce avoidable database work. Search filtering is debounced and chart redraws are
  limited to the widgets affected by a change.

The safety copy now states plainly that the app is **not medical advice**.


## Part 12.2 — stability and responsiveness

- Matplotlib is no longer loaded during application startup; it is imported only when Progress is opened.
- Dashboard and Progress file-database reads use a bounded worker pool and separate read-only SQLite connections,
  keeping long queries off Tkinter's event loop.
- Progress chart construction runs away from the UI thread. When Progress is hidden, pending chart work is
  cancelled where possible, unclaimed figures are released, and embedded chart canvases are disposed.
- Camera shutdown is signalled without joining the capture thread from a Tk callback. Real webcam inference is
  capped at 15 processed frames per second, and the preview is refreshed at a lower resolution/rate.
- The live-session display timer is paused while its screen is hidden; leaving Live Session closes the camera
  window and stops voice playback without waiting on the UI thread.
- Exercise Library queries SQLite with server-side filters and pagination, then updates a fixed pool of 12 reusable
  cards (including a persistent detail view). Search reads run on a read-only worker connection for file databases;
  only the current page is held in the UI. The Assistant retains at most 30 visible question/answer turns.
- The app records slow screen navigation, slow exercise-library queries and Tk event-loop stalls in `logs/app.log`.
  If memory still increases steadily, share that log along with the screen you were using and whether the camera
  was active. The library's headless widget-pool test checks bounded widget growth, but real Windows process-memory
  behaviour must still be checked on the target PC.
