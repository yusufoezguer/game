import pygame as py


#Initialisierung
py.init()

#Fenstergroesse
WIDTH, HEIGHT =1200,700
screen=py.display.set_mode((WIDTH, HEIGHT))

#Farben
White=(255,255,255)
Red=(255,0,0)
Black=(0,0,0)
Green=(34,110,34)
Brown=(56,40,20)
Blue=(135,206,235)
Yellow=(255,255,0)
Lightbrown=(84,60,30)
Darkblue=(6,2,112)


# Spielfigur
player = py.Rect(600, 630, 25, 25)

#Tueren
doors = [
py.Rect(500,20,50,60)     #Tuer
]

# Plattformen
platforms= [
    py.Rect(380, 550, 100, 9),  # Erste Plattform
    py.Rect(630,500,60,5),      # zweite Plattform
    py.Rect(550, 350, 70, 7),  # vierte Plattform
    py.Rect(775,475,60,5),     # dritte Plattform
    py.Rect(500,80,50,5)       # Tuerbalken
]
# bewegbare Plattformen auf x Achse
moving_platformsx= [
    py.Rect(450,200,50,5)     # Plattform #bewegt sich von seite zu seite
]
# bewegbare Plattformen auf y Achse
moving_platformsy= [
    py.Rect(775,420,60,5)     # bewegt sich von oben nach unten
]
# Boeden
floors = [
    py.Rect(0, 655, 7000, 400)   # Boden
]
#Waende
walls= [
    py.Rect(0,0,200,1000),
    py.Rect(1000,0,200,1000)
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
    screen.fill(Lightbrown)
    py.draw.rect(screen, Red, player)  # Spielfigur zeichnen
    for platform in platforms:
        py.draw.rect(screen, Black, platform) # Plattformen zeichnen
    for platform in moving_platformsx:
        py.draw.rect(screen, Yellow, platform) # bewegbare Plattformen zeichnen
    for platform in doors:
        py.draw.rect(screen, Brown, platform)
    for platform in floors:
        py.draw.rect(screen, Brown, platform)
    for platform in walls:
        py.draw.rect(screen,Brown,platform)
    for platform in moving_platformsy:
        py.draw.rect(screen,Darkblue,platform)

    py.display.flip()
py.quit()