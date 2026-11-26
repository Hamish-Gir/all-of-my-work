import pygame, math

MAP = [
    [1,1,1,1,1],
    [1,0,0,0,1],
    [1,0,1,0,1],
    [1,0,0,0,1],
    [1,1,1,1,1]
]

distances = []
rayA = 0
PlayerA = 0
PlayerX, PlayerY = 3, 3
def SCAN(fov):
    for deg in range(fov):
        global distances

        rayA = math.radians(PlayerA - fov / 2 + deg)
        rayDirX = math.cos(rayA)
        rayDirY = math.sin(rayA)
        rayX, rayY = PlayerX, PlayerY
        stepSize = 0.01
        hitWall = False

        while not hitWall:
            rayX += rayDirX * stepSize
            rayY += rayDirY * stepSize
            mapX, mapY = int(rayX), int(rayY)

            if not (0 <= mapX < len(MAP[0]) and 0 <= mapY < len(MAP)):
                break
            if MAP[mapY][mapX] == 1:
                hitWall = True
        distance = math.sqrt((rayX - PlayerX)**2 + (rayY - PlayerY)**2)
        distances.append(distance * math.cos(math.radians(deg + 0.5 - (fov / 2))))
    return distances

pygame.init()
WIDTH, HEIGHT = 480, 360
Camψ, Camθ = 0.0, 0.0
MoveS = 1.0
RotaS = 90

screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("test")
BACKGROUND_COLOR = (0, 0, 0)
clock = pygame.time.Clock()
running = True
dt = 0.0

while running:
    WIDTH = pygame.display.get_window_size()[0]
    distances = []
    screen.fill(BACKGROUND_COLOR)
    keys = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False
    keys = pygame.key.get_pressed()
    rad_a = math.radians(PlayerA)

    if keys[pygame.K_j]:
        PlayerA -= RotaS * dt
    if keys[pygame.K_l]:
        PlayerA += RotaS * dt

    move_dx = math.cos(rad_a) * MoveS * dt
    move_dy = math.sin(rad_a) * MoveS * dt

    if keys[pygame.K_w]:
        next_x = PlayerX + move_dx
        next_y = PlayerY + move_dy
        if MAP[int(PlayerY)][int(next_x)] == 0:
            PlayerX = next_x
        if MAP[int(next_y)][int(PlayerX)] == 0:
            PlayerY = next_y
    elif keys[pygame.K_s]:
        next_x = PlayerX - move_dx
        next_y = PlayerY - move_dy
        if MAP[int(PlayerY)][int(next_x)] == 0:
            PlayerX = next_x
        if MAP[int(next_y)][int(PlayerX)] == 0:
            PlayerY = next_y


    SCAN(90)
    for i in range(len(distances)):
        if distances[i] > 0.05:
            wall_height = 25 / distances[i]
            top = (HEIGHT / 2) - (wall_height / 2)
            bottom = (HEIGHT / 2) + (wall_height / 2)
            pygame.draw.line(screen, (255, 255, 255), (i * WIDTH / len(distances), bottom), (i * WIDTH / len(distances), top), width=int(WIDTH / len(distances))+1)
    pygame.display.flip()
    dt = clock.tick(120) / 1000.0

pygame.quit()