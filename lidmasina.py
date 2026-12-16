
import pygame
import random

pygame.init()

# Ekrans
screen = pygame.display.set_mode((700, 600))
pygame.display.set_caption("Sky Pilot")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

# Krasas
blue = (50, 150, 255)
white = (255, 255, 255)
yellow = (255, 220, 0)
red = (255, 50, 50)
green = (0, 255, 0)
purple = (150, 0, 255)

# Lidmasina
plane = pygame.Rect(320, 450, 60, 60)

# Zvaigzne
star = pygame.Rect(
    random.randint(20, 650), 0, 25, 25
)
coin = pygame.Rect(random.randint(20, 650), -300, 30, 30)

# Skerslis
enemy = pygame.Rect(
    random.randint(20, 650), -200, 50, 50
)

score = 0
speed = 4
game = True
game_over = False
bonus = 0

while game:

    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            if event.type == pygame.KEYDOWN:
    if game_over and event.key == pygame.K_r:
        score = 0
        lives = 3
        speed = 4

        plane.x = 320
        plane.y = 450

        star.y = 0
        enemy.y = -200
        coin.y = -300

        game_over = False
    if not game_over:

    # Vadiba
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        plane.x -= 5
    if keys[pygame.K_RIGHT]:
        plane.x += 5
    if keys[pygame.K_UP]:
        plane.y -= 5
    if keys[pygame.K_DOWN]:
        plane.y += 5

    plane.clamp_ip(screen.get_rect())

    # Zvaigznes kustiba
    star.y += speed
    coin.y += speed + 2

if coin.y > 600:
    coin.y = -100
    coin.x = random.randint(20, 650)

    if star.y > 600:
        star.y = 0
        star.x = random.randint(20, 650)

    # Skersla kustiba
    enemy.y += speed

    if enemy.y > 600:
        enemy.y = -100
        enemy.x = random.randint(20, 650)

    # Savac zvaigzni
    if plane.colliderect(star):
        score += 1
        star.y = 0
        star.x = random.randint(20, 650)
    if plane.colliderect(coin):
        score += 5
        coin.y = -100
        coin.x = random.randint(20, 650)

    # Sadursme ar skersli
    if plane.colliderect(enemy):
        game_over = True
        

    # Fons
    screen.fill(blue)

    # Makoni
    pygame.draw.circle(screen, white, (100, 100), 30)
    pygame.draw.circle(screen, white, (130, 100), 30)
    pygame.draw.circle(screen, white, (500, 200), 30)

    # Lidmasina
    pygame.draw.polygon(screen, red, [
        (plane.centerx, plane.top),
        (plane.left, plane.bottom),
        (plane.centerx, plane.bottom - 15),
        (plane.right, plane.bottom)
    ])

    # Zvaigzne
    pygame.draw.circle(
        screen, yellow, star.center, 15
    )
    pygame.draw.circle(screen, (255, 180, 0), coin.center, 15)

    # Skerslis
    pygame.draw.rect(screen, (80, 80, 80), enemy)

    # Punkti
    text = font.render(
        "Points: " + str(score), True, white
    )
    screen.blit(text, (20, 20))
    if game_over:
    screen.fill((20, 20, 40))

    title = big_font.render("GAME OVER!", True, red)
    screen.blit(title, (210, 220))

    retry = font.render("Press R to RETRY", True, white)
    screen.blit(retry, (230, 320))

    points = font.render(
        "Your score: " + str(score), True, yellow
    )
    screen.blit(points, (250, 380))
    pygame.display.update()

pygame.quit()
