import pygame

pygame.init()

#Fenster
RESOLUTION = (1920, 1080) #Touple ist die datentyp a.k.a. Box
fenster = pygame.display.set_mode(RESOLUTION)

#Game loop
while True:

    #event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    
    #Fenster Farbieren
    fenster.fill((251, 162, 43))

#Render
    pygame.display.flip()