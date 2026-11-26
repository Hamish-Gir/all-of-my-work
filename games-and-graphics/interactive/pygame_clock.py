import time
import pygame

pygame.font.init()
text = pygame.font.Font(None, 20)
screen = pygame.display.set_mode((320, 240), pygame.RESIZABLE)
pygame.display.set_caption("test")
BACKGROUND_COLOR = (0, 0, 0)
clock = pygame.time.Clock()
running = True

while running:
    screen.fill(BACKGROUND_COLOR)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    width = screen.get_width()
    height = screen.get_height()
    current_time = time.strftime("%H:%M:%S", time.localtime())
    time_surface = text.render(current_time, True, (255, 255, 255))
    screen.blit(time_surface, (width/2, height/2))
    pygame.display.flip()
    clock.tick(120)