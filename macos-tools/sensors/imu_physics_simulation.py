import pygame
from macimu import IMU
import random

# Run from the project root with sudo: sudo .venv/bin/python3.15 macos-tools/sensors/imu_physics_simulation.py
screen = pygame.display.set_mode((320, 240), pygame.RESIZABLE)
pygame.display.set_caption("test")
BACKGROUND_COLOR = (0, 0, 0)
clock = pygame.time.Clock()
running = True
SENSITIVITY = 100000
x, y = 360,240
accelx, accely = 0,0
dt = 0.001
offsetX, offsetY = 0,0
RADIUS = 1
MASS = 20

import pygame

class Box:
    def __init__(self, top, bottom, left, right, color=(255, 0, 0)):
        self.color = color
        self.rect = pygame.Rect(left, top, right - left, bottom - top)

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)

class Ball:
    def __init__(self, radius, x, y, accelx, accely, mass):
        self.radius = radius
        self.x = x
        self.y = y
        self.accelx = accelx
        self.accely = accely
        self.mass = mass
        self.ballSurface = pygame.Surface((self.radius*2, self.radius*2), pygame.SRCALPHA)
        pygame.draw.circle(self.ballSurface, (255, 255, 255), (self.radius, self.radius), self.radius)

    def move(self, accelx, accely, dt):
        self.accelx += accelx * dt
        self.x += self.accelx * dt
        self.accely += accely * dt
        self.y += self.accely * dt

    def collide(self, TOP, BOTTOM, RIGHT, LEFT, bounciness=1):
        if self.x >= RIGHT - self.radius:
            self.x = RIGHT - self.radius
            self.accelx = -self.accelx * bounciness
        elif self.x <= LEFT + self.radius:
            self.x = LEFT + self.radius
            self.accelx = -self.accelx * bounciness

        if self.y >= BOTTOM - self.radius:
            self.y = BOTTOM - self.radius
            self.accely = -self.accely * bounciness
        elif self.y <= TOP + self.radius:
            self.y = TOP + self.radius
            self.accely = -self.accely * bounciness

    def collideBOX(self, TOP, BOTTOM, RIGHT, LEFT, bounciness=1):
        if (
            LEFT - self.radius <= self.x <= RIGHT + self.radius
            and TOP - self.radius <= self.y <= BOTTOM + self.radius
        ):
            pen_left = abs(self.x - (LEFT - self.radius))
            pen_right = abs((RIGHT + self.radius) - self.x)
            pen_top = abs(self.y - (TOP - self.radius))
            pen_bottom = abs((BOTTOM + self.radius) - self.y)
            shallowest = min(pen_left, pen_right, pen_top, pen_bottom)
            if shallowest == pen_left:
                self.x = LEFT - self.radius
                self.accelx = -abs(self.accelx) * bounciness
            elif shallowest == pen_right:
                self.x = RIGHT + self.radius
                self.accelx = abs(self.accelx) * bounciness
            elif shallowest == pen_top:
                self.y = TOP - self.radius
                self.accely = -abs(self.accely) * bounciness
            else:
                self.y = BOTTOM + self.radius
                self.accely = abs(self.accely) * bounciness
    #ai slop function because damn im lazy rn
    def collideBALL(self, other, bounciness=0.8):
        dx = other.x - self.x
        dy = other.y - self.y
        min_dist = self.radius + other.radius
        dist_sq = dx * dx + dy * dy

        if dist_sq >= min_dist * min_dist:
            return

        dist = dist_sq ** 0.5
        if dist == 0:
            nx, ny = 1.0, 0.0
            dist = 0.01
        else:
            nx, ny = dx / dist, dy / dist

        overlap = min_dist - dist
        inv_m1 = 1.0 / self.mass
        inv_m2 = 1.0 / other.mass
        inv_mass_sum = inv_m1 + inv_m2

        self.x -= nx * overlap * (inv_m1 / inv_mass_sum)
        self.y -= ny * overlap * (inv_m1 / inv_mass_sum)
        other.x += nx * overlap * (inv_m2 / inv_mass_sum)
        other.y += ny * overlap * (inv_m2 / inv_mass_sum)

        rvx = other.accelx - self.accelx
        rvy = other.accely - self.accely
        vel_along_normal = rvx * nx + rvy * ny

        if vel_along_normal > 0:
            return

        impulse = -(1.0 + bounciness) * vel_along_normal / inv_mass_sum
        self.accelx -= (impulse * inv_m1) * nx
        self.accely -= (impulse * inv_m1) * ny
        other.accelx += (impulse * inv_m2) * nx
        other.accely += (impulse * inv_m2) * ny

with IMU() as imu:
    accel = imu.latest_accel()
    if accel is not None:
        offsetX = accel.x
        offsetY = accel.y
        print(f"{offsetX} | {offsetY}")
    boxes = [
    Box(50,60,50,60),
    Box(320,350,120,150)
    ]
    balls = [
        Ball(RADIUS, random.randint(0, screen.get_width()), random.randint(0, screen.get_height()), 0, 0, MASS) for _ in range(500)
    ]
    while running:
        accel = imu.latest_accel()
        screen.fill(BACKGROUND_COLOR)

        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if accel is not None:
            tilt_x = round(accel.x, 1) - round(offsetX, 1)
            tilt_y = -(round(accel.y, 1) - round(offsetY, 1))
        else:
            tilt_x, tilt_y = 0,0

        if keys[pygame.K_r]:
            offsetX = accel.x
            offsetY = accel.y
            print(f"{offsetX} | {offsetY}")


        
        BList = []
        tilt_scale_x = tilt_x * SENSITIVITY * dt
        tilt_scale_y = tilt_y * SENSITIVITY * dt
        for b in balls:
            if keys[pygame.K_m]:
                b.accelx *= 2
                b.accely *= 2

            inv_mass = 1.0 / b.mass
            damping = 1.0 - (0.1 * inv_mass)
            vx = (b.accelx + tilt_scale_x * inv_mass) * damping
            vy = (b.accely + tilt_scale_y * inv_mass) * damping
            b.move(vx, vy, dt)
            b.collide(0, screen.get_height(), screen.get_width(), 0, 0)
            b.collideBOX(50, 60, 60, 50, 0.6)
            b.collideBOX(320, 350, 150, 120)
            BList.append((b.ballSurface, (b.x - b.radius, b.y - b.radius)))
        screen.fblits(BList)

        for box in boxes:
            box.draw(screen)
        for i in range(len(balls)):
            for j in range(i + 1, len(balls)):
                balls[i].collideBALL(balls[j], bounciness=0.8)
        pygame.display.flip()
        dt = clock.tick(120) /1000
        print(clock.get_fps())