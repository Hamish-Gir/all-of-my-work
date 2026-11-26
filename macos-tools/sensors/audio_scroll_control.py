# dependency hell
import numpy as np
import sounddevice as sd
import pyautogui
import queue
import threading
import time
# to be added to in future...

DEBUG = False
pyautogui.PAUSE = 0 # because with a pause this would cause issues!

dir = 5
scroll_queue = queue.Queue(maxsize=2)
BLOCKSIZE = 2048
SS = 48000
FREQ = 20000
DELTA_F = SS / BLOCKSIZE
CENTER_BIN = round(FREQ / DELTA_F)
WINDOW = np.hanning(BLOCKSIZE)
PHASE_STEP = 2 * np.pi * FREQ / SS
FRAME_OFFSETS = np.arange(BLOCKSIZE) * PHASE_STEP
FRAME = 0
FPS = 30
start_frame = 0
phase = 0.0

# i keep these two close #
def scroll_worker():
  while True:
    pyautogui.scroll(scroll_queue.get())

threading.Thread(target=scroll_worker, daemon=True).start()
# because their kinda related #

# the main guy #
def callback(indata, outdata, frames, time, status):
    global phase, dir, FRAME, start_frame, DEBUG # oh yay global variables what a staple!

    phases = phase + FRAME_OFFSETS
    wave = 0.01 * np.sin(phases)
    outdata[:] = wave[:, np.newaxis]
    
    phase = (phases[-1] + PHASE_STEP) % (2 * np.pi)
    # wave stuff, kinda just makes a 20kHz wave because it has to

    spectrum = np.abs(np.fft.rfft(indata[:, 0] * WINDOW))

    # detection
    difference = FRAME-start_frame
    if np.sum(spectrum[CENTER_BIN - 12 : CENTER_BIN - 2]) > 5: # this detects buckets up
        try:
          scroll_queue.put_nowait(dir)
        except queue.Full:
          pass
    elif np.sum(spectrum[CENTER_BIN + 3 : CENTER_BIN + 13]) > 10: # this detects buckets down
        if 3 < difference < 10: # this is for a double tap
            dir = -dir # guess what this does!
            start_frame = FRAME
        else:
            start_frame = FRAME
            
    if DEBUG == True:
       print(f"{np.sum(spectrum[CENTER_BIN + 3 : CENTER_BIN + 13]):.2f} | {np.sum(spectrum[CENTER_BIN - 12 : CENTER_BIN - 2]):.2f}")

with sd.Stream(
  samplerate=SS, blocksize=BLOCKSIZE, channels=(1, 2), callback=callback
):

  running = True
  while running == True: # main running loop, better catch it!
    try: # what? a good programming practice? in MY code? how dare they!
      FRAME += 1
      time.sleep(1/FPS) # i dont care about time.sleep() being bad on MacOS it works good enough for me, if you really cared about consistancy youd be using a MS DOS box from the '80s
    except(KeyboardInterrupt):
        print("goodbye!")
        running = False