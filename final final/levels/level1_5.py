import pygame as py
from things.floor import Floor
from things.platform import Platform
from things.moving_platform import Moving_Platform
from things.player import Player


class Level1_5:
    def __init__(self, gravity, floor_height, screen):
        self.level = 1.5
        self.screen = screen
        self.SCREEN_WIDTH, self.SCREEN_HEIGHT = screen.get_size()

        #konstanten
        self.gravity = gravity
        self.background = py.image.load("images/background_lvl1.png")
        self.background = py.transform.smoothscale(self.background, (self.SCREEN_WIDTH, self.SCREEN_HEIGHT))

        #objekte
        self.player = Player("images/player1.png", (300, 400), 100, 10, floor_height, screen)
        self.opponent = Opponent("images/opponent1.png", (500, self.SCREEN_HEIGHT - 30 - 100), 100, screen)
        self.opponent.random_move(self.SCREEN_WIDTH)
        self.floor = Floor("images/floor_grass.png", (0, self.SCREEN_HEIGHT - floor_height), floor_height, self.SCREEN_WIDTH, screen)
        self.platforms = []

        self.door_x = 0
        self.door_scaler = 30
        self.door = py.image.load("images/door_open.png")
        self.door_size = self.door.get_size()
        self.door_y = self.SCREEN_HEIGHT - floor_height + 12 - self.door_size[1]
        self.door_rect = py.Rect(self.door_x + self.door_scaler, self.door_y + self.door_scaler, self.door_size[0] - self.door_scaler, self.door_size[1] - self.door_scaler)

    def check_level_done(self):
        if self.player.rect.colliderect(self.door_rect):
            return True
        else:
            return False

    def draw_door(self):
        self.screen.blit(self.door, (self.door_x, self.door_y))

    def draw(self):
        self.screen.blit(self.background, (0,0))

        keys = py.key.get_pressed()
        if keys[py.K_a] or keys[py.K_d] or keys[py.K_LSHIFT]:
            self.player.move(keys, self.SCREEN_WIDTH, self.SCREEN_HEIGHT, self.platforms)


        #animationen
        self.player.gravitate(self.gravity)
        self.player.check_on_floor(self.floor)
        self.opponent.move(self.SCREEN_WIDTH)
        self.opponent.check_on_floor(self.floor)

        #zeichnen
        self.draw_door()
        self.player.draw()
        self.opponent.draw()
        self.floor.draw()