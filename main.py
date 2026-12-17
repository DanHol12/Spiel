import pygame
import random

pygame.init()

#Fenster
RESOLUTION = WIDTH, HEIGHT =(1024, 768) #Touple ist die datentyp a.k.a. Box
fenster = pygame.display.set_mode(RESOLUTION)

#Player
w, h = 150, 150
player = pygame.Rect((WIDTH-w)//2, (HEIGHT-h)//2, w, h)

red = random.randint(1, 250)
green = random.randint(1, 250)
blue = random.randint(1, 250)
delay_time = 0

#Game loop
while True:

    #event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    #Render
    fenster.fill((251, 162, 43))
    pygame.draw.rect(fenster,(red, green, blue), player)
    delay_time = delay_time + 1
    
    if delay_time % 15 == 0:
        red = red + random.randint(1, 3)
        green = green + random.randint(1, 3)
        blue = blue + random.randint(1, 3)
    

    if red > 252:
        red = random.randint(1, 250)
    if green > 252:
        green = random.randint(1, 250)
    if blue > 252:
        blue = random.randint(1, 250)
    pygame.display.flip()
