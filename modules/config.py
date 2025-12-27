class Config:
    # Timers (Seconds)
    COOLDOWN_ACTION = 1.5
    HOLD_DURATION = 2.0
    PINCH_TIME = 1.0
    SETTLING_TIME = 5.0
    GRACE_PERIOD = 1.5
    
    # Thresholds
    YAW_THRESHOLD = 0.35
    PINCH_THRESHOLD = 0.05
    CONFIDENCE = 0.6
    
    # Colors (BGR)
    C_GREEN = (0, 255, 0)
    C_RED = (0, 0, 255)
    C_YELLOW = (0, 255, 255)
    C_CYAN = (255, 255, 0)
    C_GRAY = (50, 50, 50)
    C_WHITE = (255, 255, 255)
    C_BLACK = (0, 0, 0)