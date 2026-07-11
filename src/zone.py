import cv2

zone = {"start": None, "end": None, "drawing": False, "set": False}

def mouse_callback(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        zone["start"]   = (x, y)
        zone["drawing"] = True
        zone["set"]     = False
    elif event == cv2.EVENT_MOUSEMOVE and zone["drawing"]:
        zone["end"] = (x, y)
    elif event == cv2.EVENT_LBUTTONUP:
        zone["end"]     = (x, y)
        zone["drawing"] = False
        zone["set"]     = True
        print(f"[ZONE] Restricted zone set: {zone['start']} -> {zone['end']}")

def get_zone_rect():
    if not zone["start"] or not zone["end"]:
        return None
    x1 = min(zone["start"][0], zone["end"][0])
    y1 = min(zone["start"][1], zone["end"][1])
    x2 = max(zone["start"][0], zone["end"][0])
    y2 = max(zone["start"][1], zone["end"][1])
    return (x1, y1, x2, y2)

def is_inside_zone(bx1, by1, bx2, by2, zone_rect):
    """Returns True if bounding box center is inside the restricted zone."""
    if zone_rect is None:
        return False
    zx1, zy1, zx2, zy2 = zone_rect
    cx = (bx1 + bx2) // 2
    cy = (by1 + by2) // 2
    return zx1 <= cx <= zx2 and zy1 <= cy <= zy2