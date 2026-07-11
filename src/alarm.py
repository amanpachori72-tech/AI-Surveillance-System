import os
import time
import threading
import winsound
from datetime import datetime

class AlarmManager:
    def __init__(self, sound_path, cooldown):
        self.sound_path  = sound_path
        self.cooldown    = cooldown
        self._last_alarm = {}
        self._lock       = threading.Lock()
        self._playing    = False

        if os.path.exists(self.sound_path):
            print(f"[OK] Alarm sound found: {self.sound_path}")
        else:
            print(f"[!!] Alarm sound NOT found: {self.sound_path}")
            print(f"     Make sure 'alarm.wav' is placed inside the 'assets/' folder.")

    def trigger(self, threat_label):
        now = time.time()
        with self._lock:
            last = self._last_alarm.get(threat_label, 0)
            if now - last >= self.cooldown:
                self._last_alarm[threat_label] = now
                threading.Thread(target=self._play, daemon=True).start()
                print(f"[ALARM] {threat_label} @ {datetime.now().strftime('%H:%M:%S')}")

    def _play(self):
        if self._playing:
            return
        self._playing = True
        try:
            if os.path.exists(self.sound_path):
                winsound.PlaySound(self.sound_path, winsound.SND_FILENAME)
            else:
                winsound.Beep(1000, 800)
        except Exception as e:
            print(f"[!!] Sound error: {e}")
        finally:
            self._playing = False