"""Snake game implemented with \texttt{\it \color{codeblue} pygame}"""

import pygame
import random
import sys

# Initialize pygame.
pygame.init()

# Define the dimensions of the game window.
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Snake Game")

# Define the colors used in the game.
WHITE = (255, 255, 255)
GREEN = (0, 180, 0)
RED = (220, 0, 0)
BLACK = (0, 0, 0)

# Define the size of one snake segment and the game speed.
SNAKE_BLOCK = 20
SNAKE_SPEED = 12

CLOCK = pygame.time.Clock()
FONT = pygame.font.SysFont(None, 32)

def draw_snake(snake_positions):
    """
    Draw each segment of the snake on the screen.
    """
    for position in snake_positions:
        pygame.draw.rect(
            SCREEN,
            GREEN,
            [position[0], position[1], SNAKE_BLOCK, SNAKE_BLOCK]
        )

def draw_food(food_position):
    """
    Draw the food on the screen.
    """
    pygame.draw.rect(
        SCREEN,
        RED,
        [food_position[0], food_position[1], SNAKE_BLOCK, SNAKE_BLOCK]
    )

def draw_score(score):
    """
    Display the current score.
    """
    score_text = FONT.render(f"Score: {score}", True, BLACK)
    SCREEN.blit(score_text, (10, 10))

def generate_food(snake_positions):
    """
    Generate a food position that does not overlap the snake.
    """
    while True:
        x = random.randrange(0, SCREEN_WIDTH, SNAKE_BLOCK)
        y = random.randrange(0, SCREEN_HEIGHT, SNAKE_BLOCK)
        food_position = [x, y]

        if food_position not in snake_positions:
            return food_position

def show_game_over(score):
    """
    Display a game-over message before closing the application.
    """
    SCREEN.fill(WHITE)

    message_1 = FONT.render("Game Over", True, BLACK)
    message_2 = FONT.render(f"Final score: {score}", True, BLACK)

    SCREEN.blit(message_1, (SCREEN_WIDTH // 2 - 70, SCREEN_HEIGHT // 2 - 30))
    SCREEN.blit(message_2, (SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT // 2 + 10))

    pygame.display.update()
    pygame.time.wait(2500)

def main():
    """
    Run the Snake game.
    """
    # Initial position of the snake's head.
    x = SCREEN_WIDTH // 2
    y = SCREEN_HEIGHT // 2

    # Initial movement of the snake.
    x_change = 0
    y_change = 0

    # Initial snake body and score.
    snake_positions = [[x, y]]
    snake_length = 1
    score = 0

    # Generate the first food item.
    food_position = generate_food(snake_positions)

    game_over = False

    while not game_over:
        # Handle user input and window events.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change = -SNAKE_BLOCK
                    y_change = 0
                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change = SNAKE_BLOCK
                    y_change = 0
                elif event.key == pygame.K_UP and y_change == 0:
                    x_change = 0
                    y_change = -SNAKE_BLOCK
                elif event.key == pygame.K_DOWN and y_change == 0:
                    x_change = 0
                    y_change = SNAKE_BLOCK

        # Update the snake's position.
        # If the snake leaves one side of the screen,
        # it reappears on the opposite side.
        x = (x + x_change) % SCREEN_WIDTH
        y = (y + y_change) % SCREEN_HEIGHT

        # Add the new head position to the snake.
        snake_head = [x, y]
        snake_positions.append(snake_head)

        # Remove the tail segment if the snake did not grow.
        if len(snake_positions) > snake_length:
            del snake_positions[0]

        # Check collision with the snake's own body.
        if snake_head in snake_positions[:-1]:
            game_over = True
            continue

        # Check whether the snake has eaten the food.
        if snake_head == food_position:
            snake_length += 1
            score += 1
            food_position = generate_food(snake_positions)

        # Draw all game elements.
        SCREEN.fill(WHITE)
        draw_food(food_position)
        draw_snake(snake_positions)
        draw_score(score)
        pygame.display.update()

        # Control the speed of the game.
        CLOCK.tick(SNAKE_SPEED)

    show_game_over(score)
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
