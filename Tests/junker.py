import pygame
import time
Width = 1200
Height = 700
ratioX = Width / 200
ratioY = Height / 200 
print(ratioX)
print(ratioY)
clock = pygame.time.Clock()
pygame.init()
screen = pygame.display.set_mode((Width,Height))
running = True
while running == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    
    
    mousepos = pygame.mouse.get_pos()
    mouseposX = Width // 2 + mousepos[0] - Width/2
    mouseposY = Height // 2 + mousepos[1] - Height/2
    
    pygame.draw.rect(screen,(30,30),(mouseposX-mouseposY/ratioY,mouseposY-mouseposX/ratioX,mouseposY/ratioY,mouseposX/ratioX))

    pygame.display.flip()
    screen.fill((0,0,0))
    clock.tick(120)