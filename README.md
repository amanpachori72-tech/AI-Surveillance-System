
# AI Surveillance System

A real-time surveillance application that uses [YOLOv8](https://github.com/ultralytics/ultralytics) to detect people, bags, and weapons through a webcam, alerts when something enters a user-defined restricted zone, and logs snapshots of confirmed threats.

<p align="center">
  <img src="c:\AI_survillience_model\snapshots\PERSON_DETECTED_20260422_141134.jpg" width="70%" alt="Sample detection: person detected inside restricted zone">
</p>

## Features

- **Live YOLOv8 object detection** — person, backpack, handbag, suitcase, knife, scissors, baseball bat, gun
- **Draggable restricted zone** — draw a rectangle directly on the video feed with the mouse
- **Tiered alerting** — instant alarms for people/weapons, a configurable grace period (default 10s) before a bag left in the zone triggers an alarm
- **Threat priority system** — weapon > bag > person, so the HUD always shows the most serious active threat
- **Automatic snapshot logging** — saves a timestamped JPEG to `snapshots/` whenever a threat is confirmed, with a cooldown to avoid flooding the disk
- **Audible alarm** — cross-platform (Windows/macOS/Linux), with a beep fallback if the sound file is missing
- **Live HUD** — FPS counter, clock, zone status, bag countdown timer, and a full-width alert/secure banner

## Demo

| Restricted zone with detection | Alert triggered |
|---|---|
| ![sample 1](docs/screenshots/sample_person_detected.jpg) | ![sample 2](docs/screenshots/sample_person_detected_2.jpg) |

## Project Structure

```
ai-surveillance-system/
├── main.py                      # Entry point — run this
├── src/
│   ├── config.py                 # All tunable constants (thresholds, classes, delays)
│   ├── zone.py                   # RestrictedZone — mouse-drawn zone state + geometry
│   ├── alarm.py                  # AlarmManager — cooldown-gated, cross-platform playback
│   ├── snapshot.py               # SnapshotManager — cooldown-gated JPEG logging
│   ├── visualization.py          # Drawing helpers: boxes, zone, HUD
│   └── surveillance_system.py    # SurveillanceSystem — wires everything into the main loop
├── assets/
│   └── alarm.wav                 # Alarm sound
├── models/
│   └── yolov8n.pt                # YOLOv8 nano pretrained weights
├── docs/screenshots/              # Sample output used in this README
├── snapshots/                     # Runtime output — threat snapshots land here (gitignored)
├── requirements.txt
├── LICENSE
└── .gitignore
```

## Setup

**Requirements:** Python 3.9+ and a webcam.

```bash
git clone https://github.com/<your-username>/ai-surveillance-system.git
cd ai-surveillance-system
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

1. A window titled **AI Surveillance System** opens showing your webcam feed.
2. **Click and drag** anywhere on the video to draw the restricted zone (a yellow rectangle).
3. Detected objects are boxed and labeled in real time; objects inside the zone are outlined thicker.
4. When a tracked object is inside the zone:
   - **Person / weapon** → alarm sounds immediately, snapshot saved, zone flashes red.
   - **Bag** (backpack/handbag/suitcase) → a countdown starts (10s by default); if it's still there when the timer expires, the alarm triggers.
5. Press **Q** to quit.

## Configuration

All behavior is controlled from `src/config.py` — no need to touch detection or drawing code:

| Setting | Description |
|---|---|
| `VIDEO_SOURCE` | Camera index (`0` = default webcam) or a video file path |
| `CONFIDENCE_THRESHOLD` | Minimum YOLO confidence to count as a detection (default `0.45`) |
| `SUSPICIOUS_CLASSES` | Which COCO classes are tracked, and their alert label/color |
| `ALERT_DELAYS` | Per-alert grace period in seconds before the alarm fires (`0` = instant) |
| `ALARM_COOLDOWN_SEC` | Minimum gap between repeated alarms/snapshots for the same threat |
| `SAVE_SNAPSHOTS` | Toggle snapshot logging on/off |

## How It Works

Each frame is run through YOLOv8 (`yolov8n.pt`, the nano variant for real-time performance). Detections matching `SUSPICIOUS_CLASSES` are checked against the restricted zone by testing whether the bounding box center falls inside it. Instant-alert classes (person, weapon) trigger immediately; delayed-alert classes (bags) start a per-label timer that resets if the object leaves the zone before the delay elapses. The highest-priority active threat drives the HUD banner and snapshot label.

## Notes

- The YOLOv8 weights (`models/yolov8n.pt`) are included for convenience. If missing, `ultralytics` will auto-download them on first run.
- `snapshots/` is where the app writes its own output at runtime — the directory is tracked in git (via `.gitkeep`) but its contents are gitignored, so your local detections don't get committed.
- The alarm plays via `winsound` on Windows, `afplay` on macOS, and `paplay`/`aplay` on Linux, with an audible fallback beep if the sound file can't be found.

## License

MIT — see [LICENSE](LICENSE).
=======
# AI-Surveillance-System
>>>>>>> 57f3384bc4c7554178b0823ffa54aa31c3ec7ab9
