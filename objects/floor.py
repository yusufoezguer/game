import pygame as py

class Floor:
    def __init__(self, image_path, pos, height, width, screen):
        self.image = py.image.load(image_path)
        self.image_size = self.image.get_size()
        self.width = width
        self.height = height
        self.image = py.transform.smoothscale(self.image, (self.width, height))
        self.x = pos[0]
        self.y = pos[1]
        self.rect = py.Rect(self.x, self.y, self.width, self.height)
        self.screen = screen

    def draw(self):
        self.screen.blit(self.image, self.rect.topleft)