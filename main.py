# import pygame
'''Write a Python program to create an empty Pygame window.
'''
'''
pygame.init()

WIDTH = 1400
HEIGHT = 800

black = (0,0,0)

screen = pygame.display.set_mode([WIDTH, HEIGHT])
pygame.display.set_caption("Simple pygame window")

fps = 60
clock = pygame.time.Clock()

run = True
while run:
  for event in pygame.event.get():
    clock.tick(fps)
    screen.fill(black)
    if event.type == pygame.QUIT:
      run = False
  pygame.display.flip()

pygame.quit()
'''
'''Write a program to create a Pygame window with an image in it. Use white colour as background RGB (255, 255, 255). You can use any image of your choice.'''

import pygame

# Initialize Pygame and set up screen dimensions
pygame.init()

WIDTH = 1400
HEIGHT = 800

white = (255, 255, 255)

screen = pygame.display.set_mode([WIDTH, HEIGHT])
pygame.display.set_caption("Window with image")

background_image = pygame.transform.scale(
    pygame.image.load(
        "image.jpeg"
    ).convert(), (WIDTH, HEIGHT))
cat = pygame.transform.scale(
    pygame.image.load(
        "cat.jpeg").
    convert_alpha(), (200, 200))
cat_rect = cat.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))


run = True
clock = pygame.time.Clock()
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    screen.blit(background_image, (0,0))
    screen.blit(cat, cat_rect)


    pygame.display.flip()

pygame.quit()