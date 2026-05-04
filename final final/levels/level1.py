import pygame as py
from things.player import Player
from things.floor import Floor
from things.platform import Platform
from things.moving_platform import Moving_Platform
from things.opponent import Opponent



class Level1:
    def __init__(self, gravity, screen):
        self.level = 1
        self.screen = screen
        self.SCREEN_WIDTH, self.SCREEN_HEIGHT = screen.get_size()

        #konstanten
        self.gravity = gravity
        self.background = py.image.load("images/background_sky.png")

        #objekte
        self.player = Player(["images/character_phase_3.png", "images/character_phase_2.png", "images/character_phase_1.png"], (0, 400), 50, 10, screen)
        self.floor = Floor("images/floor.png", (-600, self.SCREEN_HEIGHT), screen)

        #plattformen
        self.platform1 = Platform((150, 610), 2, screen)
        self.platform2 = Platform((400, 420), 1, screen)
        self.platform3 = Platform((800, 450), 1, screen)
        self.platform4 = Platform((1040, 450), 2, screen)
        self.platform5 = Platform((1400, 550), 3, screen)
        self.platform6 = Platform((1640, 550), 3, screen)
        self.platform7 = Platform((1880, 550), 2, screen)
        self.platform8 = Platform((2200, 390), 2, screen)
        self.platform9 = Platform((2500, 290), 2, screen)
        self.platform10 = Platform((2807, 149), 3, screen)





        self.platforms = [self.platform1, self.platform2, self.platform3, self.platform4,self.platform5,self.platform6
                          ,self.platform7,self.platform8,self.platform9,self.platform10]

        self.moving_platforms = []

        #gegner
        self.opponent1 = Opponent("images/crab.png", (500, 800), (100, 1000), 100, self.screen)
        self.opponent2 = Opponent("images/crab.png", (1500, 800), (1400, 2300), 100, self.screen)
        self.opponent3 = Opponent("images/crab.png", (1500, 550), (1400, 2500), 100, self.screen)
        self.opponent4 = Opponent("images/crab.png", (1000, 800), (900, 2000), 100, self.screen)




        self.opponents = [self.opponent1,self.opponent2,self.opponent3,self.opponent4]
        for opponent in self.opponents:
            opponent.random_move()

        self.door_x = 2962
        self.door_y = 50
        self.door_scaler = 30
        self.door = py.image.load("images/door_open.png")
        self.door_size = self.door.get_size()
        self.door_rect = py.Rect(self.door_x + self.door_scaler, self.door_y + self.door_scaler, self.door_size[0] - self.door_scaler, self.door_size[1] - self.door_scaler)

        self.hearth_image = py.image.load("images/like.png")
        self.hearth = py.transform.smoothscale(self.hearth_image, (50,50))


    def check_level_done(self):
        if self.player.rect.colliderect(self.door_rect):
            return True
        else:
            return False

    def draw_door(self, offset_x=0, offset_y=0):
        self.screen.blit(self.door, (self.door_x - offset_x, self.door_y - offset_y))

    def draw(self):
        camera_x = self.player.rect.centerx - self.SCREEN_WIDTH // 2
        camera_y = self.player.rect.centery - self.SCREEN_HEIGHT // 2
        self.screen.blit(self.background, (-600 -camera_x, -1000 -camera_y))



        keys = py.key.get_pressed()
        if keys[py.K_a] or keys[py.K_d] or keys[py.K_LSHIFT]:
            self.player.move(keys, 3000, self.platforms)

        #animationen
        self.player.gravitate(self.gravity)
        self.player.check_on_floor(self.floor)
        self.player.check_platform_collision(self.platforms, self.moving_platforms)
        for opponent in self.opponents:
            opponent.move()
            opponent.check_on_floor(self.floor)
            opponent.collision_check_player(self.player)

        #zeichnen
        self.draw_door(camera_x,camera_y)
        self.player.draw(camera_x, camera_y)

        for opponent in self.opponents:
            opponent.draw(camera_x, camera_y)
        self.floor.draw(camera_x, camera_y)
        for platform in self.platforms:
            platform.draw(camera_x, camera_y)


        if self.player.hp == 1:
            self.screen.blit(self.hearth,(10,10))

        if self.player.hp == 2:
            self.screen.blit(self.hearth,(10,10))
            self.screen.blit(self.hearth,(60,10))

        if self.player.hp == 3:
            self.screen.blit(self.hearth,(10,10))
            self.screen.blit(self.hearth,(60,10))
            self.screen.blit(self.hearth,(110,10))