import pygame
from random import randint
from time import sleep
pygame.init()
#MAKE SNAKE RAHHH
#############################################################################
clock = pygame.time.Clock()
playerpos = ((200,300))
body = [(100,300),(100,300),(150,300),(200,300)]
mem = ()
gameovertext = "GAME OVER"
direction = "right"
fruit = ((400,300))
width = 800
height = 600
screen = pygame.display.set_mode((width,height))
running = True
RGB = (125,125,125)
##############################################################################
def fruitcheck(fruit,test=True):
    if playerpos == fruit:
        body.insert(0, body[0])
        while test == True:
            fruit = (randint(1, 15) * 50, randint(1, 11) * 50)
            if fruit not in body:
                test = False
    pygame.draw.circle(screen,(255,0,80),fruit,20)
    return fruit
##############################################################################
def update(asd):
    pygame.draw.rect(screen,(0,0,50),(25,25,750,550))
    if playerpos in body or playerpos[0] == 0 or playerpos[0] == 800 or playerpos[1] == 0 or playerpos[1] == 600:
        asd = False
    else:
        asd = True
    body.append(playerpos)
    body.pop(0)
    for i in range(len(body)):
        mem = body[i]
        pygame.draw.rect(screen,(round(255/len(body)*i),round(255/len(body)*i),round(255/len(body)*i)),(mem[0]-20,mem[1]-20,40,40))
    return asd
##############################################################################
#Initialize
screen.fill((50,50,50))
fruit = fruitcheck(fruit)
pygame.display.set_caption('SNAKE GAME')
##############################################################################
while running == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    #GAMELOOP GOES HERE
    ###########################################################################
        if event.type == pygame.KEYDOWN:
            if event.key == 97 and direction != "right":
                direction = "left"
                playerpos = (playerpos[0]-50,playerpos[1])
                running = update(running)
                fruit = fruitcheck(fruit)
            #a pressed
            elif event.key == 115 and direction != "up":
                direction = "down"
                playerpos = (playerpos[0],playerpos[1]+50)
                running = update(running)
                fruit = fruitcheck(fruit)
            #s pressed
            elif event.key == 100 and direction != "left":
                direction = "right"
                playerpos = (playerpos[0]+50,playerpos[1])
                running = update(running)
                fruit = fruitcheck(fruit)
            #d pressed
            elif event.key == 119 and direction != "down":
                direction = "up"
                playerpos = (playerpos[0],playerpos[1]-50)
                running = update(running)
                fruit = fruitcheck(fruit)
            #w pressed
    ##########################################################################
    pygame.display.flip() #update the display
    clock.tick(30) #limits FPS to 30
screen.fill((0,0,25))
font = pygame.font.Font('freesansbold.ttf', 100)
pygame.display.flip()
text = font.render("", True, (255,255,255),(0,0,25))
textRect = text.get_rect()
textRect.center = (100,300)
for j in range(10):
    text = font.render(gameovertext[0:j],True,(255,255,255),(0,0,25))
    screen.blit(text,textRect)
    pygame.display.flip()
    sleep(0.75)
running = True
while running == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            running = False