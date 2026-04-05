import pygame

pygame.init()

win = pygame.display.set_mode((640,480))
pygame.display.set_caption("My First Game Screen")

run = True


while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    
    win.fill((255,255,255))
    pygame.draw.rect(win,(125,215,153),pygame.Rect(290,205,60,70))
    
    pygame.display.flip()