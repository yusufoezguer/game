import pygame as py

py.init()


SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = py.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))


class Player:
    def __init__(self, image_path, pos, height, jump_height):
        self.image = py.image.load(image_path)
        self.image_size = self.image.get_size()
        self.width = int((height / self.image_size[1]) * self.image_size[0])
        self.height = height
        self.image = py.transform.smoothscale(self.image, (self.width, height))
        self.x = pos[0]
        self.y = pos[1]
        self.velocity_y = 0
        self.rect = py.Rect(self.x, self.y, self.width, self.height)
        self.jump_height = jump_height
        self.jump_count = 0
        self.hp = 3
        self.on_ground = False

    def draw(self):
        screen.blit(self.image, self.rect.topleft)

    def move(self, keys, SCREEN_WIDTH):
        if keys[py.K_a] and self.rect.x > 0:
            self.rect.move_ip(-5, 0)
        if keys[py.K_d] and self.rect.x < SCREEN_WIDTH - self.width:
            self.rect.move_ip(5, 0)

    def check_on_ground(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform) and self.rect.bottom >= platform.top:
                self.rect.y = platform.y - self.rect.height + 8 # Stoppt den Fall
                self.velocity_y = 0
                self.on_ground = True
                self.jump_count = 0
            else:
                self.on_ground = False

    def gravitate(self, gravitate):
        if self.on_ground == False:
            self.velocity_y += gravity
            self.rect.y += self.velocity_y


#objekte
player = Player("figur.png", (200, 0), 100, 30)

platforms = [py.Rect(0, SCREEN_HEIGHT - 20, SCREEN_WIDTH, 20),
             py.Rect(300, 450, 200, 20),  # Erste Plattform
            py.Rect(550, 350, 150, 20)]

#konstanten
gravity = 0.5


running = True
clock = py.time.Clock()

while running:
    clock.tick(60)
    screen.fill((255, 255, 255))
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False
        if event.type == py.KEYDOWN:
            if event.key == py.K_q:
                running = False

    keys = py.key.get_pressed()
    player.move(keys, SCREEN_WIDTH)
    player.check_on_ground(platforms)
    player.gravitate(gravity)
    player.draw()

#plattformen zeichnen
    for platform in platforms:
        py.draw.rect(screen, (0, 255, 0), platform)
    py.display.update()

py.quit()