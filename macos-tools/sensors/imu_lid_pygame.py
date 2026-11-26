import pygame
import pybooklid
from macimu import IMU
SENSITIVITY = 1 # dont ask why i have 2 sensitivities
ACCELSENS = 100 # its because ones very small and ones big.
LidOffset = +2 # because the lid angle sensor is shockingly innaccurate

# YOU NEED SUDO TO RUN THIS SCRIPT!!
# Run from the project root with sudo: sudo .venv/bin/python3.15 macos-tools/sensors/imu_lid_pygame.py

# ugly useless pygame stuff
screen = pygame.display.set_mode((320, 240), pygame.RESIZABLE)
pygame.display.set_caption("test")
BACKGROUND_COLOR = (0, 0, 0)
clock = pygame.time.Clock()
running = True

x, y, x2, y2, y3 = 0,0,0,0,0 # initialising variables

with IMU() as imu:
    while running:
        screen.fill(BACKGROUND_COLOR) #             basic pygame stuff
        for event in pygame.event.get(): #          to get events happening currently
            if event.type == pygame.QUIT: #         and eventually close.
                running = False #.                  - call me shakespeare



        gyro = imu.latest_gyro() # initialising
        accel = imu.latest_accel() # still initialising

        if gyro is not None and accel is not None: # if this and that and this and that and this type shi
            # okay so x2 and y2 are accelerometer readings
            # and x & y are gyro readings
            x2, y2 = (screen.get_width()/2) + accel.x * ACCELSENS, (screen.get_height()/2) + accel.y * ACCELSENS
            x, y = (screen.get_width()/2) + gyro.y * SENSITIVITY, (screen.get_height()/2) + gyro.x * SENSITIVITY
            y3 = ((screen.get_height()/134) * (pybooklid.read_lid_angle()+ LidOffset))
            print(accel.z)

        # yayaya draw circles
        pygame.draw.circle(screen, (255, 255, 255), (x, y), 5)
        pygame.draw.circle(screen, (255, 0, 255), (x2, y2), 5)
        pygame.draw.line(screen, (128,128,128), (0, y3), (screen.get_width(), y3))

        # wow pygame stuff who knew
        pygame.display.flip()
        clock.tick(120)