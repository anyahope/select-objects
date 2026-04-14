import os
os.environ['SDL_VIDEO_WINDOW_POS']=f'{100}, {100}'

import pgzrun

WIDTH = 1000
HEIGHT = 800

final_level = 8
current_level = 1
game_speed = 6
game_over = False
game_complete = True
mammals = ['cat', 'kangaroo', 'narwhal', 'platypus', 'whale']
other_animals = ['frog', 'kiwi', 'lizard', 'penguin', 'snake']

animals = []
animations = []


def draw():
    screen.blit('background', (0, 0))
    if game_over == True:
        screen.draw.text("Game over, you lose", center = (WIDTH//2, HEIGHT//2), fontsize = 100) #//--> floor division, round to floor whole number
    elif game_complete == True:
        screen.draw.text("Game complete, you win!", center = (WIDTH//2, HEIGHT//2), fontsize = 100 )
    else:
        for animal in animals:
            animal.draw()
pgzrun.go()