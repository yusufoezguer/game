
from random import randint

import pygame as py

x=randint

#Initialisierung
py.init()

#Fenstergroesse
WIDTH, HEIGHT =1200,700
screen=py.display.set_mode((WIDTH, HEIGHT))

#Farben
White=(255,255,255)
Red=(255,0,0)
Black=(0,0,0)
Green=(34,139,34)
Brown=(139,69,19)
Purple=(128,0,128)

# Spielfigur
player = py.Rect(1100, 500, 50, 50) # x muss da sein wo man runterfaellt

# Boeden
floors = [
    py.Rect(0, 550, 7000, 400)   # Boden
]
# Tueren
doors = [
py.Rect(0,420,110,130)     #Tuer
]

# Gegner
opps= [
    py.Rect(600,350,100,200) #wenn Kollisionscounter auf 3 ist verschwindet Gegner und Borderfunktion wird aktiviert
]

# Schadensbloecke
spiked_blocks= [
    py.Rect(200,350,50,50) #x wird zufaellig generiert, wenn Block mit Gegner kollidiert wird neuer Block generiert und Kollisionscounter von Gegner geht 1 hoch
]



# Hauptschleife
running = True
clock = py.time.Clock()

while running:
    clock.tick(60)  # 60 FPS

    # Events abfragen
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False

 # Bildschirm aktualisieren
    screen.fill(White)
    py.draw.rect(screen, Red, player)  # Spielfigur zeichnen
    for platform in floors:
        py.draw.rect(screen, Green, platform)
    for platform in doors:
        py.draw.rect(screen, Brown, platform)
    for platform in opps:
        py.draw.rect(screen, Purple, platform)
    for platform in spiked_blocks:
        py.draw.rect(screen,Black,platform)


    py.display.flip()
py.quit()