# AI Gym Trainer — Part 10 release notes

## Delivered
- SQLite migrations 2–4 for user settings, diet logs and app settings.
- Repository CRUD methods for meal logs and application preferences.
- Mifflin–St Jeor calorie estimates and validated meal/macro logging.
- Diet & nutrition screen with daily macro totals and meal history.
- Settings screen with persistent appearance, voice profile, voice rate, rest duration and camera resolution preferences.
- Persisted light/dark appearance and settings navigation.
- Configurable default rest for exercises added during live sessions.
- Optional automatic offline voice listening during rest periods when voice commands are enabled.
- OS voice profile selection in the speech service.
- FormCoach helper with issue-duration and cooldown throttling.
- New service tests and migration compatibility checks.

## Verification
`pytest -q`: 492 passed.

## Known limitations
- Camera resolution preference is persisted but is not yet applied to the active capture pipeline.
- FormCoach is implemented as a reusable throttling service but is not yet connected to live pose-frame feedback.
- Automatic listening and OS voice selection require manual validation with the optional Vosk, sounddevice and pyttsx3 packages on the target Windows machine.
- Headless UI tests do not replace visual testing on Windows.
