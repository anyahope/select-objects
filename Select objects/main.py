import os
import random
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


def create_animal_actors(extra_actors):
    actors_to_create = [random.choice(mammals)]
    print(actors_to_create)
    for i in range(extra_actors):
        other_animal = random.choice(other_animals)
        actors_to_create.append(other_animal)

    #shuffle actors to create list
    random.shuffle(actors_to_create)
    #scroll through each item of the list actors to create and converting them into an actor
    actors = []
    for each_item in actors_to_create:
        #print(each_item, end=' ')
        actor = Actor(each_item)
        actors.append(actor)
    
    #positioning of actors on equal distance
    num_of_gaps = len(actors) + 1
    gap_size = WIDTH // num_of_gaps #floor division
    for actor in actors:


#call the function
create_animal_actors(2)

pgzrun.go() 
