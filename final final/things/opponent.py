import pygame as py
import random

class Opponent:
    def __init__(self, image_path, pos, range, height, screen):
        self.image = py.image.load(image_path)
        self.image_size = self.image.get_size()
        self.width = int((height / self.image_size[1]) * self.image_size[0])
        self.height = height
        self.image = py.transform.smoothscale(self.image, (self.width, height))
        self.x = pos[0]
        self.y = pos[1] - self.height
        self.range1 = range[0]
        self.range2 = range[1]
        self.speed = 3
        self.velocity_x = 0
        self.rect = py.Rect(self.x, self.y, self.width - (self.height / 30), self.height)
        self.direction = 1  #bewegt sich am anfang nach rechts
        self.screen = screen
        self.last_move_time = py.time.get_ticks()


    def draw(self, offset_x=0, offset_y=0):
        self.screen.blit(self.image, (self.rect.x - offset_x, self.rect.y - offset_y))

    def random_move(self):
        self.random_x = random.randint(50, 300)
        self.direction = random.choice([-1, 1])
        self.random_x *= self.direction
        self.start_x = self.x
        if  self.random_x + self.rect.left <= self.range1 or self.random_x + self.rect.right >= self.range2:
            self.random_move()

    def move(self):
        if self.direction == -1:
            self.x += self.speed * self.direction
            self.rect.x = self.x
            if self.rect.left <= self.start_x + self.random_x:
                self.random_move()
        elif self.direction == 1:
            self.x += self.speed * self.direction
            self.rect.x = self.x
            if self.rect.right >= self.start_x + self.random_x:
                self.random_move()


    def check_on_floor(self, floor):
        if self.rect.colliderect(floor) and self.rect.bottom >= floor.rect.top:
            self.rect.y = floor.y - self.rect.height

    def collision_check_player(self, player):
        if self.rect.colliderect(player):

            if player.velocity_y > 0 and player.rect.bottom >= self.rect.top:
                if player.rect.centerx < self.rect.centerx or player.rect.centerx > self.rect.centerx:
                    player.jump_count = 0
                    player.jump()
                    player.remove_hp()
                    print("Jumped on opponent")

            # seitliche collision
            elif self.rect.right > player.rect.left and self.rect.left < player.rect.right and self.rect.top < player.rect.bottom:
                if self.rect.centerx < player.rect.centerx:
                    # Opponent is on the left, push player right
                    overlap = self.rect.right - player.rect.left
                    player.rect.x += overlap
                else:
                    overlap = player.rect.right - self.rect.left
                    player.rect.x -= overlap