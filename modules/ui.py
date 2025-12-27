import cv2
import time
import numpy as np
from .config import Config

class UIRenderer:
    def draw(self, frame, state, gesture, hand_y):
        h, w, _ = frame.shape
        overlay = frame.copy()
        
        # A. Top Bar
        cv2.rectangle(overlay, (0, 0), (w, 60), Config.C_BLACK, -1)
        cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, frame)
        
        # Status Text
        color = Config.C_GREEN if "Paused" not in state.status_msg else Config.C_YELLOW
        cv2.putText(frame, state.status_msg, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        
        # Session Timer
        elapsed = int(time.time() - state.start_time)
        mins, secs = divmod(elapsed, 60)
        cv2.putText(frame, f"{mins:02}:{secs:02}", (w - 120, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, Config.C_WHITE, 2)

        # B. Volume Rail
        if gesture == "PINCH":
            if state.is_dragging_vol:
                # Active Bar
                vol_h = int((h-200) * (state.volume/100))
                cv2.rectangle(frame, (w-50, 100), (w-20, h-100), Config.C_CYAN, 2)
                cv2.rectangle(frame, (w-50, h-100-vol_h), (w-20, h-100), Config.C_CYAN, -1)
                cv2.putText(frame, f"{int(state.volume)}%", (w-65, h-100-vol_h-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, Config.C_CYAN, 2)
            else:
                # Loading Spinner
                progress = min(1.0, (time.time() - state.pinch_start) / Config.PINCH_TIME)
                cx, cy = w//2, h//2
                cv2.ellipse(frame, (cx, cy), (40, 40), -90, 0, 360*progress, Config.C_YELLOW, 4)
                cv2.putText(frame, "HOLD PINCH", (cx-60, cy+60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, Config.C_YELLOW, 2)

        # C. Bottom Buttons
        if not state.is_dragging_vol:
            self._draw_buttons(frame, state, gesture)

        return frame

    def _draw_buttons(self, frame, state, gesture):
        h, w, _ = frame.shape
        btns = [
            ("PREV (4)", "FOUR", Config.HOLD_DURATION), 
            ("PAUSE (3)", "THREE", 0), 
            ("NEXT (2)", "TWO", Config.HOLD_DURATION), 
            ("PLAY (1)", "ONE", 0)
        ]
        
        step = w // 4
        for i, (label, trigger, duration) in enumerate(btns):
            cx = int(step * i + step/2)
            cy = h - 50
            
            color = Config.C_GRAY
            is_active = (gesture == trigger)
            
            if is_active:
                if duration > 0:
                    elapsed = time.time() - state.held_gesture_start
                    if state.active_gesture == trigger:
                        prog = min(1.0, elapsed / duration)
                        cv2.ellipse(frame, (cx, cy), (40, 40), -90, 0, 360*prog, Config.C_CYAN, 3)
                        if prog >= 1.0: color = Config.C_GREEN
                    else:
                        color = Config.C_WHITE 
                else:
                    color = Config.C_GREEN
            
            cv2.circle(frame, (cx, cy), 35, color, -1)
            cv2.putText(frame, label.split()[0], (cx-20, cy+5), cv2.FONT_HERSHEY_SIMPLEX, 0.4, Config.C_WHITE, 1)