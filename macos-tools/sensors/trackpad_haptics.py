import time
from AppKit import NSHapticFeedbackManager, NSHapticFeedbackPatternGeneric

def strong_vibration(pulses=5, speed=0.05):
    performer = NSHapticFeedbackManager.defaultPerformer()
    
    print("MIKU MIKU BEEEEEEEEEEEEEEEEEEEAAAAAAAAAAAAAAAAAAAAAAAAM!")
    for _ in range(pulses):
        performer.performFeedbackPattern_performanceTime_(
            NSHapticFeedbackPatternGeneric, 1
        )
        time.sleep(speed)

if __name__ == "__main__":     
    strong_vibration(pulses=10000, speed=0.01)
