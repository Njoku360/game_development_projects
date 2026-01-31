import pygame

pygame.init()
im = pygame.image.load("bullets.png")
pl = im.get_rect().height
print(pl)
