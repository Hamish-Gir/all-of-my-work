import pygame
rects = [
     [10,10, 50, 50, 10],
     [20,20, 5, 10, 15]
]

def rectangles(colour, centre, sizeX, sizeY):
     pygame.draw.polygon(screen, colour, 
                              (
                                   (
                                   ((centre[0]+sizeX/2),(centre[1]+sizeY/2)), 
                                   ((centre[0]-sizeX/2),(centre[1]+sizeY/2)), 
                                   ((centre[0]-sizeX/2),(centre[1]-sizeY/2)),
                                   ((centre[0]+sizeX/2),(centre[1]-sizeY/2))
                                   )
                              )
                         )


PlaX = 0
PlaY = 0
PlaZ = 0

D = 300
screen = pygame.display.set_mode((360, 240), pygame.RESIZABLE)
pygame.display.set_caption("test")
BACKGROUND_COLOR = (0, 0, 0)
clock = pygame.time.Clock()
running = True
while running:
     keys = pygame.key.get_pressed()
     screen.fill(BACKGROUND_COLOR)
     for event in pygame.event.get():
          if event.type == pygame.QUIT:
               running = False

     if keys[pygame.K_w]:
          PlaX += 1
     elif keys[pygame.K_s]:
          PlaX -= 1
     if keys[pygame.K_a]:
          PlaY += 1
     elif keys[pygame.K_d]:
          PlaY -= 1
     if keys[pygame.K_e]:
          PlaZ += 1
     elif keys[pygame.K_q]:
          PlaZ -= 1

     for i in rects:
          x = i[2] + PlaX *D/i[4] + PlaZ
          y = i[1] + PlaY *D/i[4] + PlaZ
          rectangles((255, 255, 255), (i[2] + x, i[3] + y), i[0], i[1])

     pygame.display.flip()
     clock.tick(60)