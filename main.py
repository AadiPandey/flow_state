import cv2
import time
import numpy as np
from modules.config import Config
from modules.state import FlowState
from modules.vision import VisionService
from modules.spotify import SpotifyService
from modules.ui import UIRenderer

class FlowApp:
    def __init__(self):
        self.state = FlowState()
        self.vision = VisionService()
        self.dj = SpotifyService()
        self.ui = UIRenderer()
        
        # Logic Timers
        self.last_action = 0
        self.distraction_start = 0
        self.settling_start = 0
        self.paused_auto = False
        self.pause_reason = ""

        try:
            task = input("What is your focus task? (Enter to skip): ")
            if task: self.state.current_task = task
        except: pass

    def update_logic(self, gesture, hand_y, is_focused, is_face):
        curr_time = time.time()
        
        # Gesture Logic
        if gesture == "PINCH":
            if self.state.pinch_start == 0: self.state.pinch_start = curr_time
            elif curr_time - self.state.pinch_start > Config.PINCH_TIME:
                self.state.is_dragging_vol = True
                
            # Volume Logic
            if self.state.is_dragging_vol:
                norm_y = np.clip(hand_y, 0.2, 0.8)
                vol = np.interp(norm_y, [0.2, 0.8], [100, 0])
                self.dj.set_volume(vol)
                self.state.volume = vol
        else:
            self.state.pinch_start = 0
            self.state.is_dragging_vol = False
            
            # Button Logic
            if curr_time - self.last_action > Config.COOLDOWN_ACTION:
                # Instant Actions(no hold needed)
                if gesture == "ONE": 
                    self.dj.command("PLAY")
                    self.last_action = curr_time
                elif gesture == "THREE": 
                    self.dj.command("PAUSE")
                    self.last_action = curr_time
                
                # Held Actions(they take longer(currently 2s))
                if gesture in ["TWO", "FOUR"]:
                    if self.state.active_gesture != gesture:
                        self.state.active_gesture = gesture
                        self.state.held_gesture_start = curr_time
                    elif curr_time - self.state.held_gesture_start > Config.HOLD_DURATION:
                        cmd = "NEXT" if gesture == "TWO" else "PREV"
                        self.dj.command(cmd)
                        self.state.held_gesture_start = curr_time + 999
                        self.last_action = curr_time
                else:
                    self.state.active_gesture = None

        # Focus Logic
        user_busy = (gesture is not None)
        if user_busy: 
            self.distraction_start = 0
        else:
            if is_focused:
                self.distraction_start = 0
                if self.paused_auto:
                    # Resume Logic
                    if self.pause_reason == "missing":
                        if self.settling_start == 0: self.settling_start = curr_time
                        if curr_time - self.settling_start > Config.SETTLING_TIME:
                            self.dj.command("PLAY")
                            self.paused_auto = False
                            self.state.status_msg = "Resumed (Settled)"
                        else:
                            left = int(Config.SETTLING_TIME - (curr_time - self.settling_start))
                            self.state.status_msg = f"Settling: {left}s"
                    else:
                        self.dj.command("PLAY")
                        self.paused_auto = False
                        self.state.status_msg = "Resumed (Focus)"
                else:
                    self.state.status_msg = self.state.current_task.upper()
            else:
                self.settling_start = 0
                if self.distraction_start == 0: self.distraction_start = curr_time
                
                if (curr_time - self.distraction_start > Config.GRACE_PERIOD) and not self.paused_auto:
                    self.dj.command("PAUSE")
                    self.paused_auto = True
                    self.pause_reason = "missing" if not is_face else "distracted"
                    self.state.status_msg = "AUTO-PAUSED"

    def run(self):
        cap = cv2.VideoCapture(0)
        
        while cap.isOpened():
            success, frame = cap.read()
            if not success: continue
            
            frame = cv2.flip(frame, 1)
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            ms = int((time.time() - self.state.start_time) * 1000)
            
            # 1. Sense
            gesture, hand_y, is_focused, is_face = self.vision.analyze(rgb, ms)
            
            # 2. Think
            self.update_logic(gesture, hand_y, is_focused, is_face)
            
            # 3. Draw
            frame = self.ui.draw(frame, self.state, gesture, hand_y)
            
            cv2.imshow('Flow Cockpit Pro', frame)
            if cv2.waitKey(5) & 0xFF == ord('q'): break
            
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    app = FlowApp()
    app.run()