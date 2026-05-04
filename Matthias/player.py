import pygame as py


class Player:
    def __init__(self, image_path, pos, height, jump_height, screen):
        self.image = py.image.load(image_path)
        self.image_size = self.image.get_size()
        self.width = int((height / self.image_size[1]) * self.image_size[0])
        self.height = height
        self.image = py.transform.smoothscale(self.image, (self.width, height))
        self.x = pos[0]
        self.y = pos[1]
        self.speed = 5
        self.velocity_y = 0
        self.rect = py.Rect(self.x, self.y, self.width - (self.height/30), self.height)
        self.jump_height = -jump_height
        self.jump_count = 0
        self.hp = 3
        self.on_ground = False
        self.screen = screen
        self.drop = 20


    def draw(self, offset_x=0, offset_y=0):
        self.screen.blit(self.image, (self.rect.x - offset_x, self.rect.y - offset_y))

    def move(self, keys, SCREEN_WIDTH, SCREEN_HEIGHT, platforms):
        dx = 0  #dx als simulation der nächsten bewegung
        if keys[py.K_a] and self.rect.x > 0:
            dx = - self.speed
        if keys[py.K_d] and self.rect.x < 3000 - self.width:
            dx = self.speed
        self.rect.x += dx
        for platform in platforms:
            if self.rect.colliderect(platform):
                #zurücksetzen der bewegung bei kollision
                if dx > 0:  #bewegung nach rechts -> linke kante
                    self.rect.right = platform.rect.left
                elif dx < 0:  #bewegung nach links -> rechte kante
                    self.rect.left = platform.rect.right

    def jump(self):
        if self.jump_count == 0:
            self.velocity_y = self.jump_height
            self.rect.y += self.jump_height
            self.jump_count += 1
        elif self.jump_count == 1:
            self.velocity_y = self.jump_height
            self.rect.y += self.jump_height
            self.jump_count += 1

    def check_on_floor(self, floor):
        if self.rect.colliderect(floor) and self.rect.bottom >= floor.rect.top:
            self.rect.y = floor.y - self.rect.height
            self.velocity_y = 0
            self.on_ground = True
            self.jump_count = 0
        else:
            self.on_ground = False

    def check_platform_collision(self, platforms,moving_platforms):
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                #von oben auf die plattform
                if self.velocity_y > 0 and self.rect.bottom >= platform.rect.top:
                    self.rect.y = platform.rect.y - self.rect.height
                    self.velocity_y = 0
                    self.on_ground = True
                    self.jump_count = 0

                #von unten an die plattform
                elif self.velocity_y < 0 and self.rect.top <= platform.rect.bottom:
                    self.rect.top = platform.rect.bottom
                    self.velocity_y = 0  #stoppt die bewegung

                #seitliche kollision
                elif self.rect.right > platform.rect.left and self.rect.left < platform.rect.right:
                    if self.rect.left < platform.rect.right and self.rect.right > platform.rect.right:
                        self.rect.left = platform.rect.right  #blockiert bewegung nach links
                    elif self.rect.right > platform.rect.left and self.rect.left < platform.rect.left:
                        self.rect.right = platform.rect.left  #blockiert bewegung nach rechts



        for moving_platform in moving_platforms:
            if self.rect.colliderect(moving_platform.rect):
                for moving_platform in moving_platforms:
                    if (
                            self.velocity_y > 0 and
                            self.rect.bottom <= moving_platform.rect.top + 10 and
                            self.rect.bottom + self.velocity_y >= moving_platform.rect.top and
                            self.rect.right > moving_platform.rect.left and
                            self.rect.left < moving_platform.rect.right
                    ):
                        # Von oben auf die Plattform landen
                        self.rect.y = moving_platform.rect.top - self.rect.height
                        self.velocity_y = 0
                        self.on_ground = True
                        self.jump_count = 0

                        self.rect.x += moving_platform.dx
                        self.rect.y += moving_platform.dy

                    elif (
                            self.velocity_y < 0 and
                            self.rect.top <= moving_platform.rect.bottom and
                            self.rect.bottom > moving_platform.rect.top and
                            self.rect.right > moving_platform.rect.left and
                            self.rect.left < moving_platform.rect.right
                    ):
                        # Von unten gegen die Plattform springen
                        self.rect.top = moving_platform.rect.bottom
                        self.velocity_y = 0

                    elif (
                            self.rect.right > moving_platform.rect.left and
                            self.rect.left < moving_platform.rect.right and
                            self.rect.bottom > moving_platform.rect.top and
                            self.rect.top < moving_platform.rect.bottom
                    ):
                        # Seitliche Kollision
                        if self.rect.left < moving_platform.rect.right and self.rect.right > moving_platform.rect.right:
                            self.rect.left = moving_platform.rect.right  # Blockiert Bewegung nach links
                        elif self.rect.right > moving_platform.rect.left and self.rect.left < moving_platform.rect.left:
                            self.rect.right = moving_platform.rect.left  # Blockiert Bewegung nach rechts





    def gravitate(self, gravity):
        if self.on_ground == False:
            self.velocity_y += gravity
            self.rect.y += self.velocity_y


    def check_hp(self):
        if self.hp <= 0:
            return True

    def remove_hp(self):
        self.hp -= 1
        self.check_hp()
        print(self.hp)
