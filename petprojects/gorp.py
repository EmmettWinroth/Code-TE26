import pygame

#make a trail of cubes follow the mouse cursor

#each tick update queue of x length with mouse positions
#render cubes at each spot of the list, use tuples to keep X and Y.

#start at simple loop
clock = pygame.time.Clock()
queue = [(0,0,0,0,0),(0,0,0,0,0),(0,0,0,0,0),(0,0,0,0,0),(0,0,0,0,0),(0,0,0,0,0),(0,0,0,0,0),(0,0,0,0,0),(0,0,0,0,0),(0,0,0,0,0)]
width = 800
height = 600
screen = pygame.display.set_mode((width,height))
running = True
RGB = (250,0,0)
gorp = 0
#starting simple loop to keep it open
while running == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    #GAMELOOP GOES HERE
    screen.fill((0,0,0))  
    queue.append(pygame.mouse.get_pos()+RGB)#add mouseposition to queue
    queue.pop(0) #remove first in line

#now i gotta render these
    for i in range(len(queue)):
        mem = queue[i]
        pygame.draw.circle(screen,(mem[2],mem[3],mem[4]),(mem[0],mem[1]),30*0.2*i)

    if gorp == 0:
        gorp += 1
        RGB = (255,0,0)
    elif gorp == 1:
        gorp += 1
        RGB = (255,255,0)
    elif gorp == 2:
        gorp += 1
        RGB = (0,255,0)
    elif gorp == 3:
        gorp += 1
        RGB = (0,255,255)
    elif gorp == 4:
        gorp += 1
        RGB = (0,0,255)    
    elif gorp == 5:
        gorp = 0
        RGB = (200,0,255)

    pygame.display.flip() #update the display
    clock.tick(24) #limits FPS to 30
