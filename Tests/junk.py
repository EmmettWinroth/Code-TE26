import pygame
import sys
# Initialize Pygame
pygame.init()
# Screen resolution
screen = pygame.display.set_mode((720, 480))
pygame.display.set_caption("Button Game")
# Colors
WHITE = (255, 255, 255)
LIGHT_GRAY = (170, 170, 170)
DARK_GRAY = (100, 100, 100)
# Font and text
font = pygame.font.SysFont('Corbel', 35)
text = font.render('Click Me', True, WHITE)
# Button dimensions
button_width = 200
button_height = 60
button_x = (720 - button_width) // 2
button_y = (480 - button_height) // 2
# Game loop
while True:
   screen.fill((60, 25, 60)) # Background color
   # Get mouse position
   mouse = pygame.mouse.get_pos()
   # Check if mouse is over the button
   if button_x <= mouse[0] <= button_x + button_width and button_y <= mouse[1] <= button_y + button_height:
       pygame.draw.rect(screen, LIGHT_GRAY, [button_x, button_y, button_width, button_height])
   else:
       pygame.draw.rect(screen, DARK_GRAY, [button_x, button_y, button_width, button_height])
   # Display text on the button
   screen.blit(text, (button_x + 50, button_y + 10))
   # Event handling
   for event in pygame.event.get():
       if event.type == pygame.QUIT:
           pygame.quit()
           sys.exit()
       if event.type == pygame.MOUSEBUTTONDOWN:
           if button_x <= mouse[0] <= button_x + button_width and button_y <= mouse[1] <= button_y + button_height:
               print("Button Clicked!")
   # Update the display
   pygame.display.update()