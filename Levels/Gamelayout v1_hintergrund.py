import pygame


#Initialisierung
pygame.init()

#Fenstergroesse
WIDTH, HEIGHT =1200,700
screen=pygame.display.set_mode((WIDTH, HEIGHT))

#Farben
White=(255,255,255)
Red=(255,0,0)
Black=(0,0,0)
Green=(34,139,34)
Brown=(139,69,19)
Blue=(135,206,235)
# Spielfigur
player = pygame.Rect(100, 500, 50, 50)

#Wolken
cloud1 = pygame.image.load("../Gamelayout pngs/cloud (1).png")
cloud_koordinate1 = cloud1.get_rect()
cloud_koordinate1 = (100,100)

cloud2 = pygame.image.load("../Gamelayout pngs/cloud (1).png")
cloud_koordinate2 = cloud2.get_rect()
cloud_koordinate2 = (500,100)



# Boeden
floors = [
    pygame.Rect(0, 550, 7000, 400)   # Boden
]
# Tueren
door = pygame.image.load("../Gamelayout pngs/open-door.png")
door_koordinate = door.get_rect()
door_koordinate.topleft = (1099,94)
# Plattformen
platforms= [
    pygame.Rect(300, 450, 200, 20),  # Erste Plattform
    pygame.Rect(550, 350, 150, 20),  # Zweite Plattform
    pygame.Rect(900,200,300,20),     # Dritte Plattform

    ]

# Hauptschleife
running = True
clock = pygame.time.Clock()

while running:
    clock.tick(60)  # 60 FPS

    # Events abfragen
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

 # Bildschirm aktualisieren
    screen.fill(Blue)
    screen.blit(cloud1,cloud_koordinate1)
    screen.blit(cloud2,cloud_koordinate2)
    screen.blit(door,door_koordinate)
    pygame.draw.rect(screen, Red, player)  # Spielfigur zeichnen
    for platform in platforms:
        pygame.draw.rect(screen, Black, platform)  # Plattformen zeichnen
    for platform in floors:
        pygame.draw.rect(screen, Green, platform)
    pygame.display.flip()

pygame.quit()