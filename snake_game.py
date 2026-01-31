import pygame
from pygame import *
import time
import random

# Initialize the game
pygame.init()

#create screen of the game
screen = pygame.display.set_mode((640, 480))

# Game title and icon
pygame.display.set_caption("Snake Game")
icon = pygame.image.load("snake_18829043.png")
pygame.display.set_icon(icon)

# Size of screen
width = 640
height = 480

# Background image of the game
background = pygame.image.load("mushroom-9932291_1280.jpg")
background = pygame.transform.scale(background, (640, 480))

#Snake Variables
snake = pygame.image.load("black-circle.png")
#Snake direction
length = 4
# Snake position
snake_lo_x = 320
snake_lo_y = 240
location_x = 0
location_y = 0
snake_block = 16
#snake speed
snake_speed = 0.1

# Game over variable
game_end = pygame.font.Font("junegull.ttf", 100)

# Score variable
score = 0
# Font size and style
my_font = pygame.font.Font('freesansbold.ttf', 32)
text_x = 10
text_y = 10

# add music and sounds
mixer.music.load("background-music-224633.mp3")
mixer.music.set_volume(0.3)
mixer.music.play(-1)


# drawing the player in four segments
player_body = []
for i in range(length):
    snake_x = snake_lo_x - i * 16
    snake_y = snake_lo_y
    player_body.append((snake_x, snake_y))

#food variables
food = pygame.image.load("circle.png")
# food location
food_lo_x = random.randrange(0, 620 - snake_block, snake_block)
food_lo_y = random.randrange(0, 450 - snake_block, snake_block)

def game_over_text():
    final_text = game_end.render("GAME OVER", True, (255, 255, 255))
    screen.blit(final_text, (640 // 7, 480// 3))
    pygame.display.flip()
    time.sleep(2)

# show score function
def show_score(x, y):
    text = my_font.render(f"SCORE: {score}", True, (255, 255, 255))
    screen.blit(text, (x, y))


def snake_presence(body):
    for x, y in body:
        screen.blit(snake, (x, y))

def snake_food(food_x, food_y):
    screen.blit(food, (food_x, food_y))

#  Function to keep the player inside the screen
def generation_food_position():
    while True:
        food_lo_x = random.randrange(0, 620 - snake_block, snake_block)
        food_lo_y = random.randrange(0, 450 - snake_block, snake_block)
        if (food_lo_x, food_lo_y) not in player_body:
            return food_lo_x, food_lo_y

#Activation of game
activation = True
while activation:
    #Load the background image
    screen.blit(background, (0, 0))



    # Event iteration
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            activation = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                location_x = 0
                location_y = - snake_block
            if event.key == pygame.K_DOWN:
                location_x = 0
                location_y = snake_block

            if event.key == pygame.K_LEFT:
                location_x = - snake_block
                location_y = 0

            if event.key == pygame.K_RIGHT:
                location_x = snake_block
                location_y = 0

    # Updating the snake's head position
    head_x, head_y = player_body[0]
    new_head = (head_x + location_x, head_y + location_y)

    if new_head[0] < 0 or new_head[0] >= 640 or new_head[1] < 0 or new_head[1] >= 480:
        game_over_text()
        activation = False

    # Checking collisions between head and food
    if new_head[0] == food_lo_x and new_head[1] == food_lo_y:
        length += 1
        score += 1
        food_lo_x, food_lo_y = generation_food_position()
        snake_speed -= 0.003


    #Replacing the head with another head
    player_body.insert(0, new_head)
    if len(player_body) > length:
        player_body.pop()


    snake_presence(player_body)
    snake_food(food_lo_x, food_lo_y)
    show_score(text_x, text_y)
    pygame.display.update()
    time.sleep(snake_speed)
