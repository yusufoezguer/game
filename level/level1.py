import pygame as py
from objects.player import Player
from objects.floor import Floor
from objects.platform import Platform

class Level1:
    def __init__(self, gravity, screen):
        self.level = 1
        self.screen = screen
        self.SCREEN_WIDTH, self.SCREEN_HEIGHT = screen.get_size()

        #konstanten
        self.gravity = gravity
        self.background = py.image.load("images/background_lvl1.png")
        self.background = py.transform.smoothscale(self.background, (self.SCREEN_WIDTH, self.SCREEN_HEIGHT))

        #objekte
        self.player = Player("images/Spielfigur v1.2.png", (300, 400), 100, 10, screen)
        self.floor = Floor("images/Gamelayout_Level_1_grass.png", (0, self.SCREEN_HEIGHT - 30), 30, self.SCREEN_WIDTH, screen)
        self.platform1 = Platform((50, 500), 2, screen)
        self.platform2 = Platform((400, 400), 1, screen)
        self.platform3 = Platform((700, 240), 1, screen)
        self.platform4 = Platform((1040, 150), 2, screen)

        self.platforms = [self.platform1, self.platform2, self.platform3, self.platform4]

        self.door = py.image.load("images/door_open.png")
        self.door_size = self.door.get_size()
        self.door_rect = py.Rect(1115, 51, self.door_size[0], self.door_size[1])

    def check_level_done(self):
        if self.player.rect.colliderect(self.door_rect):
            return True
        else:
            return False

    def draw_door(self):
        self.screen.blit(self.door, self.door_rect.topleft)

    def draw(self):
        self.screen.blit(self.background, (0,0))

        keys = py.key.get_pressed()
        if keys[py.K_a] or keys[py.K_d]:
            self.player.move(keys, self.SCREEN_WIDTH, self.platforms)

        #animationen
        self.player.gravitate(self.gravity)
        self.player.check_on_floor(self.floor)
        self.player.check_platform_collision(self.platforms)

        #zeichnen
        self.draw_door()
        self.player.draw()
        self.floor.draw()
        for platform in self.platforms:
            platform.draw()