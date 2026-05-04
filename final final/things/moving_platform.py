import pygame as py

class Moving_Platform:
    def __init__(self, pos, width, screen, speed,moving = "x",borderx=None,bordery=None):
        self.x = pos[0]
        self.y = pos[1]
        self.height = 40
        self.screen = screen
        self.speed = speed
        self.direction = 1 # nach rechts
        if width == 1:
            self.image_path = "images/1_brick.png"
            self.width = 80
        elif width == 2:
            self.image_path = "images/2_brick.png"
            self.width = 160
        elif width == 3:
            self.image_path = "images/3_brick.png"
            self.width = 240
        elif width == 1.5:
            self.image_path = "images/1_brick.png"
            self.width = 40
        elif width == 2.5:
            self.image_path = "images/2_brick.png"
            self.width = 80
        elif width == 3.5:
            self.image_path = "images/3_brick.png"
            self.width = 120
        elif width == 4:
            self.image_path = "images/wolke.png"
            self.width = 80
        elif width == 5:
            self.image_path = "images/wolke.png"
            self.width = 160
        elif width == 6:
            self.image_path = "images/wolke.png"
            self.width = 240
        self.image = py.image.load(self.image_path)
        self.image = py.transform.smoothscale(self.image, (self.width, self.height))
        self.rect = py.Rect(self.x, self.y, self.width, self.height)
        self.moving = moving
        self.collided = False
        self.countx = 0
        self.dx = 0
        self.dy = 0
        self.borderx = borderx if borderx is not None else [0,self.screen.get_width()]
        self.bordery = bordery if bordery is not None else [0,self.screen.get_height()]







    def update(self):
        if self.moving == "x":
            self.dx = self.speed * self.direction
            self.x += self.dx
        if self.moving == "y":
            self.dy = self.speed * self.direction
            self.y += self.dy
        if self.rect.right > self.borderx[1] or self.rect.bottom > self.bordery[1]:
            if self.countx % 2 == 0:
                self.direction = -1
                self.countx += 1
        elif self.rect.left < self.borderx[0] or self.rect.top < self.bordery[0]:
            if self.countx % 2!=0:
                self.direction = 1
                self.countx += 1




        self.rect.topleft = (self.x, self.y)

    def draw(self, offset_x=0, offset_y=0):
        self.screen.blit(self.image, (self.rect.x - offset_x, self.rect.y - offset_y))
