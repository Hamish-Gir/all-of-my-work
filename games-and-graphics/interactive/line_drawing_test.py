import pygame

lines = [
     [(0,0),(320,240)]
]

WIDTH, HEIGHT = 320, 240
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("test")
BACKGROUND_COLOR = (0, 0, 0)
clock = pygame.time.Clock()
running = True

while running:
    screen.fill(BACKGROUND_COLOR)
    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    pygame.draw.line(screen, (255, 255, 255), lines[0][0],lines[0][1])
    pygame.display.flip()
    clock.tick(60)
    for item in lines:
         lines[item] += 1