import pygame
import random

def ballanim():

        global ball_speedx, ball_speedy
        ball.x += ball_speedx
        ball.y += ball_speedy 

        if ball.top <= 0 or ball.bottom >= sheight:
            ball_speedy *= -1
        if ball.left <= 0 or ball.right >= swidth:
            ball_restart()

        if ball.colliderect(player) or ball.colliderect(opponent):
            ball_speedx *= -1

def playeranim():
        player.y += player_speed

        if player.top <= 0:
            player.top = 0
        if player.bottom >= sheight:
            player.bottom = sheight

def opponentanim():

        if opponent.top < ball.y:
            opponent.top += opponent_speed
        if opponent.bottom > ball.y:
            opponent.bottom -= opponent_speed

        if opponent.top <= 0:
            opponent.top = 0
        if opponent.bottom >= sheight:
            opponent.bottom = sheight

def ball_restart():
    global ball_speedx, ball_speedy
    ball.center = (swidth/2, sheight/2)
    ball_speedy *= random.choice((1, -1))
    ball_speedx *= random.choice((1, -1))


pygame.init()
clock = pygame.time.Clock()

swidth = 1080
sheight = 760

screen = pygame.display.set_mode((swidth, sheight))

ball = pygame.Rect(swidth / 2 - 10, sheight / 2 -10, 20, 20)
player = pygame.Rect(swidth - 15, sheight / 2 - 60, 7, 120)
opponent = pygame.Rect(7, sheight / 2 - 60, 7, 120)

ball_speedx = 7 * random.choice((1, -1))
ball_speedy = 7 * random.choice((1, -1))
player_speed = 0
opponent_speed = 10

bg_color = pygame.Color("grey12")
light_grey = (200,200,200)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                player_speed += 10
            if event.key == pygame.K_UP:
                player_speed -= 10
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_DOWN:
                player_speed -= 10
            if event.key == pygame.K_UP:
                player_speed += 10

    ballanim()
    playeranim()
    opponentanim()

    screen.fill(bg_color)
    pygame.draw.rect(screen, light_grey, player)
    pygame.draw.rect(screen, light_grey, opponent)
    pygame.draw.ellipse(screen, light_grey, ball)   

    pygame.display.flip()
    clock.tick(60)

pygame.quit()