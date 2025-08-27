import pygame
import random

pygame.init()



# Konstanter
WIDTH, HEIGHT = 800, 600  # Spillvinduets opprinnelige størrelse
WINDOW_WIDTH = WIDTH + 200  # Økt vindusstørrelse for å vise abilities, max 200 piksler ekstra
WINDOW_HEIGHT = HEIGHT + 100  # Økt høyde for å plassere score øverst, max 100 ekstra
FPS = 60  # Oppdateringsfrekvens
SPEED = 5  # Hastighet for paddles

trigger = True

# Ballhastighet (tilfeldig generert)
BALL_SPEED_X = random.uniform(-4, 4)
BALL_SPEED_Y = random.randint(-2, 2)

while BALL_SPEED_Y < 2 and BALL_SPEED_Y > -2:
    BALL_SPEED_Y = random.randint(-2, 2)

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))  # Økt høyde på vinduet
pygame.display.set_caption("WONG")
clock = pygame.time.Clock()

# Midtstill gameplayet
GAMEPLAY_X = (WINDOW_WIDTH - WIDTH) // 2  # Midtstilling i bredden
GAMEPLAY_Y = (WINDOW_HEIGHT - HEIGHT) // 2  # Midtstilling i høyden

# Score og farger
left_score = 0
right_score = 0
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
font = pygame.font.Font(None, 74)

# Ability variabler
slow_motion = False
slow_timer = 0
slow_cooldown_left = 600  # 10 sekunder
slow_cooldown_right = 600
slow_pressed_left = False
slow_pressed_right = False


# Paddle-innstillinger
paddle_margin = 20
paddle_width = 20
paddle_height = 150

# Paddle-posisjoner
leftx = GAMEPLAY_X
lefty = GAMEPLAY_Y + HEIGHT // 3
rightx = GAMEPLAY_X + WIDTH - paddle_width
righty = GAMEPLAY_Y + HEIGHT // 3

left_paddle = pygame.Rect(leftx + paddle_margin, lefty, paddle_width, paddle_height)
right_paddle = pygame.Rect(rightx - paddle_margin, righty, paddle_width, paddle_height)

# Ballen
ball_radius = 20
ball_texture = pygame.image.load('ball_texture.png').convert_alpha()
ball_texture = pygame.transform.scale(ball_texture, (ball_radius * 2, ball_radius * 2))
ball_rect = ball_texture.get_rect(center=(GAMEPLAY_X + WIDTH // 2, GAMEPLAY_Y + HEIGHT // 2))

ball_speed_x = BALL_SPEED_X
ball_speed_y = BALL_SPEED_Y

ball_angle = 0  # Rotasjonsvinkel

# Spill-tilstander
keys_pressed = {pygame.K_w: False, pygame.K_s: False, pygame.K_UP: False, pygame.K_DOWN: False}
score = 0
bot_left = False
bot_right = False

left_paddle_last_move = 0
right_paddle_last_move = 0

standby = True
running = False
retry = True

# Håndterer hendelser
while standby:
    while running:
        if retry:
            slow_cooldown_left = 600
            slow_cooldown_right = 600
            score = 0
            keys_pressed = {pygame.K_w: False, pygame.K_s: False, pygame.K_UP: False, pygame.K_DOWN: False}
            lefty = GAMEPLAY_Y + HEIGHT / 3
            righty = GAMEPLAY_Y + HEIGHT / 3
            BALL_SPEED_X = random.uniform(-2, 2)
            while -0.9 < BALL_SPEED_X < 0.9:
                BALL_SPEED_X = random.uniform(-2, 2)

            ball_speed_y = BALL_SPEED_Y
            ball_speed_x = BALL_SPEED_X
            ball_x, ball_y = GAMEPLAY_X + WIDTH // 2, GAMEPLAY_Y + HEIGHT // 2
            retry = False

        
        if not slow_motion:
            n = True
            if trigger:
                print("OFF")
                trigger = False
            
        if slow_motion:
            
            clock.tick(FPS // 2)

            if trigger == False:
                print("-------------------")
                print("SLOW")
                print("-------------------")
                trigger = True
            
            if n:
                temp_speed = SPEED
                SPEED *= 2
                n = False

            if slow_timer > 0:
                slow_timer -= 1
            else:
                slow_motion = False
                n = True
                SPEED = temp_speed

        else:
            clock.tick(FPS)

        if slow_cooldown_left > 0:
            slow_cooldown_left -= 1
        if slow_cooldown_right > 0:
            slow_cooldown_right -= 1

        # Håndterer hendelser (tastatur og avslutning)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_f:
                    bot_left = not bot_left
                if event.key == pygame.K_j:
                    bot_right = not bot_right
                if event.key in keys_pressed:
                    keys_pressed[event.key] = True

                if event.key == pygame.K_e:
                    slow_pressed_left = True
                if event.key == pygame.K_i:
                    slow_pressed_right = True

                if slow_pressed_left and slow_cooldown_left == 0:
                    slow_motion = True
                    slow_timer = 90  # 1.5 sekunder i FPS
                    slow_cooldown_left = 600

                if slow_pressed_right and slow_cooldown_right == 0:
                    slow_motion = True
                    slow_timer = 90
                    slow_cooldown_right = 600

            elif event.type == pygame.KEYUP:
                if event.key in keys_pressed:
                    keys_pressed[event.key] = False
                if event.key == pygame.K_e:
                    slow_pressed_left = False
                if event.key == pygame.K_o:
                    slow_pressed_right = False


        # Spill score
        if ball_x - GAMEPLAY_X < 0:  # Høyre spiller får poeng
            right_score += 1
            retry = True
            running = False
            standby = True

        if ball_x - GAMEPLAY_X > WIDTH:  # Venstre spiller får poeng
            left_score += 1
            retry = True
            running = False
            standby = True

        


        # AI-bevegelse for paddles
        if bot_left:
            left_paddle_last_move = 0
            lefty = ball_y - paddle_height / 2
        if bot_right:
            right_paddle_last_move = 0
            righty = ball_y - paddle_height / 2

       
        # Spillernes paddle-bevegelse
        if keys_pressed[pygame.K_w] and lefty > GAMEPLAY_Y:
            lefty -= SPEED
            left_paddle_last_move = -1
        elif keys_pressed[pygame.K_s] and lefty < GAMEPLAY_Y + HEIGHT - paddle_height:
            lefty += SPEED
            left_paddle_last_move = 1
        else:
            left_paddle_last_move = 0

        if keys_pressed[pygame.K_UP] and righty > GAMEPLAY_Y:
            righty -= SPEED
            right_paddle_last_move = -1
        elif keys_pressed[pygame.K_DOWN] and righty < GAMEPLAY_Y + HEIGHT - paddle_height:
            righty += SPEED
            right_paddle_last_move = 1
        else:
            left_paddle_last_move

        # Oppdaterer ballens posisjon
        ball_x += ball_speed_x
        ball_y += ball_speed_y

        # Ballen spretter fra toppen og bunnen
        if ball_y - ball_radius <= GAMEPLAY_Y or ball_y + ball_radius >= GAMEPLAY_Y + HEIGHT:
            ball_speed_y *= -1


        # Kollisjon med paddles
        if left_paddle.collidepoint(ball_x - ball_radius, ball_y):
            if ball_speed_x > -10:
                ball_speed_x *= -1.15
            else:
                ball_speed_x = 10
            ball_speed_y += left_paddle_last_move * 2

        if right_paddle.collidepoint(ball_x + ball_radius, ball_y):
            if ball_speed_x < 10:
                ball_speed_x *= -1.15
            else:
                ball_speed_x = -10
            ball_speed_y += right_paddle_last_move * 2

        # Roter ballen basert på Y-hastighet
        ball_angle += ball_speed_y * 2

        # Tegner spillobjekter
        screen.fill(WHITE)
        left_paddle = pygame.Rect(leftx + paddle_margin, lefty, paddle_width, paddle_height)
        right_paddle = pygame.Rect(rightx - paddle_margin, righty, paddle_width, paddle_height)

        pygame.draw.rect(screen, BLACK, left_paddle)
        pygame.draw.rect(screen, BLACK, right_paddle)
        
        rotated_ball = pygame.transform.rotate(ball_texture, ball_angle)
        ball_rect = rotated_ball.get_rect(center=(ball_x, ball_y))
        screen.blit(rotated_ball, ball_rect)

        # Tegn abilities-status
        font_small = pygame.font.Font(None, 36)
        ability_text1 = font_small.render(f"E: {'OK' if slow_cooldown_left == 0 else 'NO'}", True, BLACK)
        ability_text2 = font_small.render(f"I: {'OK' if slow_cooldown_right == 0 else 'NO'}", True, BLACK)

        ability_text3 = font_small.render("Slow:", True, BLACK)

        screen.blit(ability_text3, (10, GAMEPLAY_X + HEIGHT // 3 - 70))
        screen.blit(ability_text3, (WIDTH + 118, GAMEPLAY_X + HEIGHT // 3 - 70))

        screen.blit(ability_text1, (10, GAMEPLAY_Y + HEIGHT // 3 + 20))
        screen.blit(ability_text2, (GAMEPLAY_X + WIDTH + 20, GAMEPLAY_Y + HEIGHT // 3 + 20))


        # Tegn score igjen, så den alltid vises
        score_text = font.render(f"{left_score} - {right_score}", True, BLACK)
        score_text_x = GAMEPLAY_X + WIDTH // 2 - score_text.get_width() // 2
        score_text_y = GAMEPLAY_Y - 50
        screen.blit(score_text, (score_text_x, score_text_y))


        pygame.draw.rect(screen, BLACK, (GAMEPLAY_X, GAMEPLAY_Y, WIDTH, HEIGHT), 5)
        pygame.display.flip()

        
    screen.fill(WHITE)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            standby = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            standby = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            retry = True
            running = True


    # Tegn paddles
    left_paddle = pygame.Rect(leftx + paddle_margin, lefty, paddle_width, paddle_height)
    right_paddle = pygame.Rect(rightx - paddle_margin, righty, paddle_width, paddle_height)
    
    pygame.draw.rect(screen, BLACK, left_paddle)
    pygame.draw.rect(screen, BLACK, right_paddle)


    # Tegn abilities-status
    font_small = pygame.font.Font(None, 36)

    ability_text1 = font_small.render(f"E: {'OK' if slow_cooldown_left == 0 else 'NO'}", True, BLACK)
    ability_text2 = font_small.render(f"I: {'OK' if slow_cooldown_right == 0 else 'NO'}", True, BLACK)

    ability_text3 = font_small.render("Slow:", True, BLACK)

    screen.blit(ability_text3, (10, GAMEPLAY_X + HEIGHT // 3 - 70))
    screen.blit(ability_text3, (WIDTH + 118, GAMEPLAY_X + HEIGHT // 3 - 70))

    screen.blit(ability_text1, (10, GAMEPLAY_Y + HEIGHT // 3 + 20))
    screen.blit(ability_text2, (GAMEPLAY_X + WIDTH + 20, GAMEPLAY_Y + HEIGHT // 3 + 20))

    # Tegn ballen
    rotated_ball = pygame.transform.rotate(ball_texture, ball_angle)
    ball_rect = rotated_ball.get_rect(center=(GAMEPLAY_X + WIDTH // 2, GAMEPLAY_Y + HEIGHT // 2))
    screen.blit(rotated_ball, ball_rect)


    # Tegn spillebrettet
    pygame.draw.rect(screen, BLACK, (GAMEPLAY_X, GAMEPLAY_Y, WIDTH, HEIGHT), 5)

    # Tegn score øverst på skjermen
    score_text = font.render(f"{left_score} - {right_score}", True, BLACK)
    score_text_x = GAMEPLAY_X + WIDTH // 2 - score_text.get_width() // 2
    score_text_y = GAMEPLAY_Y - 50  # Plasser over spillområdet
    screen.blit(score_text, (score_text_x, score_text_y))
    pygame.display.flip()

pygame.quit()
