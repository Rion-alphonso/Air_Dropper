import pygame
import random
import os

pygame.mixer.init()

pygame.init()


# Colors
white = (255, 255, 255)
red = (255, 0, 0)
black = (0, 0, 0)

# Creating window
screen_width = 900
screen_height = 650
gameWindow = pygame.display.set_mode((screen_width, screen_height))

#Background Image
bgimg = pygame.image.load("bg.png")
bgimg = pygame.transform.scale(bgimg, (screen_width, screen_height)).convert_alpha()
intro_img = pygame.image.load("intro.jpg")
intro_img = pygame.transform.scale(intro_img, (screen_width, screen_height)).convert_alpha()
outer_img = pygame.image.load("game_over.jpg")
outer_img = pygame.transform.scale(outer_img, (screen_width, screen_height)).convert_alpha()

# Game Title
pygame.display.set_caption("Air Dropper")
pygame.display.update()
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 55)


def text_screen(text, color, x, y):
    screen_text = font.render(text, True, color)
    gameWindow.blit(screen_text, [x,y])


def plot_snake(gameWindow, color, snk_list, snake_size):
    for x,y in snk_list:
        pygame.draw.rect(gameWindow, color, [x, y, snake_size, snake_size])

def welcome():
    exit_game = False
    while not exit_game:
        gameWindow.fill((233,210,229))
        gameWindow.blit(intro_img, (0, 0))
        text_screen("Welcome to Air Dropper", red, 260, 250)
        text_screen("Press Space Bar To Play", red, 232, 300)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_game = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    pygame.mixer.music.load('game_music.mp3')
                    pygame.mixer.music.play()
                    gameloop()

        pygame.display.update()
        clock.tick(60)


# Game Loop
def gameloop():
    # Game specific variables
    exit_game = False
    game_over = False
    catch_x = 420
    catch_y = 620
    gift_x = 320
    gift_y = 420


    
    velocity_x = 0
    velocity_y = 0
    food_vel_x =0
    food_vel_y = 0

    # Check if hiscore file exists
    if(not os.path.exists("hiscore.txt")):
        with open("hiscore.txt", "w") as f:
            f.write("0")

    with open("hiscore.txt", "r") as f:
        hiscore = f.read()

    food_x = random.randint(10, 650)
    food_y = random.randint(60, 62)
    score = 0
    init_velocity = 5
    food_init_velocity = 3
    gift_vel_x = 0
    gift_vel_y = 0
    catcher_x = 60
    catcher_y = 20
    fps = 60
    if score == 50:
        gift_x = random.randint(10, 650)
        gift_y = random.randint(60, 62)

    while not exit_game:
        if game_over:
            with open("hiscore.txt", "w") as f:
                f.write(str(hiscore))
            gameWindow.blit(outer_img, (0, 0))
            text_screen("Press Enter To Continue", white, 380, 490)
            if score == int(hiscore):
                text_screen("amazing you just broke old highscore", white, 200, 20)
            text_screen("Score: " + str(score) + "  Highscore: " + str(hiscore), white, 380, 560)


            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        welcome()

        else:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True
                if event.type == pygame.KEYDOWN:
                    food_vel_x = 0
                    food_vel_y = food_init_velocity
                    gift_vel_x = 0
                    gift_vel_y = food_init_velocity
                    if event.key == pygame.K_RIGHT:
                        velocity_x = init_velocity
                        velocity_y = 0

                    if event.key == pygame.K_LEFT:
                        velocity_x = - init_velocity
                        velocity_y = 0

                    if event.key == pygame.K_UP:
                        velocity_y = 0
                        velocity_x = 0

                    if event.key == pygame.K_DOWN:
                        velocity_y = 0
                        velocity_x = init_velocity

                    if event.key == pygame.K_q:
                        score += 10

            catch_x = catch_x + velocity_x
            catch_y = catch_y + velocity_y
            food_x = food_x + food_vel_x
            food_y = food_y + food_vel_y
            gift_x = gift_x + gift_vel_x
            gift_y = gift_y + gift_vel_y
            if abs(catch_x - food_x)<50 and abs(catch_y - food_y)<25:
                score +=10
                food_x = random.randint(10, 650)
                food_y = random.randint(60, 62)
                if score == 50:
                    gift_x = random.randint(10, 650)
                    gift_y = random.randint(60, 62)

                if score>int(hiscore):
                    hiscore=score
            gift_x = random.randint(10, 650)
            gift_y = random.randint(60, 62)

            if score > 50:
                food_init_velocity = 4
                init_velocity = 6
            elif score > 100:
                food_init_velocity = 5
                init_velocity = init_velocity + 6
            elif score > 150:
                food_init_velocity = 6
                init_velocity = init_velocity + 7
            elif score > 200:
                food_init_velocity = 8
                init_velocity = init_velocity + 8
            elif score > 250:
                food_init_velocity = 10
                init_velocity = init_velocity + 9
            elif score > 300:
                food_init_velocity = 12
                init_velocity = init_velocity + 10

            gameWindow.fill(white)
            gameWindow.blit(bgimg, (0, 0))
            text_screen("Score: " + str(score) + "  Hiscore: "+str(hiscore), red, 5, 5)

            pygame.draw.circle(gameWindow, white, [food_x, food_y] ,15)
            pygame.draw.rect(gameWindow, black, [catch_x, catch_y, catcher_x, catcher_y])
            if score == 50:
                pygame.draw.rect(gameWindow,black,[gift_x, gift_y, 30,30])

        if catch_x < 0 or catch_x > screen_width :
            game_over = True
            pygame.mixer.music.load('intro.mp3')
            pygame.mixer.music.play()

        if food_y > screen_height:
            game_over = True
            pygame.mixer.music.load('intro.mp3')
            pygame.mixer.music.play()

        pygame.display.update()
        clock.tick(fps)

    pygame.quit()
    quit()
welcome()
