import pygame
import sys

from game import Game2048
from ai import AI2048


pygame.init()

# ---------------------------------
# Window configuration
# ---------------------------------

WIDTH = 600
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("AI-Powered 2048")

clock = pygame.time.Clock()


# ---------------------------------
# Colors
# ---------------------------------

BACKGROUND = (250, 248, 239)
EMPTY_CELL = (205, 193, 180)
TEXT_COLOR = (119, 110, 101)
WHITE = (255, 255, 255)


# ---------------------------------
# Fonts
# ---------------------------------

title_font = pygame.font.Font(None, 60)
score_font = pygame.font.Font(None, 32)
tile_font = pygame.font.Font(None, 40)


# ---------------------------------
# Game
# ---------------------------------

game = Game2048()
ai = AI2048(game)

ai_mode = False


# ---------------------------------
# Draw board
# ---------------------------------

def draw_board():

    screen.fill(BACKGROUND)

    title = title_font.render(
        "2048 AI",
        True,
        TEXT_COLOR
    )

    screen.blit(title, (30, 20))

    score = score_font.render(
        f"Score: {game.score}",
        True,
        TEXT_COLOR
    )

    screen.blit(score, (400, 35))

    cell_size = 125
    gap = 10

    start_x = 20
    start_y = 100

    for r in range(4):

        for c in range(4):

            value = game.board[r][c]

            x = start_x + c * (cell_size + gap)
            y = start_y + r * (cell_size + gap)

            pygame.draw.rect(
                screen,
                EMPTY_CELL if value == 0 else get_tile_color(value),
                (x, y, cell_size, cell_size),
                border_radius=8
            )

            if value != 0:

                text = tile_font.render(
                    str(value),
                    True,
                    WHITE if value > 4 else TEXT_COLOR
                )

                text_rect = text.get_rect(
                    center=(
                        x + cell_size // 2,
                        y + cell_size // 2
                    )
                )

                screen.blit(text, text_rect)

    if game.game_over:

        overlay = pygame.Surface(
            (WIDTH, HEIGHT),
            pygame.SRCALPHA
        )

        overlay.fill((0, 0, 0, 150))

        screen.blit(overlay, (0, 0))

        text = title_font.render(
            "GAME OVER",
            True,
            WHITE
        )

        rect = text.get_rect(
            center=(WIDTH // 2, HEIGHT // 2)
        )

        screen.blit(text, rect)

    elif game.won:

        text = title_font.render(
            "YOU REACHED 2048!",
            True,
            TEXT_COLOR
        )

        rect = text.get_rect(
            center=(WIDTH // 2, HEIGHT - 50)
        )

        screen.blit(text, rect)


# ---------------------------------
# Tile colors
# ---------------------------------

def get_tile_color(value):

    colors = {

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
        2048: (237, 194, 46)

    }

    return colors.get(
        value,
        (60, 58, 50)
    )


# ---------------------------------
# Main game loop
# ---------------------------------

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_a:

                ai_mode = not ai_mode

            if not ai_mode:

                if event.key == pygame.K_LEFT:
                    game.move_left()

                elif event.key == pygame.K_RIGHT:
                    game.move_right()

                elif event.key == pygame.K_UP:
                    game.move_up()

                elif event.key == pygame.K_DOWN:
                    game.move_down()

            if event.key == pygame.K_r:

                game = Game2048()
                ai = AI2048(game)

                ai_mode = False

    # ---------------------------------
    # AI mode
    # ---------------------------------

    if ai_mode and not game.game_over and not game.won:

        direction = ai.best_move()

        if direction == "LEFT":
            game.move_left()

        elif direction == "RIGHT":
            game.move_right()

        elif direction == "UP":
            game.move_up()

        elif direction == "DOWN":
            game.move_down()

        pygame.time.delay(100)

    draw_board()

    pygame.display.flip()

    clock.tick(60)


pygame.quit()
sys.exit()