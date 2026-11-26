import ctypes
import time

# Load required macOS frameworks
bezel = ctypes.cdll.LoadLibrary(
    "/System/Library/PrivateFrameworks/BezelServices.framework/BezelServices"
)
iokit = ctypes.cdll.LoadLibrary(
    "/System/Library/Frameworks/IOKit.framework/IOKit"
)
cf = ctypes.cdll.LoadLibrary(
    "/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation"
)

# Define C function signatures
bezel.ALCALSCopyALSServiceClient.restype = ctypes.c_void_p

iokit.IOHIDServiceClientCopyEvent.argtypes = [
    ctypes.c_void_p,
    ctypes.c_int64,
    ctypes.c_int32,
    ctypes.c_int64,
]
iokit.IOHIDServiceClientCopyEvent.restype = ctypes.c_void_p

iokit.IOHIDEventGetFloatValue.argtypes = [ctypes.c_void_p, ctypes.c_int32]
iokit.IOHIDEventGetFloatValue.restype = ctypes.c_double

cf.CFRelease.argtypes = [ctypes.c_void_p]

# Constants for Ambient Light Sensor events
kAmbientLightSensorEvent = 12
kIOHIDEventFieldAmbientLightLevel = kAmbientLightSensorEvent << 16

# Initialize the client ONCE globally so we aren't thrashing the framework
client = bezel.ALCALSCopyALSServiceClient()
if not client:
    raise RuntimeError(
        "Ambient light sensor not found (or running on a desktop Mac without one)."
    )


def get_lux(service_client):
    event = iokit.IOHIDServiceClientCopyEvent(
        service_client, kAmbientLightSensorEvent, 0, 0
    )
    if not event:
        return None

    lux = iokit.IOHIDEventGetFloatValue(event, kIOHIDEventFieldAmbientLightLevel)
    
    # Safely release only the event reference, keeping the main client alive
    cf.CFRelease(event)
    return lux


if __name__ == "__main__":
    try:
        while True:
            lux_val = get_lux(client)
            if lux_val is not None:
                print(f"Ambient Light: {lux_val:.2f} lux")
            else:
                print("Failed to read event, skipping frame...")
            time.sleep(0.1)
    except KeyboardInterrupt:
        # Clean up our global client handle on exit like civilized developers
        if client:
            cf.CFRelease(client)
        print("\nStopped.")