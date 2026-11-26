from macimu import IMU
import pyautogui
pyautogui.PAUSE = 0
# Run from the project root with sudo: sudo .venv/bin/python3.15 macos-tools/sensors/imu_mouse_control.py

SENSITIVITY = 0.25



totalx, totaly, totalz,cnt = 0,0,0,1
if not IMU.available():
    print("No supported accelerometer found on this Mac.")
    exit(1)

with IMU() as imu:
    WIDTH = 360
    HEIGHT = 240
    running = True


    xp, yp, zp = 0.0, 0.0, 0.0
    xa, ya, za = 0.0, 0.0, 0.0

    while running:
        gyro = imu.latest_gyro()
        accel = imu.latest_accel()
        if gyro is not None:
            xp = gyro.x
            yp = gyro.y
            zp = gyro.z
        if accel is not None:
            xa = accel.x
            ya = accel.y
            za = accel.z

        pyautogui.move(yp * SENSITIVITY, xp * SENSITIVITY)