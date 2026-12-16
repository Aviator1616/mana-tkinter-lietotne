import pygame
import random

pygame.init()

# Ekrans
screen = pygame.display.set_mode((700, 600))
pygame.display.set_caption("Sky Pilot")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 75)


# Krasas
blue = (50, 150, 255)
white = (255, 255, 255)
yellow = (255, 220, 0)
red = (255, 50, 50)
green = (0, 255, 0)
purple = (150, 0, 255)

# Lidmasina
plane = pygame.Rect(320, 450, 60, 60)


# Zvaigzne un moneta
star = pygame.Rect(random.randint(20, 650), 0, 25, 25)
coin = pygame.Rect(random.randint(20, 650), -300, 30, 30)

# Skerslis
enemy = pygame.Rect(random.randint(20, 650), -200, 50, 50)

score = 0
bonus = 0
speed = 4
game = True
game_over = False


while game:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            game = False

        if event.type == pygame.KEYDOWN:
            if game_over and event.key == pygame.K_r:
                score = 0
                speed = 4

                plane.x = 320
                plane.y = 450

                star.x = random.randint(20, 650)
                star.y = 0

                coin.x = random.randint(20, 650)
                coin.y = -300

                enemy.x = random.randint(20, 650)
                enemy.y = -200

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
        if star.y > 600:
            star.y = 0
            star.x = random.randint(20, 650)

        coin.y += speed + 2
        if coin.y > 600:
            coin.y = -100
            coin.x = random.randint(20, 650)

        # Skersla kustiba
        enemy.y += speed
        if enemy.y > 600:
            enemy.y = -100
            enemy.x = random.randint(20, 650)

        # Savac zvaigzni un monetu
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

        # Dzineja liesma (Thruster flame)
        flame_length = random.randint(8, 18)
        pygame.draw.polygon(screen, (255, 160, 0), [
            (plane.centerx - 5, plane.bottom - 4),
            (plane.centerx + 5, plane.bottom - 4),
            (plane.centerx, plane.bottom + flame_length)
        ])

        # Lidmasina (Fighter Jet)
        pygame.draw.polygon(screen, (200, 30, 30), [
            (plane.centerx, plane.top + 18),
            (plane.left, plane.bottom - 12),
            (plane.right, plane.bottom - 12)
        ])
        pygame.draw.polygon(screen, (180, 20, 20), [
            (plane.centerx, plane.bottom - 18),
            (plane.left + 12, plane.bottom),
            (plane.right - 12, plane.bottom)
        ])
        pygame.draw.polygon(screen, red, [
            (plane.centerx, plane.top),
            (plane.centerx - 8, plane.top + 15),
            (plane.centerx - 7, plane.bottom - 4),
            (plane.centerx + 7, plane.bottom - 4),
            (plane.centerx + 8, plane.top + 15)
        ])
        pygame.draw.ellipse(screen, (100, 220, 255), (plane.centerx - 4, plane.top + 14, 8, 18))

        # Zvaigzne un moneta
        pygame.draw.circle(screen, yellow, star.center, 15)
        pygame.draw.circle(screen, (255, 180, 0), coin.center, 15)

        # Skerslis
        pygame.draw.rect(screen, (80, 80, 80), enemy)

        # Punkti
        text = font.render("Points: " + str(score), True, white)
        screen.blit(text, (20, 20))

    else:
        screen.fill((20, 20, 40))

        title = big_font.render("GAME OVER!", True, red)
        screen.blit(title, (190, 220))

        retry = font.render("Press R to RETRY", True, white)
        screen.blit(retry, (220, 320))

        points = font.render("Points: " + str(score), True, yellow)
        screen.blit(points, (250, 380))


    pygame.display.update()

pygame.quit()
