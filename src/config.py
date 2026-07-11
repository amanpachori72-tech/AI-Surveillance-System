import os

VIDEO_SOURCE         = 0
ALARM_SOUND_PATH     = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "alarm.wav")
CONFIDENCE_THRESHOLD = 0.45
SAVE_SNAPSHOTS       = True
SNAPSHOT_DIR         = "snapshots"

# Alarm trigger delays (in seconds)
ALERT_DELAYS = {
    "PERSON DETECTED":  0,    # Instant
    "SUSPICIOUS BAG":   10,   # 10 seconds
    "WEAPON DETECTED":  0,    # Instant
}

ALARM_COOLDOWN_SEC = 8   # Gap between repeated alarm sounds

SUSPICIOUS_CLASSES = {
    "person":       ("PERSON DETECTED",  (0, 165, 255)),
    "backpack":     ("SUSPICIOUS BAG",   (0, 0, 255)),
    "handbag":      ("SUSPICIOUS BAG",   (0, 0, 255)),
    "suitcase":     ("SUSPICIOUS BAG",   (0, 0, 255)),
    "knife":        ("WEAPON DETECTED",  (0, 0, 200)),
    "scissors":     ("WEAPON DETECTED",  (0, 0, 200)),
    "baseball bat": ("WEAPON DETECTED",  (0, 0, 200)),
    "gun":          ("WEAPON DETECTED",  (0, 0, 200)),
}

THREAT_PRIORITY = {
    "WEAPON DETECTED":  3,
    "SUSPICIOUS BAG":   2,
    "PERSON DETECTED":  1,
}