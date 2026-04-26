# Hand Gesture Recognition — 1 Week MVP Workflow

## Goal
Real-time webcam app that displays the recognized hand gesture (FIST, OPEN_HAND, POINT, PEACE, OK, etc.) with a confidence indicator and FPS counter. Optional: text-to-speech announces the gesture when it changes.

Painting features are **not** in scope for Week 1 — they come in Week 2+.

---

## Team
4 people, parallel work where possible, integration days built in.

---

## Parallelism Summary (at a glance)

| Day | Parallel? | Notes |
|---|---|---|
| Day 1 | ✅ Fully parallel | Setup on each laptop, then group decision meeting |
| Day 2–3 | ✅ Fully parallel (4 files) | `capture.py`, `hand_detector.py`, `features.py`, `visualizer.py` — only requires 30-min contract kickoff on Day 2 morning |
| Day 4 | ❌ Sequential — everyone together | Integration day — by design |
| Day 5 | ⚠️ Mostly parallel, one chain | P2 fully independent. Chain: features → classifier → smoothing → confidence. Use stubs to unblock |
| Day 6 | ✅ Fully parallel | Each person picks a polish task |
| Day 7 | ❌ Sequential — group testing | Bug bash + demo recording |

---

## 7-Day Schedule

### Day 1 — Setup + Track Decision (Everyone, half day)
- Clone repo, install OpenCV + NumPy + MediaPipe + pyttsx3 (for optional TTS)
- Test webcam access on every laptop
- **Critical decision meeting (1 hour)** — pick one of two tracks:
  - **Track A (Classic CV):** HSV skin segmentation + contours + convex hull. Educational but fragile.
  - **Track B (MediaPipe):** Google's hand-landmark model, classify gestures from landmark geometry. Fast, robust, less "from scratch."
- **Recommendation for a 1-week deadline: Track B**, with Track A kept as a fallback module. Working demo by Day 3 instead of Day 6.
- Create skeleton: `main.py`, `config.py`, `requirements.txt`, folder structure.

---

### Days 2–3 — Parallel Core Build

**✅ All 4 files below can be built fully in parallel** — no one waits on anyone else, as long as the data contracts (function signatures + return shapes) are agreed on Day 2 morning in a 30-minute kickoff. After that, each person can mock the others' outputs and work in isolation.

| Person | Task | Deliverable | Parallel? |
|---|---|---|---|
| **P1 — Capture & Pipeline** | Webcam loop, frame resize, mirror flip, FPS counter, ROI box overlay | `capture.py` + `main.py` skeleton showing webcam feed | ✅ Independent |
| **P2 — Hand Detection** | Run MediaPipe Hands per frame, extract 21 landmarks, draw skeleton overlay. (Track A fallback: HSV mask + largest contour.) | `hand_detector.py` returning normalized landmarks or `None` | ✅ Independent (uses fake frame for testing) |
| **P3 — Feature Extraction** | From landmarks compute: finger up/down per finger (compare tip vs PIP joint y-coords), thumb angle, palm orientation, hand bounding box | `features.py` returning a small dict | ✅ Independent (uses fake landmarks for testing) |
| **P4 — Visualization & Config** | `visualizer.py`: draw landmarks, gesture label, confidence bar, FPS, ROI box. `config.py`: thresholds and constants in one place | Functions like `draw_overlay(frame, gesture, conf, fps)` | ✅ Independent (uses fake gesture string for testing) |

**Data contracts to lock on Day 2 morning** (put them in `config.py` or a shared doc):

```python
# capture.py
get_frame() -> np.ndarray              # BGR image, 640x480

# hand_detector.py
detect(frame) -> list[Landmark] | None # 21 landmarks or None

# features.py
extract(landmarks) -> dict
# Example: {"fingers_up": [0,1,1,0,0], "thumb_angle": 45.0, "ok_distance": 0.03}

# visualizer.py
draw_overlay(frame, gesture, confidence, fps) -> np.ndarray
```

**End of Day 3:** Demo shows webcam feed + hand landmarks + finger states printed in console.

---

### Day 4 — Integration Day (do not skip)
- Wire all 4 modules together in `main.py`
- Fix the inevitable interface mismatches (this is why you need a buffer day)
- Everyone tests on their own laptop / lighting
- Decide final gesture vocabulary as a team. Suggested starter set:
  - `FIST` — 0 fingers up
  - `POINT` — index only
  - `PEACE` — index + middle
  - `THREE` — index + middle + ring
  - `OPEN_HAND` — 5 fingers
  - `THUMBS_UP` — thumb only, hand sideways
  - `OK` — thumb + index tips close together

---

### Day 5 — Classification (Mostly Parallel, with one chain)

| Person | Task | Parallel? |
|---|---|---|
| **P1** | Rule-based classifier: map finger-state pattern → gesture name. Start simple: `if pattern == [0,1,1,0,0]: return "PEACE"` | ⚠️ Needs P3's `features.py` shape locked first |
| **P2** | Geometric edge cases: distinguish OK (distance check) and THUMBS_UP (palm orientation) | ✅ Independent — works on landmark math |
| **P3** | Temporal smoothing: majority vote over last 5 frames so labels don't flicker | ⚠️ Wraps P1's classifier output — start after P1 has a stub returning a string |
| **P4** | Confidence score: % of last N frames that agreed with current label; drives the on-screen confidence bar | ⚠️ Reads from P3's smoothing buffer — start after P3 has a stub |

**Dependency chain on Day 5:** `P3 features (from Day 3) → P1 classifier → P3 smoothing → P4 confidence`

**Mitigation:** P1 ships a stub classifier returning `"UNKNOWN"` by lunchtime so P3 and P4 can start their parts. Real logic gets filled in afterwards.

**End of Day 5:** All 7 gestures work, label is stable, no flickering.

---

### Day 6 — Polish + Stretch Goals
- Optional text-to-speech: announce gesture only when it changes (use `pyttsx3`, runs offline)
- Handle "no hand detected" cleanly
- Add a small instructions panel showing the gesture vocabulary
- Multi-hand support (MediaPipe gives this for free — left vs right)
- Test under bad lighting, different backgrounds, multiple users
- Tune thresholds in `config.py` based on real testing

---

### Day 7 — Test, Record, Document
- Bug bash session — everyone uses it for 30 min, logs issues
- Fix top 3 issues
- Record a short demo video for submission/presentation
- Update README with: how to install, how to run, gesture cheat sheet, known limitations
- Tag release `v1.0-recognition`

---

## Project Structure (Lean)

```
iPaint/
├── main.py
├── config.py
├── requirements.txt
├── capture.py           # P1
├── hand_detector.py     # P2
├── features.py          # P3
├── classifier.py        # P1 (Day 5)
├── smoothing.py         # P3 (Day 5)
├── visualizer.py        # P4
└── tts.py               # optional, Day 6
```

Flat structure is fine for a 1-week project. Refactor into folders when adding painting in Week 2+.

---

## Risks to Watch
1. **MediaPipe install issues on M1/M2 Macs** — test on Day 1, not Day 3
2. **Defining "OK" gesture** — distance threshold needs tuning per person; make it configurable
3. **Frame rate dips** — if under 20 FPS, downsize the input frame to 480x360 before MediaPipe
4. **Person dependency chains** — P1's classifier depends on P3's features. Agree on the feature dict format on Day 2 morning so nobody waits.

---

## requirements.txt (starter)

```
opencv-python
numpy
mediapipe
pyttsx3   # optional, for speech
```

---

## TL;DR
- **Pick MediaPipe** — no time to fight HSV thresholds in week 1
- **Day 4 is integration day** — do not skip it
- **7 gestures** is the sweet spot — enough to demo, few enough to debug
- **Smoothing > raw classification** — flickering labels look broken even when accuracy is high
- **Save painting for Week 2** — clean separation makes both weeks easier

---

## Daily Standup Template
Each person reports:
1. What I completed yesterday
2. What I'm working on today
3. Blockers / issues
