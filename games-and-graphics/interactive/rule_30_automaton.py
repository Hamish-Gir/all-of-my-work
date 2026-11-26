import pygame
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("rule34-4")
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((0, 0, 0))
    pygame.display.flip()
    clock.tick(60)
    # the actual code starts HERE: -----------------
    screen.set_at((5, 5), (255, 255, 255))
pygame.quit()



width = 512
steps = 512

mask = (1 << width) - 1  
state = (1 << 40) | (1 << 80)

for i in range(steps):
    for j in reversed(range(width)):
        print('▦' if (state >> j) & 1 else ' ', end='')
    print()
    
    state = (state >> 1) ^ (state | state << 1)
    state &= mask