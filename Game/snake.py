import pygame
import sys
import random

pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
BLOCK_SIZE = 20
FPS = 15

# Colors
BG_TOP = (40, 42, 54)
BG_BOTTOM = (68, 71, 90)
SNAKE_COLOR = (139, 233, 253)
FOOD_COLOR = (255, 85, 85)
TEXT_COLOR = (248, 248, 242)
SHADOW_COLOR = (64, 64, 64)

# Fonts
font = pygame.font.SysFont("segoeui", 32)
big_font = pygame.font.SysFont("segoeui", 64, bold=True)

# Screen setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("✨ Snake Game Deluxe")
clock = pygame.time.Clock()

# Snake and food
snake = [(240, 200), (220, 200), (200, 200)]
direction = 'RIGHT'
food = (random.randint(0, (WIDTH - BLOCK_SIZE)) // BLOCK_SIZE * BLOCK_SIZE,
        random.randint(0, (HEIGHT - BLOCK_SIZE)) // BLOCK_SIZE * BLOCK_SIZE)

def draw_gradient_background():
    for y in range(HEIGHT):
        color_ratio = y / HEIGHT
        r = int(BG_TOP[0] * (1 - color_ratio) + BG_BOTTOM[0] * color_ratio)
        g = int(BG_TOP[1] * (1 - color_ratio) + BG_BOTTOM[1] * color_ratio)
        b = int(BG_TOP[2] * (1 - color_ratio) + BG_BOTTOM[2] * color_ratio)
        pygame.draw.line(screen, (r, g, b), (0, y), (WIDTH, y))

def draw_snake():
    for segment in snake:
        pygame.draw.rect(screen, SHADOW_COLOR, (segment[0]+2, segment[1]+2, BLOCK_SIZE, BLOCK_SIZE), border_radius=6)
        pygame.draw.rect(screen, SNAKE_COLOR, (segment[0], segment[1], BLOCK_SIZE, BLOCK_SIZE), border_radius=8)

def draw_food():
    pygame.draw.ellipse(screen, FOOD_COLOR, (food[0], food[1], BLOCK_SIZE, BLOCK_SIZE))

def draw_score():
    score_text = font.render(f"Score: {len(snake)}", True, TEXT_COLOR)
    screen.blit(score_text, (20, 20))

def draw_game_over():
    draw_gradient_background()
    draw_text_center("GAME OVER", big_font, FOOD_COLOR, y_offset=-40)
    draw_text_center(f"Score: {len(snake)}", font, TEXT_COLOR, y_offset=30)
    draw_text_center("Press R to Restart", font, TEXT_COLOR, y_offset=90)
    pygame.display.flip()

def draw_text_center(text, font, color, y_offset=0):
    rendered = font.render(text, True, color)
    rect = rendered.get_rect(center=(WIDTH // 2, HEIGHT // 2 + y_offset))
    screen.blit(rendered, rect)

def move_snake():
    x, y = snake[0]
    if direction == 'UP':
        new_head = (x, y - BLOCK_SIZE)
    elif direction == 'DOWN':
        new_head = (x, y + BLOCK_SIZE)
    elif direction == 'LEFT':
        new_head = (x - BLOCK_SIZE, y)
    elif direction == 'RIGHT':
        new_head = (x + BLOCK_SIZE, y)
    snake.insert(0, new_head)

def reset_game():
    global snake, direction, food
    snake = [(240, 200), (220, 200), (200, 200)]
    direction = 'RIGHT'
    food = (random.randint(0, (WIDTH - BLOCK_SIZE)) // BLOCK_SIZE * BLOCK_SIZE,
            random.randint(0, (HEIGHT - BLOCK_SIZE)) // BLOCK_SIZE * BLOCK_SIZE)

# Game loop
playing = True
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if playing:
                if event.key == pygame.K_UP and direction != 'DOWN':
                    direction = 'UP'
                elif event.key == pygame.K_DOWN and direction != 'UP':
                    direction = 'DOWN'
                elif event.key == pygame.K_LEFT and direction != 'RIGHT':
                    direction = 'LEFT'
                elif event.key == pygame.K_RIGHT and direction != 'LEFT':
                    direction = 'RIGHT'
            else:
                if event.key == pygame.K_r:
                    reset_game()
                    playing = True

    if playing:
        move_snake()

        # Collision detection
        if (snake[0] in snake[1:] or
            snake[0][0] < 0 or snake[0][0] >= WIDTH or
            snake[0][1] < 0 or snake[0][1] >= HEIGHT):
            playing = False

        # Food collision
        if snake[0] == food:
            food = (random.randint(0, (WIDTH - BLOCK_SIZE)) // BLOCK_SIZE * BLOCK_SIZE,
                    random.randint(0, (HEIGHT - BLOCK_SIZE)) // BLOCK_SIZE * BLOCK_SIZE)
        else:
            snake.pop()

        # Drawing
        draw_gradient_background()
        draw_snake()
        draw_food()
        draw_score()
        pygame.display.flip()

    else:
        draw_game_over()

    clock.tick(FPS)

