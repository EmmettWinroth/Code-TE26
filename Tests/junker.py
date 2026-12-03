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
    mousepos = (mousepos[0]-15,mousepos[1]-15)
    rect = (30,30)
    color = (30,30,30)
    pygame.draw.rect(screen,color,(mousepos,rect))
    pygame.draw.rect(screen,color,((int(mousepos[0]/2),int(mousepos[1]/2)),rect))
    pygame.draw.rect(screen,color,((int(mousepos[0]/2),int(mousepos[1]*1.5)),rect))
    pygame.draw.rect(screen,color,((int(mousepos[0]*1.5),int(mousepos[1]/2)),rect))
    pygame.draw.rect(screen,color,((int(mousepos[0]*1.5),int(mousepos[1]*1.5)),rect))
    pygame.draw.rect(screen,color,((int(mousepos[0]),int(mousepos[1]/2)),rect))
    pygame.draw.rect(screen,color,((int(mousepos[0]),int(mousepos[1]*1.5)),rect))
    pygame.draw.rect(screen,color,((int(mousepos[0]*1.5),int(mousepos[1])),rect))
    pygame.draw.rect(screen,color,((int(mousepos[0]/2),int(mousepos[1])),rect))
    
    

    pygame.display.flip()
    screen.fill((0,0,0))
    clock.tick(120)