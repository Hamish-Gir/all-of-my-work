import time
import pybooklid
from rich.live import Live
from rich.text import Text

target = pybooklid.read_lid_angle()
offset = 3
FPS = 10
frames = 0
zeroCount = 0
vel = 0
prevVel = 0
LastAngle = pybooklid.read_lid_angle() + offset
MaxVel = 0

prev_angle = 0
with Live(refresh_per_second=FPS) as live:
    while True:
        try:
            raw_angle = pybooklid.read_lid_angle()
            true_angle = round(raw_angle + offset)
            diff = true_angle - target
            prevVel = vel

            if true_angle == prev_angle:
                frames += 1
            else:
                frames = 0
                prev_angle = true_angle

            if frames > FPS:
                target = true_angle

            if true_angle == target:
                color = "rgb(0,255,0)"
            else:
                blue = min(255, max(0, abs(diff) * 3))
                color = f"rgb(255,0,{blue})"

            vel = abs(true_angle) - abs(LastAngle)
            if vel > MaxVel:
                MaxVel = vel
            if abs(vel) > 10:
                print("test")
            
            live.update(Text(f"{true_angle}° | {target} | {MaxVel} {vel} {prevVel} | {frames} |", style=color))
            time.sleep(1/FPS)
            LastAngle = true_angle
        except KeyboardInterrupt:
            break