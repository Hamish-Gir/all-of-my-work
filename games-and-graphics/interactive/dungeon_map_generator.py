import pygame
import math
import random

mapWidth = 5
mapHeight = 5
ROOMS = False

WORLD = [[1 for x in range(mapWidth)] for y in range(mapHeight)]
OPEN = 0

def room(world, sizex, sizey, x, y):
    height = len(world)
    width = len(world[0])

    half_x = sizex // 2
    half_y = sizey // 2

    start_y = max(1, y - half_y)
    end_y = min(height - 1, y - half_y + sizey)
    start_x = max(1, x - half_x)
    end_x = min(width - 1, x - half_x + sizex)

    for row in range(start_y, end_y):
        for col in range(start_x, end_x):
            world[row][col] = OPEN

goalX, goalY = 1, 1

def carve_maze(start_r, start_c):
    global goalX, goalY
    stack = [(start_r, start_c)]
    WORLD[start_r][start_c] = 0
    goalX, goalY = start_c, start_r

    while stack:
        r, c = stack[-1]
        directions = [(-2, 0), (2, 0), (0, -2), (0, 2)]
        random.shuffle(directions)

        carved = False
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 1 <= nr < mapHeight - 1 and 1 <= nc < mapWidth - 1 and WORLD[nr][nc] == 1:
                WORLD[r + dr // 2][c + dc // 2] = 0
                WORLD[nr][nc] = 0
                stack.append((nr, nc))
                goalX, goalY = nc, nr
                carved = True
                break

        if not carved:
            stack.pop()

def reset_game():
    global WORLD, goalX, goalY, playerX, playerY, playerA
    global time_left, game_over, speedconst, cam_height, score

    WORLD = [[1 for x in range(mapWidth)] for y in range(mapHeight)]
    if ROOMS == True:
        for i in range(int(random.triangular(0, 51, 0))):
            room(WORLD, random.randint(5, 10), random.randint(5, 10), random.randint(1, mapWidth), random.randint(1, mapHeight))
    carve_maze(1, 1)

    playerX = 1.5
    playerY = 1.5
    playerA = 0
    score = 0
    cam_height = 0
    time_left = 10
    game_over = False
    speedconst = 0.03

if ROOMS == True:
    try:
        for i in range(int(random.triangular(0, 51, 0))):
            room(WORLD, random.randint(5,10), random.randint(5,10), random.randint(1,mapWidth), random.randint(1,mapHeight))
        carve_maze(1, 1)
    except(NameError):
        WORLD = [[1 for x in range(mapWidth)] for y in range(mapHeight)]
carve_maze(1, 1)

playerX = 1.5
playerY = 1.5
playerA = 0
FOV = 60
thiccness = 10
score = 0

heights = []

game_over = False

cam_height = 0
def can_move(x, y, margin=0.15):
    for offset_x in (-margin, margin):
        for offset_y in (-margin, margin):
            grid_x = int(x + offset_x)
            grid_y = int(y + offset_y)
            if not (0 <= grid_x < mapWidth and 0 <= grid_y < mapHeight):
                return False
            if WORLD[grid_y][grid_x] == 1:
                return False
    return True

def SCAN(Width):
    global heights
    global extras
    extras = []
    heights = []
    for deg in range(Width + 1):
        rayAngle = math.radians((playerA - FOV / 2) + deg)
        rayDirX = math.cos(rayAngle)
        rayDirY = math.sin(rayAngle)
        
        rayX, rayY = playerX, playerY
        step_size = 0.1
        hit_wall = False
        
        while not hit_wall:
            rayX += rayDirX * step_size
            rayY += rayDirY * step_size

            mapX, mapY = int(rayX), int(rayY)

            if not (0 <= mapX < len(WORLD[0]) and 0 <= mapY < len(WORLD)):
                break
                
            if WORLD[mapY][mapX] == 1:
                hit_wall = True

        distance = math.sqrt((rayX - playerX)**2 + (rayY - playerY)**2)
        heights.append(distance * math.cos(math.radians(deg + 0.5 - (FOV / 2))))

pygame.init()


# ai slop function because occlusion is hard
def draw_goal_pillar(surface, px, py, pa, fov, scale, cam_h, gx, gy, wall_dists, falloff):
    if gx is None or gy is None:
        return

    # 1. Vector from player to center of goal tile
    dx = (gx + 0.5) - px
    dy = (gy + 0.5) - py
    dist = math.hypot(dx, dy)
    if dist < 0.05:
        return

    # 2. Relative angle in [-180, 180]
    angle_to_goal = math.degrees(math.atan2(dy, dx))
    rel_angle = (angle_to_goal - pa + 180) % 360 - 180

    # Cull if completely off-screen (with a generous margin for wide close-up pillars)
    if abs(rel_angle) > (fov / 2) + 20:
        return

    # 3. Fish-eye corrected depth & screen projection
    perp_dist = max(0.1, dist * math.cos(math.radians(rel_angle)))
    w, h = surface.get_size()

    # Pillar dimensions in screen space (matches your wall scale: 25 / dist * thiccness)
    pillar_h = (25 / perp_dist) * scale
    pillar_w = max(2, int((10 / perp_dist) * scale))  # Adjust '10' to make pillar thicker/thinner

    center_x = int(((rel_angle + fov / 2) / fov) * w)
    start_x = center_x - pillar_w // 2
    end_x = center_x + pillar_w // 2

    # Anchor bottom to the floor (matches wall bottom), extend top up into the ceiling
    bottom = (h / 2) + (pillar_h / 2) + cam_h
    top = (h / 2) - (pillar_h * 1.5) + cam_h  # 1.5x taller than walls so it stands out

    # Subtle pulse + distance fog
    pulse = 0.85 + 0.15 * math.sin(pygame.time.get_ticks() * 0.008)
    shade = (1.0 / (1.0 + perp_dist * falloff)) * pulse

    # 4. Draw slice-by-slice so walls properly occlude parts of the pillar
    for sx in range(max(0, start_x), min(w, end_x)):
        ray_idx = int((sx / w) * (len(wall_dists) - 1))
        if perp_dist < wall_dists[ray_idx]:
            # Radial gradient across the cylinder (brighter in the middle, darker on edges)
            edge_factor = 1.0 - (abs(sx - center_x) / max(1, pillar_w / 2)) * 0.5
            r = int(min(255, 60 * shade * edge_factor))
            g = int(min(255, 255 * shade * edge_factor))
            b = int(min(255, 180 * shade * edge_factor))
            pygame.draw.line(surface, (r, g, b), (sx, bottom), (sx, top), 1)
#yay

font = pygame.font.Font(None, 36)
game_over = False
gameover_surface = font.render("GAME OVER", True, (255, 50, 50))
gameover_rect = gameover_surface.get_rect(center=(100, 100))
time_left = 10
TIMER_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(TIMER_EVENT, 1000)
WIDTH, HEIGHT = FOV*thiccness, FOV*thiccness
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("video game 3d edition")
FALLOFF = 0.25

clock = pygame.time.Clock()

def create_raycaster_bg(width, height, ceiling_color, horizon_color, floor_color):
    tiny_surface = pygame.Surface((1, 3))
    tiny_surface.set_at((0, 0), ceiling_color)
    tiny_surface.set_at((0, 1), horizon_color)
    tiny_surface.set_at((0, 2), floor_color)
    return pygame.transform.smoothscale(tiny_surface, (width, height))

bg_gradient = create_raycaster_bg(WIDTH, HEIGHT, (137, 121, 77), (0, 0, 0), (137, 121, 77))
speedconst = 0.03
running = True
while running:
    radA = math.radians(playerA)
    fx = math.cos(radA)
    fy = math.sin(radA)
    speed = speedconst

    keys = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == TIMER_EVENT:
            if time_left > 0:
                time_left -= 1
            elif time_left == 0:
                game_over = True
                speedconst = 0

    if keys[pygame.K_r]:
        reset_game()

    dx, dy = 0, 0
    if keys[pygame.K_w]:
        dx += fx * speed
        dy += fy * speed
    elif keys[pygame.K_s]:
        dx -= fx * speed
        dy -= fy * speed

    if keys[pygame.K_d]:
        dx -= fy * speed
        dy += fx * speed
    elif keys[pygame.K_a]:
        dx += fy * speed
        dy -= fx * speed

    if can_move(playerX + dx, playerY):
        playerX += dx
    if can_move(playerX, playerY + dy):
        playerY += dy

    if keys[pygame.K_l]:
        playerA += 2
    elif keys[pygame.K_j]:
        playerA -= 2
    if keys[pygame.K_i]:
        cam_height += 5
    elif keys[pygame.K_k]:
        cam_height -= 5
    if cam_height > 90:
        cam_height = 90
    elif cam_height < -90:
        cam_height = -90

    screen.blit(bg_gradient, (0, 0))
    SCAN(FOV)

    for i in range(len(heights)):
        if heights[i] > 0.05:
            wall_height = 25 / heights[i] * thiccness
            BRIGHT = 1.0 / (1.0 + heights[i] * FALLOFF)

        top = (HEIGHT / 2) - (wall_height / 2)
        bottom = (HEIGHT / 2) + (wall_height / 2)
        pygame.draw.line(
            screen,
            (165*BRIGHT, 42*BRIGHT, 42*BRIGHT),
            (i * thiccness, bottom + cam_height),
            (i * thiccness, top + cam_height),
            width=thiccness
        )

    
    BRIGHT2 = 1.0 / (1.0 + math.sqrt(((goalX - playerX)**2) + ((goalY - playerY)**2)))
    bg_gradient = create_raycaster_bg(WIDTH, HEIGHT, (BRIGHT2, 128 * BRIGHT2, 128 * BRIGHT2), (0, 0, 0), (137, 121*2, 77))

    draw_goal_pillar(
        screen, playerX, playerY, playerA, FOV, thiccness, cam_height, goalX, goalY, heights, FALLOFF
    )
    
    if round(playerX, 0) == goalX and round(playerY, 0) == goalY:
        goalX, goalY = None, None
        mapWidth += 2
        mapHeight += 2
        score += 1
        time_left += 10
        playerX, playerY, playerA = 1.5,1.5,0
        WORLD = [[1 for x in range(mapWidth)] for y in range(mapHeight)]
        if ROOMS == True:
            try:
                for i in range(int(random.triangular(0, 51, 0))):
                    room(WORLD, random.randint(2,5), random.randint(2,5), random.randint(1,mapWidth), random.randint(1,mapHeight))
                carve_maze(1, 1)
            except(NameError):
                WORLD = [[1 for x in range(mapWidth)] for y in range(mapHeight)]
        carve_maze(1, 1)



    score_surface = font.render(f"Score: {score}", True, (255, 255, 255))
    time_surface = font.render(f"time left {time_left}", True, (255, 255, 255))
    if game_over:
        screen.blit(gameover_surface, gameover_rect)
    screen.blit(score_surface, (10, 10))
    screen.blit(time_surface, (10, 45))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()