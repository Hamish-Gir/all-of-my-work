import pybooklid
import time

target = 90
offset = +2
        

while True:
    raw_angle = pybooklid.read_lid_angle()
    true_angle = raw_angle + offset

    if true_angle == target:
        time.sleep(1)
        if true_angle == target:
            print(f"You got it! {true_angle}")
            break
    elif true_angle < target:
        print(f"too small! {true_angle}")
    else:
        print(f"too big {true_angle}!")