import pygame
import random
import math
from pygame import mixer

# Activate pygame or initialize pygame
pygame.init()

# Create the screen
screen = pygame.display.set_mode((800, 600))

# Game title and icon
pygame.display.set_caption("War In Space")
icon = pygame.image.load("fighter-jet.png")
pygame.display.set_icon(icon)

# Background image of the game
background = pygame.image.load("space-background-realistic-starry-night-cosmos-shining-stars-milky-way-stardust-color-galaxy.jpg")

#Resize the image to fit the screen
background = pygame.transform.scale(background, (800, 600))

# add music and sounds
mixer.music.load("background-music-224633.mp3")
mixer.music.set_volume(0.5)
mixer.music.play(-1)

# The Player Variables
img_of_player = pygame.image.load("jet-plane.png")
player_location_x = 368
player_location_y = 536
#This code down changes the position of the players as regards to the x-axis
player_x_change = 0
player_y_change = 0

# Enemy variables
num_enemies = 7
img_of_enemy = pygame.image.load("fighter-jet.png")
enemy_location_x = [random.randint(0, 736) for _ in range(num_enemies)]
enemy_location_y = [random.randint(50, 50) for _ in range(num_enemies)]
#This code down changes the position of the players as regards to the x-axis
enemy_x_change = [0.1] * num_enemies
enemy_y_change = [0.1 ] * num_enemies

# To make the enemy visible
enemy_visible = [True] * num_enemies
# The time the enemy takes to appear after being blasted
enemy_spawned_time = [0] * num_enemies

# Player's Bullet Variables
img_of_bullet = pygame.image.load("bullet (1).png")

bullet_location_x = 0
bullet_location_y = 500
bullet_x_change = 0
bullet_y_change = 2
visible_bullet = False

# Game over variable
game_end = pygame.font.Font("junegull.ttf", 100)

# Score variable
score = 0
# Font size and style
my_font = pygame.font.Font('freesansbold.ttf', 32)
text_x = 10
text_y = 10

# Blast variable
img_of_blast = pygame.image.load("blast.png")
blast_visible = False
blast_timer = 0

def game_over_text():
    final_text = game_end.render("GAME OVER", True, (255, 255, 255))
    screen.blit(final_text, (200,200))
    pygame.display.flip()
    pygame.time.delay(1000)

# show score function
def show_score(x, y):
    text = my_font.render(f"SCORE: {score}", True, (255, 255, 255))
    screen.blit(text, (x, y))


# Player Function
def player(x, y):
    screen.blit(img_of_player, (x, y))

# Enemy Function
def enemy(x, y):
    flipped_enemy = pygame.transform.flip(img_of_enemy, False, True)
    screen.blit(flipped_enemy, (x, y))



# Shoot bullet function
def shoot_bullet(x, y):
    global visible_bullet
    visible_bullet = True
    screen.blit(img_of_bullet, (x + 16, y + 10))

def blast_enemy(x, y):
    screen.blit(img_of_blast, (x, y))

def spawn_enemy():
    return random.randint(0, 800 - random.randint(0, 736)), (random.randint(0, 600)// 2)

# Detect collision function
def is_collision(x_1, y_1, x_2, y_2):
    distance = math.sqrt(math.pow(x_1 - x_2, 2) + math.pow(y_1 - y_2, 2))
    return distance < 27



# Event of the Game
game_running = True
game_over = False
while game_running:
    # Background image
    screen.blit(background, (0, 0))

    # Event Iteration
    for event in pygame.event.get():

        # Closes or Exiting the event(game)
        if event.type == pygame.QUIT:
            game_running = False

            # When the arrow key has been pressed
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_x_change = -1
            elif event.key == pygame.K_RIGHT:
                player_x_change = 1
            elif event.key == pygame.K_UP:
                player_y_change = -1
            elif event.key == pygame.K_DOWN:
                player_y_change = 1
            elif event.key == pygame.K_SPACE:
                # Bullet sound
                #bullet_sound = mixer.Sound("laser-gun-81720.mp3")
                #bullet_sound.set_volume(0.3)
                #bullet_sound.play()
                if not visible_bullet:
                    bullet_location_x = player_location_x + 64 // 2 - 32 // 2
                    bullet_location_y = player_location_y + 64 // 2 - 32 // 2
                    shoot_bullet(bullet_location_x, bullet_location_y)

        # When the arrow key has been released
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                player_x_change = 0
            if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                player_y_change = 0

    # Changing the player's location at the x-axis
    player_location_x += player_x_change

    # Keeping the player inside the screen within the x-axis
    if player_location_x <= 0:
        player_location_x = 0
    elif player_location_x >= 736:
        player_location_x = 736

    # Changing the player's location at the y-axis
    player_location_y += player_y_change

    # Keeping the player inside the screen within the y-axis
    if player_location_y <= 0:
        player_location_y = 0
    if player_location_y >= 536:
        player_location_y = 536


    # Changing the enemy's location at the x-axis
        enemy_location_x += enemy_x_change
    for i in range(num_enemies):
        if enemy_visible[i]:
            enemy_location_x[i] += enemy_x_change[i]
            enemy_location_y[i] += enemy_y_change[i]
            # Keeping the enemy inside the screen within the x-axis

            if enemy_location_x[i] <= 0:
                enemy_x_change[i] = 0.5
                enemy_location_y[i] += 0.01
            elif enemy_location_x[i] >= 736:
                enemy_x_change[i] = -0.5
                enemy_location_y[i] += 0.01

            enemy(enemy_location_x[i], enemy_location_y[i])

            if enemy_location_y[i] > 600:
                game_over_text()
                game_over = True

        collision = is_collision(bullet_location_x, bullet_location_y, enemy_location_x[i], enemy_location_y[i])
        if collision:
            #collision_sound = mixer.Sound("blast.png")
            #collision_sound.play()
            bullet_location_y = 500
            visible_bullet = False
            score += 1
            print(score)
            enemy_location_x[i], enemy_location_y[i] = spawn_enemy()
            enemy_spawned_time[i] = pygame.time.get_ticks()

            # Setting out the blast effect
            blast_visible = True
            blast_position = (enemy_location_x, enemy_location_y)
            blast_timer = pygame.time.get_ticks()
            enemy_location_x[i] = random.randint(0, 736)
            enemy_location_y[i] = random.randint(50, 200)


    # Bullet movement
    if visible_bullet:
        bullet_location_y -= bullet_y_change
        shoot_bullet(bullet_location_x, bullet_location_y)
        if bullet_location_y <= -32:
            bullet_location_y = 500
            visible_bullet = False



    # Draw the blast effect
    if blast_visible:
        blast_enemy(enemy_location_x[i], enemy_location_y[i])

        # Time to hide the blast after a set time
        if pygame.time.get_ticks() - blast_timer > 500:
            blast_visible = False

    # Calling out the player function
    player(player_location_x, player_location_y)
    # Call out the player
    show_score(text_x, text_y)

    # It updates the game event
    pygame.display.update()



