import pygame as py
import random

class Opponent:
    def __init__(self, image_path, pos, height, screen):
        self.image = py.image.load(image_path)
        self.image_size = self.image.get_size()
        self.width = int((height / self.image_size[1]) * self.image_size[0])
        self.height = height
        self.image = py.transform.smoothscale(self.image, (self.width, height))
        self.x = pos[0]
        self.y = pos[1]
        self.speed = 3
        self.velocity_x = 0
        self.rect = py.Rect(self.x, self.y, self.width - (self.height / 30), self.height)
        self.hp = 3
        self.direction = 1  #bewegt sich am anfang nach rechts
        self.screen = screen
        self.last_move_time = py.time.get_ticks()

    def draw(self):
        self.screen.blit(self.image, self.rect.topleft)

    def random_move(self, SCREEN_WIDTH):
        self.random_x = random.randint(50, 300)
        self.direction = random.choice([-1, 1])
        self.random_x *= self.direction
        self.start_x = self.x
        print(self.random_x)
        if self.random_x + self.rect.right >= SCREEN_WIDTH or self.random_x + self.rect.left <= 200:
            self.random_move(SCREEN_WIDTH)



    def move(self, SCREEN_WIDTH):
        if self.direction == -1:
            self.x += self.speed * self.direction
            self.rect.x = self.x
            if self.rect.left <= self.start_x + self.random_x:
                self.random_move(SCREEN_WIDTH)
        elif self.direction == 1:
            self.x += self.speed * self.direction
            self.rect.x = self.x
            if self.rect.right >= self.start_x + self.random_x:
                self.random_move(SCREEN_WIDTH)

        #if self.rect.right >= SCREEN_WIDTH or self.x <= 100: #Grenze
        #    self.direction *= -1

    def check_on_floor(self, floor):
        if self.rect.colliderect(floor) and self.rect.bottom >= floor.rect.top:
            self.rect.y = floor.y - self.rect.height

    def collision_check_player(self, player,keys):
        if self.rect.colliderect(player):
            #kollision von oben
            if player.rect.bottom >= self.rect.top:
                player.jump_count = 0
                player.jump()
                player.remove_hp()

            # seitliche kollision
            elif self.rect.right > player.rect.left and self.rect.left < player.rect.right:
                player.remove_hp()
                player.x += 10
            elif self.rect.left < player.rect.right and self.rect.right > player.rect.right:
                player.remove_hp()
                player.x += -10
        if self.rect.colliderect(player) and keys[py.K_LSHIFT]:
            if player.velocity_y < 0 and player.rect.bottom >= self.rect.top:
                self.hp -= 1

    def check_hp(self):
        if self.hp <= 0:
            return self.die == True

    def die(self):
        if self.die == True:
            return "level0"
        else: return None


