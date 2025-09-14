import pygame
pygame.init()
from random import randint
pygame.mixer.init()

bgimg = pygame.image.load("img.jpg")
bgimg = pygame.transform.scale(bgimg,(750,600))


# Picking colors for our game
white = 255, 255, 255
black = 0 , 0, 0
red = 255, 0, 0
yellow = 92, 189, 6


screen_size = pygame.display.set_mode((750,600))
pygame.display.set_caption("Snack Fanzine")
pygame.display.update()
clock = pygame.time.Clock()


def plot_snake(screen_size, color, snk_list, snake_size):
    for x,y in snk_list:
        pygame.draw.rect(screen_size, color, [x, y, snake_size, snake_size])

font = pygame.font.SysFont(None, 55)

def score_screen(text,color,x,y):
    screen_text = font.render(text,True,color)
    screen_size.blit(screen_text,(x,y))

rand_color = randint(0,255), randint(0,255), randint(0,255)
def welcome():
    exit_game = False
    while not exit_game:
        screen_size.fill((rand_color))
        score_screen("Welcome to Snack Fanzine!",white,130,240)
        score_screen("Press Enter to Continue!",white, 155, 300)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_game = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    pygame.mixer.music.load('back.mp3')
                    pygame.mixer.music.play()
                    gameloop()
        pygame.display.update()
        clock.tick(60)
def gameloop():
    # Game specific variables
    exit_game = False
    game_over = False
    snake_x = 100
    snake_y = 100
    velocity_x = 0
    velocity_y = 0
    snake_size = 15
    food_size = 13
    fps = 40
    init_velocity = 8
    food_x = randint(20, 700 // 2)
    food_y = randint(20, 600 // 2)
    snk_list = []
    snk_length = 1

    with open("hiscore.txt") as f:
        hiscore = f.read()

    score = 0
    while not exit_game:
        if game_over:
            if score >= int(hiscore):
                with open("hiscore.txt", "w") as f:
                    f.write(str(score))
            # screen_size.fill(black)
            score_screen("Game Over! Press Space to Continue",white,50,250)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        gameloop()
        else:
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    exit_game = True
                if event.type==pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        velocity_x = init_velocity
                        velocity_y = 0

                    if event.key == pygame.K_LEFT:
                        velocity_x = -init_velocity
                        velocity_y = 0

                    if event.key == pygame.K_DOWN:
                        velocity_y = init_velocity
                        velocity_x = 0

                    if event.key == pygame.K_UP:
                        velocity_y = -init_velocity
                        velocity_x = 0

                    if event.key == pygame.K_q:
                        exit_game = True

                    if event.key == pygame.K_5:
                        score += 20

                    if event.key == pygame.K_s:
                        init_velocity += 3

                    if event.key == pygame.K_w:
                        init_velocity -= 3

            if abs(snake_x - food_x)< 11 and abs(snake_y - food_y)<11:
                score += 10
                food_x = randint(20, 700 //2)
                food_y = randint(20, 600 // 2)
                snk_length += 3

                if score> int(hiscore):
                    hiscore = score

            if snake_x > 700 or snake_x < 0 or snake_y > 600 or snake_y < 0:
                game_over = True

            #Creating head for our snack
            screen_size.fill(yellow)
            screen_size.blit(bgimg,(0,0))
            score_screen("Score: " + str(score) + "    Hiscore: " + str(hiscore),yellow, 5, 5)
            score_screen("M Ahmad",yellow, 525, 0)
            pygame.draw.rect(screen_size,white,[snake_x,snake_y,snake_size,snake_size])
            pygame.draw.rect(screen_size, white, [food_x, food_y, food_size, food_size])
            pygame.display.update()

            head = [snake_x, snake_y]
            snk_list.append(head)

            if len(snk_list) > snk_length:
                del snk_list[0]

            if head in snk_list[:-1]:
                game_over = True


            snake_x += velocity_x
            snake_y += velocity_y
            plot_snake(screen_size,yellow,snk_list,snake_size)
        pygame.display.update()
        clock.tick(fps)


    
    
    
    pygame.quit()
    quit()

welcome()