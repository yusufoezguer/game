import pygame as py
White=(255,255,255)
Red=(255,0,0)
Black=(0,0,0)
Green=(34,110,34)
Brown=(56,40,20)
Blue=(135,206,235)
Yellow=(255,255,0)
Lightbrown=(84,60,30)
Darkblue=(6,2,112)

class Level0:
    def __init__(self,screen):
        self.level = 0
        self.player = py.Rect(600, 630, 25, 25)
        self.screen = screen
        self.platforms = [
            py.Rect(380, 550, 100, 9),  # Erste Plattform
            py.Rect(630, 500, 60, 5),  # zweite Plattform
            py.Rect(550, 350, 70, 7),  # vierte Plattform
            py.Rect(775, 475, 60, 5),  # dritte Plattform
            py.Rect(500, 80, 50, 5)
        ]
        self.moving_platformsx = [
            py.Rect(450, 200, 50, 5)  # Plattform #bewegt sich von seite zu seite
        ]
        self.moving_platformsy = [
            py.Rect(775,420,60,5)     # bewegt sich von oben nach unten
        ]
        self.floors = [
            py.Rect(0, 655, 7000, 400)  # Boden
        ]

        self.walls = [
            py.Rect(0, 0, 200, 1000),
            py.Rect(1000, 0, 200, 1000)
        ]
        self.door = [py.Rect(500,20,50,60)]

        self.ziel = self.door
#level wechseln
    def update(self):
        if self.player.colliderect(self.ziel):
            return "level1" #wechsel zu level 1
        else: return None

    def draw(self,screen):
        py.draw.rect(screen, Red, self.player)  # Spielfigur zeichnen
        for self.platform in self.platforms:
            py.draw.rect(screen, Black, self.platform)  # Plattformen zeichnen
        for self.platform in self.moving_platformsx:
            py.draw.rect(screen, Yellow, self.platform)  # bewegbare Plattformen zeichnen
        for self.platform in self.doors:
            py.draw.rect(screen, Brown, self.platform)
        for self.platform in self.floors:
            py.draw.rect(screen, Brown, self.platform)
        for self.platform in self.walls:
            py.draw.rect(screen, Brown, self.platform)
        for self.platform in self.moving_platformsy:
            py.draw.rect(screen, Darkblue, self.platform)