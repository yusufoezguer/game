import pygame as py

class Platform:
    def __init__(self, pos, width, screen):
        self.height = 40
        self.screen = screen
        if width == 1:
            self.image_path = "images/1_brick.png"
            self.width = 80
        elif width == 2:
            self.image_path = "images/2_brick.png"
            self.width = 160
        elif width == 3:
            self.image_path = "images/3_brick.png"
            self.width = 240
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
        self.rect = py.Rect(pos[0], pos[1], self.width, self.height)

    def draw(self,offset_x=0, offset_y=0):
        self.screen.blit(self.image, (self.rect.x - offset_x, self.rect.y - offset_y))

