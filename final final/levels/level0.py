import pygame
import pygame as py
from things.floor import Floor
from things.platform import Platform
from things.moving_platform import Moving_Platform
from things.player import Player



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
    def __init__(self,gravity,floor_height,screen):
        self.level = 0
        self.player = Player("images/player1.png",(600, 630),50, 10,floor_height, screen)
        self.SCREEN_WIDTH, self.SCREEN_HEIGHT = screen.get_size()
        self.screen = screen
        self.gravity = gravity
        self.background = pygame.image.load('images/level0_background.png')
        self.background = py.transform.smoothscale(self.background, (self.SCREEN_WIDTH, self.SCREEN_HEIGHT))
        self.platforms = [Platform((200,550),2, screen), # Erste Plattform

            Platform((500, 80), 1, screen),
                          Platform((0,600),1, screen),]

        self.moving_platforms = [
            Moving_Platform((450, 200), 2.5, screen,4,"x",borderx=None,bordery=None), Moving_Platform((775,420),1.5,screen,5,"y",borderx=None,bordery=None)   # Plattform #bewegt sich von seite zu seite
        ]
        self.floor = Floor("images/floor_grass.png",(0, self.SCREEN_HEIGHT - floor_height), floor_height, self.SCREEN_WIDTH, screen)  # Boden

        self.door_x = 1115
        self.door_y = 51
        self.door_scaler = 30
        self.door = py.image.load("images/door_open.png")
        self.door_size = self.door.get_size()
        self.door_rect = py.Rect(self.door_x + self.door_scaler, self.door_y + self.door_scaler,
                                 self.door_size[0] - self.door_scaler, self.door_size[1] - self.door_scaler)


    def check_level_done(self):
        if self.player.rect.colliderect(self.door_rect):
            return True
        else: return False

    def floor_is_lava(self):
        if self.player.rect.colliderect(self.floor.rect):
            if self.player.rect.bottom >= self.floor.rect.top:
                self.player.rect.topleft = (0,500)

    def draw_door(self):
        self.screen.blit(self.door,(1115,51))

    def draw(self):
        camera_x = self.player.rect.centerx - self.SCREEN_WIDTH // 2
        camera_y = self.player.rect.centery - self.SCREEN_HEIGHT // 2
        self.screen.blit(self.background, (-camera_x, -camera_y))

        keys = py.key.get_pressed()
        if keys[py.K_a] or keys[py.K_d] or keys[py.K_LSHIFT]:
            self.player.move(keys, self.SCREEN_WIDTH, self.SCREEN_HEIGHT, self.platforms)



        if keys[py.K_r]:
            return "switch_to_2"  # oder beliebiges Kommando


        # animationen
        self.player.gravitate(self.gravity)
        self.floor_is_lava()
        self.player.check_on_floor(self.floor)
        self.player.check_platform_collision(self.platforms,self.moving_platforms)

        # zeichnen
        self.draw_door()
        self.player.draw()
        self.floor.draw()
        for platform in self.platforms:
            platform.draw(camera_x, camera_y)
        for platform in self.moving_platforms:
            platform.update()
            platform.draw(camera_x, camera_y)



