import math
import time
import shutil

size = shutil.get_terminal_size()

width = size.columns
height = size.lines
line = ""
eq = "math.sin(j)"
frame = 0
frametime = 0.0166666667 # the amount of time per frame, hence the name frametime, pretty neat huh

print("\033[?25l", end="")

try:
    while True:
        print("\033[H", end="")
        
        for i in range(height):
            for j in range(width):
                target_i = (height / 2) - eval(eq)
                if abs(i - target_i) < 0.8:
                    line = line + "█"
                else:
                    line = line + " "
            print(line)
            line = ""
            
        frame += 1
        time.sleep(frametime)
except KeyboardInterrupt:
    print("\033[?25h")