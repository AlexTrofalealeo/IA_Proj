import pygame

SQUARE_SIZE = 80
BOARD_SIZE = 8
GRAY = (220, 220, 220)
LIGHT_BLUE = (173, 216, 230)
WHITE = (255, 255, 255)

def draw_board(window):
    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE):
            color = GRAY
            if (i == 0 or i == BOARD_SIZE - 1) or (j == 0 or j == BOARD_SIZE - 1):
                color = LIGHT_BLUE
            pygame.draw.rect(window, color, (i * SQUARE_SIZE, j * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
            pygame.draw.rect(window, WHITE, (i * SQUARE_SIZE, j * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE), 1)
