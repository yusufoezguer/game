#Improtierte Bilbliotheken
import pygame as py
#define COlors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)


#initilasiere Game
py.init()

#game window
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
#creat game Window
screen = py.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
py.display.set_caption("JUMP")#Name im Fenster

#load images-> hier bilder einfügen
jumpy_image = py.image.load('figur.png').convert_alpha()

#spieler klasse
class Spieler():
    def __init__(self, x, y): #Immer am anfang
        self.image = jumpy_image
        self.image = py.transform.scale(self.image, (50, 50))
        self.width = 25
        self.height = 40
        self.rect = py.Rect(0,0,self.width,self.height)
        self.rect.center = (x,y)


    def draw(self):
        screen.blit(self.image, (self.rect.x - 12 , self.rect.y - 5))
        py.draw.rect(screen, BLACK, self.rect,2) #Rechteck um das Bild


jumpy = Spieler(SCREEN_WIDTH//2, SCREEN_HEIGHT - 150)

#Game loop
running = True
while running:

    #draw background

    #draw sprite

    #screen.blit(ba kground_image, (0,0))
    #event handler, dass da Program geschlossen werden kann
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False

    screen.fill(WHITE)
    jumpy.draw()
    py.display.update()

