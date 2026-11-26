import time
from macimu import IMU
# Run from the project root with sudo: sudo .venv/bin/python3.15 macos-tools/sensors/imu_accelerometer.py

totalx, totaly, totalz,cnt = 0,0,0,1
# Check if your Mac has a supported sensor (does not require root)
if not IMU.available():
    print("No supported accelerometer found on this Mac.")
    exit(1)

# Accessing the sensor stream requires root privileges
with IMU() as imu:
    cnt = 1
    # while cnt < 1000:
        # accel = imu.latest_accel()
        #if accel is not None:
         #   totalx += accel.x
          #  totaly += accel.y
           # totalz += accel.z
            #cnt += 1
        #time.sleep(0.01)
    #avex, avey, avez = totalx/cnt, totaly/cnt, totalz/cnt
    #print(f"{avex} {avey} {avez}")
    while True:
        accel = imu.latest_accel()
        if accel is not None:
            print(f"{accel.x:+.5f} | {accel.y:+.5f} | {accel.z:+.2f}")
        time.sleep(0.01)