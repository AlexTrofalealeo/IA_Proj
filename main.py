import pygame
import sys
import board
import pawn

# Constants
BOARD_SIZE = 8
SQUARE_SIZE = 80
WIDTH = SQUARE_SIZE * BOARD_SIZE
HEIGHT = SQUARE_SIZE * BOARD_SIZE
GRAY = (220, 220, 220)

# Initialize Pygame
pygame.init()

# Set up the window
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sokobond")

# Main game loop
def main():
    x = BOARD_SIZE // 2
    y = BOARD_SIZE // 2

    while True:
        window.fill(GRAY)
        board.draw_board(window)
        pawn.draw_pawn(window, x, y)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x > 1:
                    x -= 1
                elif event.key == pygame.K_RIGHT and x < BOARD_SIZE - 2:
                    x += 1
                elif event.key == pygame.K_UP and y > 1:
                    y -= 1
                elif event.key == pygame.K_DOWN and y < BOARD_SIZE - 2:
                    y += 1

if __name__ == "__main__":
    main()
