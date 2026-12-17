import pygame

pygame.init()

#Fenster
RESOLUTION = (1080, 720) #Touple ist die datentyp a.k.a. Box
fenster = pygame.display.set_mode(RESOLUTION)

#Player
player = pygame.Rect(0, 0, 100, 100)

#Game loop
while True:

    #event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    
    #Render
    fenster.fill((251, 162, 43))
    pygame.draw.rect(fenster,(195, 43, 251), player)
    pygame.display.flip()