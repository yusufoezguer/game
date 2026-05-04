import pygame as py

class Floor:
    def __init__(self, image_path, pos, screen):
        self.image = py.image.load(image_path)
        self.x = pos[0]
        self.y = pos[1] + 100
        self.rect = py.Rect(self.x, self.y, 4000, 943)
        self.screen = screen

    def draw(self, offset_x=0, offset_y=0):
        self.screen.blit(self.image, (self.rect.x - offset_x, self.rect.y - offset_y))