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
Green=(34,139,34)
Brown=(139,69,19)
Blue=(135,206,235)
Yellow=(255,255,0)
#
# Spielfigur
player = py.Rect(10, 500, 50, 50)

#Tueren
doors = [
py.Rect(0,20,110,130)     #Tuer
]

# Plattformen
platforms= [
    py.Rect(0, 550, 200, 20),  # Erste Plattform
    py.Rect(550, 350, 150, 20)  # Zweite Plattform
]
# bewegbare Plattformen
moving_platforms= [
    py.Rect(450,200,300,20)     # Dritte Plattform #bewegt sich von seite zu seite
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
    screen.fill(Blue)
    py.draw.rect(screen, Red, player)  # Spielfigur zeichnen
    for platform in platforms:
        py.draw.rect(screen, Black, platform) # Plattformen zeichnen
    for platform in moving_platforms:
        py.draw.rect(screen, Yellow, platform) # bewegbare Plattformen zeichnen
    for platform in doors:
        py.draw.rect(screen, Brown, platform)
    py.display.flip()
py.quit()