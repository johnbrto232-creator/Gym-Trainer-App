"""Project-wide settings. Paths are resolved relative to this file."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "gym_trainer.db"

# ---- logging ----
LOGS_DIR = BASE_DIR / "logs"
LOG_PATH = LOGS_DIR / "app.log"

# ---- input limits (used by core/validators.py) ----
# Must match the CHECK (age BETWEEN 10 AND 100) in core/schema.sql, otherwise a value that passes
# validation could still be rejected by the database on save.
MIN_AGE, MAX_AGE = 10, 100
NAME_MAX_LEN = 40
GOAL_MAX_LEN = 60
PLAN_NAME_MAX_LEN = 40
MIN_HEIGHT_CM, MAX_HEIGHT_CM = 100.0, 250.0           # optional profile field
MIN_BODY_WEIGHT_KG, MAX_BODY_WEIGHT_KG = 25.0, 300.0  # optional profile field and progress log
MAX_REPS_PER_SET = 300
MAX_WEIGHT_KG = 500.0

# ---- camera tracking (Part 7) ----
CAMERA_INDEX = 0                                    # 0 = the PC's default webcam
MODELS_DIR = BASE_DIR / "models"
POSE_MODEL_PATH = MODELS_DIR / "pose_landmarker_lite.task"
# Standard download location for MediaPipe's pose model. Used only by scripts/download_model.py,
# and only when you run that script yourself. The app itself never goes online.
POSE_MODEL_URL = ("https://storage.googleapis.com/mediapipe-models/pose_landmarker/"
                  "pose_landmarker_lite/float16/latest/pose_landmarker_lite.task")

# ---- voice cues and commands (Part 8) ----
# Spoken cues use the PC's own text-to-speech (pyttsx3). Voice commands use Vosk, an offline recogniser, with a
# small English model downloaded once by scripts/setup_voice.py. The microphone is opened only while you press
# Listen, and no audio is ever stored or sent anywhere.
VOSK_MODEL_NAME = "vosk-model-small-en-us-0.15"
VOSK_MODEL_DIR = MODELS_DIR / VOSK_MODEL_NAME
VOSK_MODEL_URL = f"https://alphacephei.com/vosk/models/{VOSK_MODEL_NAME}.zip"   # used only by scripts/download_voice_model.py
VOICE_SAMPLE_RATE = 16000            # Hz; what the Vosk small model expects
VOICE_DEFAULT_RATE_WPM = 170         # spoken-cue speed
MIN_VOICE_RATE_WPM, MAX_VOICE_RATE_WPM = 100, 250
VOICE_LISTEN_TIMEOUT_S = 5           # how long Listen waits for you to start speaking
VOICE_PHRASE_LIMIT_S = 6             # longest single command
VOICE_CONFIRM_WINDOW_S = 15          # how long "finish workout" waits for you to say "confirm"

# ---- Part 10: diet, preferences and coaching ----
MAX_MEAL_NAME_LEN = 60
MAX_MEAL_CALORIES = 5000
MAX_MEAL_MACRO_G = 500
MIN_TARGET_CALORIES, MAX_TARGET_CALORIES = 1000, 6000
AUTO_TARGET_FLOOR_KCAL = 1200
ADULT_AGE = 18
DEFAULT_REST_SECONDS = 60
MIN_DEFAULT_REST_S, MAX_DEFAULT_REST_S = 10, 300
CAMERA_RESOLUTIONS = {"640 x 480 (fast)": (640, 480), "1280 x 720 (HD)": (1280, 720),
                      "1920 x 1080 (Full HD)": (1920, 1080)}
DEFAULT_CAMERA_RESOLUTION = "640 x 480 (fast)"
AUTO_LISTEN_START_DELAY_S = 2.5
AUTO_LISTEN_GAP_S = 0.4
AUTO_LISTEN_USER_PAUSE_S = 6.0
FORM_COACH_MIN_ISSUE_S = 0.8
FORM_COACH_COOLDOWN_S = 8.0
FORM_COACH_REPEAT_S = 25.0
FORM_COACH_SCORE_FLOOR = 70.0
FORM_COACH_MIN_REPS = 3
