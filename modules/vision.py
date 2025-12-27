import mediapipe as mp
import numpy as np
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from .config import Config

class VisionService:
    def __init__(self):
        print("Vision System Initializing...")
        self.avg_yaw = 0
        try:
            # Hand Model
            base_h = python.BaseOptions(model_asset_path='hand_landmarker.task')
            opts_h = vision.HandLandmarkerOptions(base_options=base_h, num_hands=1, running_mode=vision.RunningMode.VIDEO)
            self.hands = vision.HandLandmarker.create_from_options(opts_h)
            
            # Face Model
            base_f = python.BaseOptions(model_asset_path='face_landmarker.task')
            opts_f = vision.FaceLandmarkerOptions(base_options=base_f, num_faces=1, running_mode=vision.RunningMode.VIDEO)
            self.face = vision.FaceLandmarker.create_from_options(opts_f)
            self.ready = True
        except:
            print("bt ho gayi lala. .task file daalo")
            self.ready = False

    def analyze(self, frame, timestamp):
        if not self.ready: return None, 0.5, False, False

        mp_img = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
        
        # 1. Hands
        h_res = self.hands.detect_for_video(mp_img, timestamp)
        gesture, pinch_dist, hand_y = None, 1.0, 0.5
        
        if h_res.hand_landmarks:
            lms = h_res.hand_landmarks[0]
            pinch_dist = np.linalg.norm(np.array([lms[4].x, lms[4].y]) - np.array([lms[8].x, lms[8].y]))
            hand_y = lms[8].y
            fingers = [lms[i].y < lms[i-2].y for i in [8, 12, 16, 20]] 
            count = sum(fingers)
            
            if pinch_dist < Config.PINCH_THRESHOLD: gesture = "PINCH"
            elif count == 1 and fingers[0]: gesture = "ONE"
            elif count == 2 and fingers[0] and fingers[1]: gesture = "TWO"
            elif count == 3 and fingers[0] and fingers[1] and fingers[2]: gesture = "THREE"
            elif count == 4: gesture = "FOUR"

        # 2. Face
        f_res = self.face.detect_for_video(mp_img, timestamp)
        is_face = False
        is_focused = False
        
        if f_res.face_landmarks:
            is_face = True
            lm = f_res.face_landmarks[0]
            nose = np.array([lm[1].x, lm[1].y])
            left_ear = np.array([lm[263].x, lm[263].y]) 
            right_ear = np.array([lm[33].x, lm[33].y])  
            
            raw_yaw = (np.linalg.norm(nose - right_ear) - np.linalg.norm(nose - left_ear)) / np.linalg.norm(right_ear - left_ear)
            self.avg_yaw = (0.2 * raw_yaw) + (0.8 * self.avg_yaw)
            if abs(self.avg_yaw) < Config.YAW_THRESHOLD: is_focused = True

        return gesture, hand_y, is_focused, is_face