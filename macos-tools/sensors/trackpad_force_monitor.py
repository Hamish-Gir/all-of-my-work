import sys
from AppKit import NSEvent, NSEventMaskPressure
from PyObjCTools import AppHelper

def pressure_callback(event):
    loc = event.locationInWindow()
    x, y = loc.x, loc.y
    pressure = event.pressure()
    stage = event.stage()
    
    print(f"Coordinates: X={x:4.1f}, Y={y:4.1f} | Pressure: {pressure:.3f} | Stage: {stage}")
    return event

def main():
    print("Listening for LOCAL trackpad force events...")
    print("-> Click and push hard *inside* this active app window to test!")
    
    # Changed to addLocalMonitor - works inside the app without heavy security flags
    NSEvent.addLocalMonitorForEventsMatchingMask_handler_(
        NSEventMaskPressure, 
        pressure_callback
    )
    
    try:
        AppHelper.runConsoleEventLoop()
    except KeyboardInterrupt:
        print("\nExiting...")
        sys.exit(0)

if __name__ == "__main__":
    main() 