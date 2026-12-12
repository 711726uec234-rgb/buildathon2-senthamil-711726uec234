import random

import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

BACKGROUND = (20, 20, 35)
WHITE = (255, 255, 255)
PADDLE_COLOR = (0, 200, 255)
BALL_COLOR = (255, 200, 0)

paddle = pygame.Rect(350, 550, 100, 20)
ball = pygame.Rect(random.randint(0, WIDTH - 30), 0, 30, 30)
ball_speed = 5
score = 0
missed = 0
lives = 3
game_over = False

running = True
while running:
    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            score = 0
            missed = 0
            lives = 3
            game_over = False
            ball.topleft = (random.randint(0, WIDTH - 30), 0)

    # UPDATE
    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            paddle.x -= 8
        if keys[pygame.K_RIGHT]:
            paddle.x += 8
        paddle.clamp_ip(screen.get_rect())

        ball.y += ball_speed
        if paddle.colliderect(ball):
            score += 1
            ball.topleft = (random.randint(0, WIDTH - 30), 0)
        elif ball.top > HEIGHT:
            missed += 1
            lives -= 1
            ball.topleft = (random.randint(0, WIDTH - 30), 0)
            if lives <= 0:
                lives = 0
                game_over = True

    # DRAW
    screen.fill(BACKGROUND)
    pygame.draw.ellipse(screen, BALL_COLOR, ball)
    pygame.draw.rect(screen, PADDLE_COLOR, paddle, border_radius=6)
    score_text = font.render(
        f"Score: {score}   Missed: {missed}   Lives: {lives}", True, WHITE
    )
    screen.blit(score_text, (10, 10))

    if game_over:
        game_over_text = font.render("GAME OVER", True, WHITE)
        restart_text = font.render("Press R to restart", True, WHITE)
        screen.blit(
            game_over_text,
            game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30)),
        )
        screen.blit(
            restart_text,
            restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20)),
        )
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
