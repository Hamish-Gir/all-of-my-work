import ctypes
import struct
import queue
import threading
import time
import pyautogui

# 1. Remove PyAutoGUI's default 0.1s delay and keep failsafe active
pyautogui.PAUSE = 0
pyautogui.FAILSAFE = True

error = 5
target = 30
minTarget = 10
maxTarget = 50
Range = (maxTarget+error) - (minTarget-error)

mt = ctypes.CDLL("/System/Library/PrivateFrameworks/MultitouchSupport.framework/MultitouchSupport")
core_foundation = ctypes.CDLL("/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation")

# 2. Set maxsize=1 so old scroll events drop instead of piling up
scroll_queue = queue.Queue(maxsize=1)

def scroll_worker():
    while True:
        val = scroll_queue.get()
        if val is None:  # Clean exit signal
            break
        pyautogui.scroll(val)

threading.Thread(target=scroll_worker, daemon=True).start()

FULL_FRAME_CB = ctypes.CFUNCTYPE(
    None, ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint8), ctypes.c_int
)

mt.MTDeviceCreateDefault.restype = ctypes.c_void_p
mt.MTRegisterFullFrameCallback.argtypes = [ctypes.c_void_p, FULL_FRAME_CB, ctypes.c_int, ctypes.c_int]
mt.MTDeviceStart.argtypes = [ctypes.c_void_p, ctypes.c_int]
mt.MTDeviceStop.argtypes = [ctypes.c_void_p]

# Set up CFRunLoopRunInMode types
core_foundation.CFRunLoopRunInMode.argtypes = [ctypes.c_void_p, ctypes.c_double, ctypes.c_bool]
core_foundation.CFRunLoopRunInMode.restype = ctypes.c_int32
kCFRunLoopDefaultMode = ctypes.c_void_p.in_dll(core_foundation, "kCFRunLoopDefaultMode")

@FULL_FRAME_CB
def on_full_frame(device, data_ptr, size):
    if size < 68:
        return
    raw = bytes(data_ptr[:size])
    vals = {
        idx: struct.unpack_from("<h", raw, idx)[0]
        for idx in range(0, size - 1, 2)
    }
    splice = vals.get(64)
    if splice is None:
        return
    if splice > minTarget and splice < maxTarget:
        diff = splice - target
    if diff != -error:
        try:
            scroll_queue.put_nowait(diff/(Range/2)*4)
        except queue.Full:
            pass
        print(diff)

device = mt.MTDeviceCreateDefault()
if not device:
    exit(1)

mt.MTRegisterFullFrameCallback(device, on_full_frame, 0, 0)
mt.MTDeviceStart(device, 0)

try:
    while True:
        core_foundation.CFRunLoopRunInMode(kCFRunLoopDefaultMode, 0.05, False)
except KeyboardInterrupt:
    mt.MTDeviceStop(device)
    scroll_queue.put(None)