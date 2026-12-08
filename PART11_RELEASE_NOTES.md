# AI Gym Trainer — Part 11 Integration Release

## Integrated features

- **Camera resolution:** the saved Settings resolution is passed to the OpenCV capture worker and applied before frames are read. Existing injected one-argument capture factories remain compatible.
- **Live Form Coach:** camera frame updates feed `FormCoach`; persistent non-neutral posture feedback is spoken through the session's configured speaker. Cooldown and repeat throttling prevent cue spam. Form coaching remains general guidance, not medical assessment.
- **Hardware validation:** `scripts/hardware_check.py` reports optional dependencies and provides opt-in webcam, microphone and speaker smoke tests. Nothing is recorded to disk.
- **Custom nutrition targets:** users can save calorie, protein, carbohydrate and fat targets within validation bounds. Custom targets are optional and do not replace the Mifflin–St Jeor estimate automatically.
- **Meal templates:** save a meal as a reusable template and log it again with one click.
- **Offline voice cleanup:** microphone blocks use a small silence gate and high-pass filter; the audio queue is bounded to reduce stale recognition. This is basic preprocessing, not studio-grade noise cancellation.
- **Context-aware assistant:** recent workout history and today's plan adjustment questions are answered locally from the user's SQLite data. The assistant suggests changes but does not silently rewrite the saved plan.
- **Database migration v5:** adds `nutrition_goals` and `meal_templates` without deleting existing data.

## Validation

- Automated tests: **498 passed**.
- Python compile check: run `python -m compileall -q .` from the project folder.
- Hardware checks must be run on the target Windows PC because CI/headless tests cannot validate the actual camera, microphone, speaker, Windows privacy permissions or room acoustics.

## Hardware test commands

```bat
python scripts/hardware_check.py
python scripts/hardware_check.py --camera
python scripts/hardware_check.py --microphone
python scripts/hardware_check.py --speak
```

## Known limitations

- The microphone cleanup is intentionally lightweight. Loud background music, echo, clipping or a distant microphone may still reduce Vosk accuracy.
- Form cues depend on the exercise's existing landmark heuristics and camera angle; they are not a medical or biomechanical assessment.
- Camera resolution is requested through OpenCV; some webcam drivers may negotiate a different actual size. Verify on the target device.
- Custom nutrition targets are user-entered tracking goals, not individualized dietary advice.
