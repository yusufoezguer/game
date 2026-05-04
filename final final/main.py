import pygame as py
from levels.level1 import Level1
from levels.level2 import Level2


White=(255,255,255)
Red=(255,0,0)
Black=(0,0,0)
Green=(34,110,34)
Brown=(56,40,20)
Blue=(135,206,235)
Yellow=(255,255,0)
Lightbrown=(84,60,30)
Darkblue=(6,2,112)

py.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 1200, 700
screen = py.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

#konstanten
gravity = 0.5
game_over = py.image.load("images/game_over.png")
game_done = py.image.load("images/game_done.png")

#levels
level_before = 0
level = 1  #man fängt bei level 1 an
level1 = Level1(gravity, screen)
level2 = Level2(gravity, screen)

running = True
clock = py.time.Clock()

while running:
    clock.tick(60)
    screen.fill(White)

    #quit
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False
        if event.type == py.KEYDOWN:
            if event.key == py.K_q:
                running = False
            if event.key == py.K_f:
                py.display.toggle_fullscreen()
            if event.key == py.K_SPACE or event.key == py.K_w:
                if level == 1:
                    level1.player.jump()
                if level == 2:
                    level2.player.jump()
            if event.key == py.K_r and level == 0:
                print("restart")
                level1 = Level1(gravity, screen)
                level = 1


    #levels
    if level == 0:
        print("Gameover")
        screen.blit(game_over, (0,0))
    if level == 1:
        level1.draw()
        if level1.player.check_hp():
            level = 0
        if level1.check_level_done():
            player_hp = level1.player.hp  # HP speichern
            level = 2
            level2.player.hp = player_hp
    if level == 2:
        level2.draw()
        if level2.player_fall():
            level2.reset_player_position()
        if level2.player.check_hp():
            level = 0
        elif level2.check_level_done():
            level = 3
            level_before = level1.level
            print("Level 2 done")
    if level == 3:
        print("Game done")
        screen.blit(game_done, (0, 0))

    py.display.update()

py.quit()