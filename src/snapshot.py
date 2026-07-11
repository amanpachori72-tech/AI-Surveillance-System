import os
import time
import cv2
from datetime import datetime
from src.config import SNAPSHOT_DIR, ALARM_COOLDOWN_SEC

snapshot_cooldown = {}

def save_snapshot(frame, label):
    now = time.time()
    last = snapshot_cooldown.get(label, 0)
    if now - last < ALARM_COOLDOWN_SEC:
        return
    snapshot_cooldown[label] = now
    os.makedirs(SNAPSHOT_DIR, exist_ok=True)
    ts         = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_label = label.replace(" ", "_")
    path       = os.path.join(SNAPSHOT_DIR, f"{safe_label}_{ts}.jpg")
    cv2.imwrite(path, frame)
    print(f"[SNAP] Saved: {path}")