import pygame

pygame.init()

#Fenster
RESOLUTION = WIDTH, HEIGHT =(1024, 768) #Touple ist die datentyp a.k.a. Box
fenster = pygame.display.set_mode(RESOLUTION)

#Player
w, h = 50, 50
player = pygame.Rect((WIDTH-w)//2, (HEIGHT-h)//2, w, h)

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