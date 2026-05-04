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
        self.speed = 5
        self.velocity_y = 0
        self.rect = py.Rect(self.x, self.y, self.width - (self.height/30), self.height)
        self.jump_height = -jump_height
        self.jump_count = 0
        self.hp = 3
        self.on_ground = False


    def draw(self):
        screen.blit(self.image, self.rect.topleft)

    def move(self, keys, SCREEN_WIDTH, platforms):
        dx = 0  #dx als simulation der nächsten bewegung
        if keys[py.K_a] and self.rect.x > 0:
            dx = - self.speed
        if keys[py.K_d] and self.rect.x < SCREEN_WIDTH - self.width:
            dx = self.speed
        self.rect.x += dx
        for platform in platforms:
            if self.rect.colliderect(platform):
                #zurücksetzen der bewegung bei kollision
                if dx > 0:  #bewegung nach rechts -> linke kante
                    self.rect.right = platform.left
                elif dx < 0:  #bewegung nach links -> rechte kante
                    self.rect.left = platform.right


    def jump(self):
        if self.jump_count == 0:
            self.velocity_y = self.jump_height
            self.rect.y += self.jump_height
            self.jump_count += 1
        elif self.jump_count == 1:
            self.velocity_y = self.jump_height
            self.rect.y += self.jump_height
            self.jump_count += 1

    def check_on_floor(self, boden):
        if self.rect.colliderect(boden) and self.rect.bottom >= boden.rect.top:
            self.rect.y = boden.y - self.rect.height
            self.velocity_y = 0
            self.on_ground = True
            self.jump_count = 0
        else:
            self.on_ground = False

    def check_platform_collision(self, platforms):
        for platform in platforms[1:]:  #boden wird nicht überprüft
            if self.rect.colliderect(platform):
                #von oben auf die plattform
                if self.velocity_y > 0 and self.rect.bottom >= platform.top:
                    self.rect.y = platform.y - self.rect.height
                    self.velocity_y = 0
                    self.on_ground = True
                    self.jump_count = 0

                #von unten an die plattform
                elif self.velocity_y < 0 and self.rect.top <= platform.bottom:
                    self.rect.top = platform.bottom
                    self.velocity_y = 0  #stoppt die bewegung

                #seitliche kollision
                elif self.rect.right > platform.left and self.rect.left < platform.right:
                    if self.rect.left < platform.right and self.rect.right > platform.right:
                        self.rect.left = platform.right  #blockiert bewegung nach links
                    elif self.rect.right > platform.left and self.rect.left < platform.left:
                        self.rect.right = platform.left  #blockiert bewegung nach rechts



    def gravitate(self, gravity):
        if self.on_ground == False:
            self.velocity_y += gravity
            self.rect.y += self.velocity_y


    #def check_hp(self):
        #if self.hp <= 0:
            #self.die

    #def remove_hp(self):
        #self.hp -= 1
        #self.check_hp()

    #def die(self):

class Boden:
    def __init__(self, image_path, pos, height, width):
        self.image = py.image.load(image_path)
        self.image_size = self.image.get_size()
        #self.width = int((height / self.image_size[1]) * self.image_size[0])
        self.width = width
        self.height = height
        self.image = py.transform.smoothscale(self.image, (self.width, height))
        self.x = pos[0]
        self.y = pos[1]
        self.rect = py.Rect(self.x, self.y, self.width, self.height)

    def boden_draw(self):
        screen.blit(self.image, self.rect.topleft)



boden = Boden("Gamelayout pngs/Gamelayout_Level_1_grass.png",(0,570),30,SCREEN_WIDTH)

#objekte
player = Player("Spielfigur v1.1.png", (200, 0), 100, 10)

platforms = [boden,  #erste plattform ist immer der boden
             py.Rect(300, 450, 200, 20),    #erste schwebende plattform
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

#user input mit event handler
        if event.type == py.KEYDOWN:
            if event.key == py.K_SPACE:
                player.jump()


#user input mit key.get_pressed
    keys = py.key.get_pressed()
    if keys[py.K_a] or keys[py.K_d]:
        player.move(keys, SCREEN_WIDTH, platforms)
    on_ground = False

    player.gravitate(gravity)
    player.draw()
    player.check_on_floor(boden)
    player.check_platform_collision(platforms)
    boden.boden_draw()

#plattformen zeichnen
    for platform in platforms[1:]:
        py.draw.rect(screen, (0, 255, 0), platform)
    py.display.update()

py.quit()