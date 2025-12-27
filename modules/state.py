from dataclasses import dataclass
import time

@dataclass
class FlowState:
    # User Intent
    current_task: str = "Deep Work"
    
    # Metrics
    start_time: float = time.time()
    
    # System Status
    volume: int = 50
    status_msg: str = "Initializing"
    
    # Interaction State
    active_gesture: str = None
    pinch_start: float = 0
    is_dragging_vol: bool = False
    held_gesture_start: float = 0