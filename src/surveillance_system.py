import cv2
import time
import threading
from ultralytics import YOLO
import src.config as cfg
from src.zone import zone, mouse_callback, get_zone_rect, is_inside_zone
from src.alarm import AlarmManager
from src.snapshot import save_snapshot
from src.visualization import draw_box, draw_zone, draw_hud

def run_surveillance():
    print("[*] Loading YOLO model...")
    # Looks for model weights inside models folder
    model = YOLO("models/yolov8n.pt")
    print("[OK] Model ready.\n")
    print("[INFO] Drag a rectangle on the video window to set the restricted zone.\n")

    alarm = AlarmManager(cfg.ALARM_SOUND_PATH, cfg.ALARM_COOLDOWN_SEC)

    cap = cv2.VideoCapture(cfg.VIDEO_SOURCE)
    if not cap.isOpened():
        print("[!!] Cannot open video source.")
        return

    cv2.namedWindow("AI Surveillance System")
    cv2.setMouseCallback("AI Surveillance System", mouse_callback)
    print("[OK] Camera opened. Drag to draw zone. Press Q to quit.\n")

    prev_time       = time.time()
    zone_entry_time = {}   
    flash_state     = False

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[!!] Frame read failed.")
            break

        now = time.time()
        fps = 1.0 / max(now - prev_time, 1e-6)
        prev_time = now

        zone_rect = get_zone_rect()

        if zone["drawing"] and zone["start"] and zone["end"]:
            cv2.rectangle(frame, zone["start"], zone["end"], (0, 255, 255), 1)

        results = model(frame, conf=cfg.CONFIDENCE_THRESHOLD, verbose=False)[0]

        highest_threat   = None
        highest_priority = -1
        alert_needed     = False
        pending_bags     = {}   
        seen_labels_in_zone = set()

        for box in results.boxes:
            cls_id = int(box.cls[0])
            conf   = float(box.conf[0])
            name   = model.names[cls_id].lower()

            if name not in cfg.SUSPICIOUS_CLASSES:
                continue

            alert_label, color = cfg.SUSPICIOUS_CLASSES[name]
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            in_zone = is_inside_zone(x1, y1, x2, y2, zone_rect)

            draw_box(frame, x1, y1, x2, y2, alert_label, conf, color, in_zone)

            if not in_zone or not zone["set"]:
                continue

            delay = cfg.ALERT_DELAYS.get(alert_label, 0)

            if delay == 0:
                alarm.trigger(alert_label)
                alert_needed = True
                priority = cfg.THREAT_PRIORITY.get(alert_label, 0)
                if priority > highest_priority:
                    highest_priority = priority
                    highest_threat   = alert_label
            else:
                seen_labels_in_zone.add(alert_label)
                if alert_label not in zone_entry_time:
                    zone_entry_time[alert_label] = now
                    print(f"[ZONE] {alert_label} entered restricted zone — alarm in {delay}s")
                elapsed = now - zone_entry_time[alert_label]
                pending_bags[alert_label] = elapsed
                if elapsed >= delay:
                    alarm.trigger(alert_label)
                    alert_needed = True
                    priority = cfg.THREAT_PRIORITY.get(alert_label, 0)
                    if priority > highest_priority:
                        highest_priority = priority
                        highest_threat   = alert_label

        for label in list(zone_entry_time.keys()):
            if label not in seen_labels_in_zone:
                print(f"[ZONE] {label} left restricted zone — timer reset")
                del zone_entry_time[label]

        if alert_needed:
            flash_state = (int(now * 4) % 2 == 0)
        else:
            flash_state = False

        draw_zone(frame, zone_rect, flash_state)

        if cfg.SAVE_SNAPSHOTS and alert_needed and highest_threat:
            threading.Thread(
                target=save_snapshot,
                args=(frame.copy(), highest_threat),
                daemon=True
            ).start()

        draw_hud(frame, highest_threat, fps, pending_bags)
        cv2.imshow("AI Surveillance System", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            print("[*] Quit requested.")
            break

    cap.release()
    cv2.destroyAllWindows()
    print("[*] Surveillance system stopped.")