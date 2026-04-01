"""2048 game implemented with \texttt{\it \color{codeblue} pygame}"""

import pygame
import random
import sys

# Initialize pygame.
pygame.init()

# Define the size of the game window and the grid.
WIDTH, HEIGHT = 400, 450
GRID_SIZE = 4
TILE_SIZE = WIDTH // GRID_SIZE

# Create the display window.
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2048")

# Define the font used for the numbers and messages.
tile_font = pygame.font.Font(None, 40)
message_font = pygame.font.Font(None, 32)

# Define the colors used in the game.
BACKGROUND_COLOR = (187, 173, 160)
EMPTY_TILE_COLOR = (205, 193, 180)
TEXT_COLOR_DARK = (119, 110, 101)
TEXT_COLOR_LIGHT = (249, 246, 242)

TILE_COLORS = {
    2: (238, 228, 218),
    4: (237, 224, 200),
    8: (242, 177, 121),
    16: (245, 149, 99),
    32: (246, 124, 95),
    64: (246, 94, 59),
    128: (237, 207, 114),
    256: (237, 204, 97),
    512: (237, 200, 80),
    1024: (237, 197, 63),
    2048: (237, 194, 46),
}

def create_grid():
    """
    Create and return an empty 4x4 grid.
    """
    return [[0] * GRID_SIZE for _ in range(GRID_SIZE)]

def add_new_tile(grid):
    """
    Add a new tile of value 2 or 4 in a random empty cell.
    A 2 appears with probability 0.9, and a 4 with probability 0.1.
    """
    empty_cells = [
        (row, col)
        for row in range(GRID_SIZE)
        for col in range(GRID_SIZE)
        if grid[row][col] == 0
    ]

    if empty_cells:
        row, col = random.choice(empty_cells)
        grid[row][col] = 2 if random.random() < 0.9 else 4

def draw_grid(grid):
    """
    Draw the complete game grid and all visible tiles.
    """
    screen.fill(BACKGROUND_COLOR)

    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            value = grid[row][col]
            rect = pygame.Rect(
                col * TILE_SIZE + 5,
                row * TILE_SIZE + 5,
                TILE_SIZE - 10,
                TILE_SIZE - 10
            )

            color = TILE_COLORS.get(value, EMPTY_TILE_COLOR) if value != 0 else EMPTY_TILE_COLOR
            pygame.draw.rect(screen, color, rect, border_radius=8)

            if value != 0:
                text_color = TEXT_COLOR_DARK if value <= 4 else TEXT_COLOR_LIGHT
                text_surface = tile_font.render(str(value), True, text_color)
                text_rect = text_surface.get_rect(center=rect.center)
                screen.blit(text_surface, text_rect)

def draw_message(message):
    """
    Display a message below the grid.
    """
    message_surface = message_font.render(message, True, TEXT_COLOR_DARK)
    message_rect = message_surface.get_rect(center=(WIDTH // 2, HEIGHT - 25))
    screen.blit(message_surface, message_rect)

def compress_row(row):
    """
    Shift all nonzero values to the left.
    Example: [2, 0, 2, 4] becomes [2, 2, 4, 0].
    """
    new_row = [value for value in row if value != 0]
    new_row += [0] * (GRID_SIZE - len(new_row))
    return new_row

def merge_row(row):
    """
    Merge identical adjacent tiles from left to right.
    Example: [2, 2, 4, 0] becomes [4, 0, 4, 0].
    """
    for i in range(GRID_SIZE - 1):
        if row[i] != 0 and row[i] == row[i + 1]:
            row[i] *= 2
            row[i + 1] = 0
    return row

def move_row_left(row):
    """
    Apply a complete left move to a single row:
    compress, merge, then compress again.
    """
    row = compress_row(row)
    row = merge_row(row)
    row = compress_row(row)
    return row

def reverse_grid(grid):
    """
    Reverse each row of the grid.
    """
    return [list(reversed(row)) for row in grid]

def transpose_grid(grid):
    """
    Transpose the grid by exchanging rows and columns.
    """
    return [list(row) for row in zip(*grid)]

def move_left(grid):
    """
    Move all tiles to the left.
    Return the new grid and a Boolean indicating whether the grid changed.
    """
    new_grid = [move_row_left(row[:]) for row in grid]
    return new_grid, new_grid != grid

def move_right(grid):
    """
    Move all tiles to the right.
    """
    reversed_grid = reverse_grid(grid)
    moved_grid, changed = move_left(reversed_grid)
    return reverse_grid(moved_grid), changed

def move_up(grid):
    """
    Move all tiles upward.
    """
    transposed = transpose_grid(grid)
    moved_grid, changed = move_left(transposed)
    return transpose_grid(moved_grid), changed

def move_down(grid):
    """
    Move all tiles downward.
    """
    transposed = transpose_grid(grid)
    moved_grid, changed = move_right(transposed)
    return transpose_grid(moved_grid), changed

def has_won(grid):
    """
    Return True if the grid contains the tile 2048.
    """
    for row in grid:
        if 2048 in row:
            return True
    return False

def can_move(grid):
    """
    Determine whether at least one legal move is still possible.
    """
    # If there is an empty cell, a move is possible.
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if grid[row][col] == 0:
                return True

    # Check horizontal neighbors.
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE - 1):
            if grid[row][col] == grid[row][col + 1]:
                return True

    # Check vertical neighbors.
    for row in range(GRID_SIZE - 1):
        for col in range(GRID_SIZE):
            if grid[row][col] == grid[row + 1][col]:
                return True

    return False

def main():
    """
    Run the 2048 game.
    """
    grid = create_grid()
    add_new_tile(grid)
    add_new_tile(grid)

    running = True
    game_over = False
    message = "Use the arrow keys to move the tiles."

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN and not game_over:
                new_grid = [row[:] for row in grid]
                changed = False

                if event.key == pygame.K_LEFT:
                    new_grid, changed = move_left(grid)
                elif event.key == pygame.K_RIGHT:
                    new_grid, changed = move_right(grid)
                elif event.key == pygame.K_UP:
                    new_grid, changed = move_up(grid)
                elif event.key == pygame.K_DOWN:
                    new_grid, changed = move_down(grid)

                # Add a new tile only if the grid has changed.
                if changed:
                    grid = new_grid
                    add_new_tile(grid)

                if has_won(grid):
                    message = "You reached 2048. You win!"
                    game_over = True
                elif not can_move(grid):
                    message = "No more valid moves. Game over."
                    game_over = True

        draw_grid(grid)
        draw_message(message)
        pygame.display.update()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
