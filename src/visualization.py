import cv2
from datetime import datetime
from src.config import ALERT_DELAYS
from src.zone import zone

def draw_box(frame, x1, y1, x2, y2, label, conf, color, in_zone):
    thickness = 3 if in_zone else 1
    cv2.rectangle(frame, (x1, y1), (x2, y2), color, thickness)
    text = f"{label} {conf:.0%}"
    (tw, th), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
    cv2.rectangle(frame, (x1, y1 - th - 10), (x1 + tw + 6, y1), color, -1)
    cv2.putText(frame, text, (x1 + 3, y1 - 5),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

def draw_zone(frame, zone_rect, flashing):
    if zone_rect is None:
        return
    zx1, zy1, zx2, zy2 = zone_rect
    color = (0, 0, 255) if flashing else (0, 255, 255)
    cv2.rectangle(frame, (zx1, zy1), (zx2, zy2), color, 2)
    label = "!! RESTRICTED ZONE" if flashing else "RESTRICTED ZONE"
    cv2.putText(frame, label, (zx1 + 5, zy1 + 22),
                cv2.FONT_HERSHEY_SIMPLEX, 0.65, color, 2)

def draw_hud(frame, threat_level, fps, pending_bags):
    h, w = frame.shape[:2]

    cv2.putText(frame, f"FPS: {fps:.1f}", (10, 25),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 2)
    ts = datetime.now().strftime("%Y-%m-%d  %H:%M:%S")
    cv2.putText(frame, ts, (w - 280, 25),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 2)

    if not zone["set"]:
        cv2.putText(frame, "DRAG MOUSE to draw Restricted Zone",
                    (w // 2 - 230, h // 2),
                    cv2.FONT_HERSHEY_DUPLEX, 0.8, (0, 255, 255), 2)

    if pending_bags:
        earliest_label, elapsed = min(pending_bags.items(), key=lambda x: x[1])
        delay  = ALERT_DELAYS.get("SUSPICIOUS BAG", 10)
        remain = max(0, delay - elapsed)
        cv2.putText(frame, f"BAG IN ZONE — alarm in {remain:.1f}s", (10, 55),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 100, 255), 2)

    if threat_level:
        color_map = {
            "WEAPON DETECTED": (0, 0, 220),
            "SUSPICIOUS BAG":  (0, 80, 220),
            "PERSON DETECTED": (0, 130, 255),
        }
        banner_color = color_map.get(threat_level, (0, 0, 200))
        cv2.rectangle(frame, (0, h - 50), (w, h), banner_color, -1)
        cv2.putText(frame, f"!! ALERT: {threat_level}", (20, h - 14),
                    cv2.FONT_HERSHEY_DUPLEX, 0.85, (255, 255, 255), 2)
    else:
        cv2.rectangle(frame, (0, h - 50), (w, h), (30, 140, 30), -1)
        cv2.putText(frame, "AREA SECURE", (20, h - 14),
                    cv2.FONT_HERSHEY_DUPLEX, 0.85, (255, 255, 255), 2)