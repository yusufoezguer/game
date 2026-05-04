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

    def check_platform_collision(self, platforms):
        for platform in platforms:  #boden wird nicht überprüft
            if self.rect.colliderect(platform.rect):
                #von oben auf die plattform
                if self.velocity_y > 0 and self.rect.bottom >= platform.rect.top:
                    self.rect.y = platform.y - self.rect.height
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

class Floor:
    def __init__(self, image_path, pos, height, width):
        self.image = py.image.load(image_path)
        self.image_size = self.image.get_size()
        self.width = width
        self.height = height
        self.image = py.transform.smoothscale(self.image, (self.width, height))
        self.x = pos[0]
        self.y = pos[1]
        self.rect = py.Rect(self.x, self.y, self.width, self.height)

    def draw(self):
        screen.blit(self.image, self.rect.topleft)

class Platform:
    def __init__(self, pos, width):
        self.x = pos[0]
        self.y = pos[1]
        self.height = 40
        if width == 1:
            self.image_path = "Gamelayout pngs/1_brick.png"
            self.width = 80
            self.image = py.image.load(self.image_path)
            self.image = py.transform.smoothscale(self.image, (self.width, self.height))
            self.rect = py.Rect(self.x, self.y, self.width, self.height)
        elif width == 2:
            self.image_path = "Gamelayout pngs/2_brick.png"
            self.width = 160
            self.image = py.image.load(self.image_path)
            self.image = py.transform.smoothscale(self.image, (self.width, self.height))
            self.rect = py.Rect(self.x, self.y, self.width, self.height)
        elif width == 3:
            self.image_path = "Gamelayout pngs/3_brick.png"
            self.width = 240
            self.image = py.image.load(self.image_path)
            self.image = py.transform.smoothscale(self.image, (self.width, self.height))
            self.rect = py.Rect(self.x, self.y, self.width, self.height)

    def draw(self):
        screen.blit(self.image, self.rect.topleft)




#objekte
player = Player("Gamelayout pngs/Spielfigur v1.1.png", (200, 0), 100, 10)
floor = Floor("Gamelayout pngs/Gamelayout_Level_1_grass.png",(0,570),30,SCREEN_WIDTH)
platform1 = Platform((300, 400), 3)
platforms = [platform1]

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


    player.gravitate(gravity)
    player.check_on_floor(floor)
    player.check_platform_collision(platforms)
    player.draw()
    floor.draw()

#plattformen zeichnen
    for platform in platforms:
        platform.draw()

    #disply refreshen
    py.display.update()

py.quit()