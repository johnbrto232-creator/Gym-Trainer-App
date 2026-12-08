# AI GYM TRAINER — Part 12 release notes

## Overview

Part 12 delivers dashboard glimpses, structured local data, archetype-based training profiles, a larger
exercise catalog, and a thread-safe camera feedback bridge. The Part 12.1 polish pass improves navigation,
progress visualizations, cross-screen integration, responsive layouts, and interaction/performance. The
application remains a local-first Python desktop application using CustomTkinter and SQLite.

## Dashboard glimpse

- Adds a 28-day activity matrix with semantic `HEAT_0` through `HEAT_4` intensity levels.
- Adds daily calorie, protein, carbohydrate and fat totals with progress bars clamped to `[0.0, 1.0]`.
- Shows an unfinished workout card with a Resume action.

## Profile and settings

- Groups Settings and Profile near the bottom of the icon-led sidebar, with Profile as the final navigation item.
- Keeps app-wide appearance, voice and device preferences in Settings.
- Moves Beginner, Hypertrophy and Powerlifter settings into an expandable section at the bottom of Profile.
- Beginner stores simple spoken-cue, automatic-rest and safety-reminder preferences.
- Hypertrophy stores target RPE, RIR and camera-confidence thresholds.
- Powerlifter stores reference bar weight and rest-period override.
- Saved settings are per-user and validated before storage/use.

## Exercise library

- Seeds 60 exercises: Push 15, Pull 15, Legs 20 and Core 10.
- Stores equipment type, movement pattern and camera angle rules as structured metadata.
- Supports search/filtering by muscle group, equipment type, movement pattern and difficulty.
- Links exercise details to the workout planner and diet/nutrition screen.
- Existing exercise names are inserted with `INSERT OR IGNORE`; existing user/custom exercise rows are not deleted.

## Database migration v6

Migration 6 uses `PRAGMA table_info(exercises)` before adding `equipment_type`, `movement_pattern`
and `angle_rules_json`. It also creates `user_training_profiles` and its archetype index. Existing
exercise rows are backfilled conservatively; workout sessions and set history are not rebuilt or
rewritten. The migration is idempotent under the migration runner and legacy rows are preserved.

## Camera feedback bridge

Pose inference and OpenCV processing remain on the camera worker. Each update is published to a bounded
thread-safe feedback queue. The CameraWindow drains that queue from its Tkinter `.after()` poll loop;
status/angle/count labels and spoken Form Coach cues are therefore handled on the UI thread rather than
being called directly from the camera worker. Low-confidence tracking suppresses unreliable angle/form
feedback.

## Part 12.1 UI and performance polish

- Adds explicit Yes / No confirmation popups for destructive delete/discard actions; no action requires a
  first click to arm and a second click to execute.
- Expands Matplotlib progress visualizations with a rolling-average overlay, body-weight trend styling,
  most-trained exercise bars and a 12-week activity heatmap. Charts are theme-aware, signature-cached,
  selectively redrawn and disposed when replaced.
- Connects the diet log, today's planned workout, workout planner and exercise library with direct navigation
  actions and shared daily summary context.
- Adds responsive layout changes for narrow and wide windows across dashboard, planner, library and progress.
- Debounces library search and avoids rebuilding unaffected progress charts.
- Uses bounded SQLite cache settings, a busy timeout, WAL for file-backed databases and `PRAGMA optimize`.
- Safety copy states plainly: **this app is not medical advice**.

## Offline-only assistant

The previous hybrid online-AI integration and API-key handling have been removed. The Assistant now uses
only the built-in local coaching guide and local SQLite workout data; no external AI service, API key, or
network request is used by that screen.

## Verification

- `python -m compileall -q .` — passed.
- `python -m pytest -q` — **477 passed**.

Automated UI tests use a strict fake CustomTkinter layer and synthetic camera frames. Actual Windows
layout, physical webcam operation, camera permissions, microphone and speaker hardware still require
manual verification on the target PC.


## Part 12.2 stability and responsiveness pass

- Defers screen imports until first navigation; Matplotlib is not imported at application startup.
- Moves file-backed Dashboard and Progress database reads to a bounded two-worker executor, each with its own
  read-only SQLite connection. In-memory test databases retain their inline path.
- Builds Matplotlib figures off the Tk event loop and disposes unclaimed figures/canvases when Progress is hidden.
- Replaces UI-thread camera joins with nonblocking stop requests; limits real webcam pose inference to 15 FPS
  and reduces the preview poll/bitmap size.
- Stops the Live Session UI timer and closes camera/voice activity when the user navigates away.
- Paginates Exercise Library cards (12 visible at a time) and caps retained Assistant chat history at 30 turns.
- Adds slow-navigation and event-loop-stall diagnostics to `logs/app.log`.
- Adds regression tests for worker-thread database reads, read-only worker connections, bounded task execution,
  and cleanup/cancellation of chart futures.

Verification: `python -m compileall -q .` passed; `python -m pytest -q` — **477 passed**. Actual Windows
rendering, long-duration camera use and device-specific performance still require testing on the target PC.


## Part 12.3 exercise-library memory and responsiveness hotfix

- Replaces destroy-and-recreate card rendering with a fixed pool of 12 reusable exercise cards. Repeated
  searches, filter changes and page turns update existing labels/buttons in place; they do not accumulate new
  widget trees. The exercise detail panel is persistent too, so opening different exercises does not rebuild it.
- Replaces loading/filtering the full catalogue in the screen with SQL-side filtering, `COUNT(*)`, and bounded
  `LIMIT/OFFSET` pages. The UI retains only the current page (up to 12 SQLite rows), rather than all exercise rows.
- Runs file-backed search queries through a read-only worker connection and polls results on Tkinter's event
  loop. Search debounce is 220 ms; stale in-flight results are cancelled/ignored when the user types again or
  leaves the screen. In-memory databases keep the synchronous path for tests.
- Caps query text to 120 characters/eight terms, escapes SQL `LIKE` wildcards, and adds an idempotent Migration 7
  index for the structured filter columns. No exercise records or workout history are rewritten by this index.
- Adds regression coverage for 100 repeated search/filter cycles, stable widget counts, persistent detail widgets,
  SQL paging, literal wildcard searches, worker-thread reads, and Migration 7.

Verification: `python -m compileall -q .` passed; `python -m pytest -q` — **477 passed**. The widget-pool
regression test confirms the library's widget tree remains the same size through repeated updates under the
headless UI test double. This is not a measurement of Windows process RSS or a substitute for a long-duration
real-desktop test; check Task Manager after using the updated build and share `logs/app.log` if growth continues.

## Part 12.4 profile and sidebar cleanup

- Moves the signed-in account label and **Switch user** action from the sidebar footer into an Account card on
  the Profile screen. The account name updates immediately after a profile-name change.
- Replaces the text-heavy theme action in the sidebar with a compact icon-only control: a sun switches Dark to
  Light, and a moon switches Light to Dark. Theme changes continue to persist locally and redraw the active screen.
- Removes the redundant/dummy Training profile information card from Settings. Settings now contains only
  app-wide appearance, voice and device preferences. The real Beginner, Hypertrophy and Powerlifter controls
  remain in the expandable section at the bottom of Profile.
- Adds UI regression coverage for account-control placement, the sun/moon action icons, account-name updates,
  and the absence of training-profile placeholders/options in Settings.

Verification: `python -m compileall -q .` passed; `python -m pytest -q` — **478 passed**. Automated UI tests
use a strict CustomTkinter test double; actual Windows appearance and icon-font rendering still need a quick
visual check on the target PC.
