import pygame
import pygame as py
from things.floor import Floor
from things.platform import Platform
from things.moving_platform import Moving_Platform
from things.player import Player
from levels import level1



White=(255,255,255)
Red=(255,0,0)
Black=(0,0,0)
Green=(34,110,34)
Brown=(56,40,20)
Blue=(135,206,235)
Yellow=(255,255,0)
Lightbrown=(84,60,30)
Darkblue=(6,2,112)

class Level2:
    def __init__(self,gravity,screen):
        self.level = 0
        self.player = Player(["images/character_phase_3.png", "images/character_phase_2.png", "images/character_phase_1.png"],(25, 550),50, 10, screen)
        self.SCREEN_WIDTH, self.SCREEN_HEIGHT = screen.get_size()
        self.screen = screen
        self.gravity = gravity
        self.background = pygame.image.load('images/background_sky2.png')
        self.door_x = 2700
        self.door_y = 30
        self.door_scaler = 30
        self.door = py.image.load("images/door_open.png")
        self.door_size = self.door.get_size()
        self.door_rect = py.Rect(self.door_x + self.door_scaler, self.door_y + self.door_scaler,
                                 self.door_size[0] - self.door_scaler, self.door_size[1] - self.door_scaler)
        self.platforms = [Platform((200,550),5, screen), # Erste Plattform
                        Platform((0,600),4, screen),#start
                        Platform((950,300),4, screen),#Platform 3
                        Platform((1800,450),5,screen),
                        Platform((2000,255),5,screen),
                        Platform((2400,600),4,screen),
                        Platform((2700,650),4,screen),
                        Platform((3000,700),4,screen),
                        Platform((3400,600),4,screen),
                        Platform((3300,450),4,screen),
                        Platform((3200,400),4,screen),
                        Platform((3000,350),4,screen),
                        Platform((2600,300),4,screen),
                        Platform((2700,self.door_rect.bottom),1,screen),


            ]

        self.moving_platforms = [
            Moving_Platform((1050, 200), 5, screen,2,"x",borderx=[1050,1500],bordery=None), Moving_Platform((775,420),5,screen,2,"x",borderx=[400,950],bordery=None)   # Plattform #bewegt sich von seite zu seite
        ]

        self.door_start = py.image.load("images/door_open.png")
        self.door_start_size = self.door_start.get_size()
        self.door_start_height = 60
        self.door_start_width = int((self.door_start_height / self.door_start_size[1]) * self.door_start_size[0])
        self.door_start = py.transform.smoothscale(self.door_start,(self.door_start_width, self.door_start_height))
        self.door_start = pygame.transform.flip(self.door_start, True, False)
        self.hearth_image = py.image.load("images/like.png")
        self.hearth = py.transform.smoothscale(self.hearth_image, (50, 50))


    def player_fall(self):
        if self.player.rect.bottom >= 1200:  # Spieler fällt durch
            print(f"Spieler gefallen! HP vorher: {self.player.hp}")  # Debugging
            self.player.hp -= 1  # Leben abziehen
            print(f"Spieler HP nach remove_hp(): {self.player.hp}")  # Testen, ob HP kleiner wird

            if self.player.hp > 0:  # 🔥 FIX: nur wenn HP > 0
                self.reset_player_position()  # Setzt Spieler zurück
                return False  # Spiel geht weiter
            else:
                return True  # 🔥 Game Over / Neustart


    def reset_player_position(self):
        self.player.rect.topleft = (5, 550)  # ← Startposition für Level 2
        self.player.velocity_y = 0  # optional: keine Rest-Fallbewegung


    def check_level_done(self):
        if self.player.rect.colliderect(self.door_rect):
            return True
        else:
            return False

        # def floor_is_lava(self):
        #   if self.player.rect.colliderect(self.floor.rect):
        #      if self.player.rect.bottom >= self.floor.rect.top:
        #         self.player.rect.topleft = (0,500)


    def draw_door(self, offset_x=0, offset_y=0):
        self.screen.blit(self.door, (self.door_x - offset_x, self.door_y - offset_y))


    def draw(self):
        self.player.update_with_platform()  # Bewegung korrekt anwenden
        camera_x = int(self.player.rect.centerx - self.SCREEN_WIDTH // 2)
        camera_y = int(self.player.rect.centery - self.SCREEN_HEIGHT // 2)
        self.screen.blit(self.background, (-600 - camera_x, -1000 - camera_y))
        self.screen.blit(self.door_start, (6 - camera_x, 550 - camera_y))

        if self.player.hp == 1:
            self.screen.blit(self.hearth, (10, 10))

        if self.player.hp == 2:
            self.screen.blit(self.hearth, (10, 10))
            self.screen.blit(self.hearth, (60, 10))

        if self.player.hp == 3:
            self.screen.blit(self.hearth, (10, 10))
            self.screen.blit(self.hearth, (60, 10))
            self.screen.blit(self.hearth, (110, 10))

        keys = py.key.get_pressed()
        if keys[py.K_a] or keys[py.K_d] or keys[py.K_LSHIFT]:
            self.player.move(keys, 4000, self.platforms)

        # animationen
        self.player.gravitate(self.gravity)
        # self.floor_is_lava()
        # self.player.check_on_floor(self.floor)
        self.player.check_platform_collision(self.platforms, self.moving_platforms)

        # zeichnen
        self.draw_door(camera_x, camera_y)
        self.player.draw(camera_x, camera_y)
        # self.floor.draw(camera_x, camera_y)
        for platform in self.platforms:
            platform.draw(camera_x, camera_y)
        for platform in self.moving_platforms:
            platform.update()
            platform.draw(camera_x, camera_y)



