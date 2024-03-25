import pygame
import sys
import game

# Constants
WIDTH = 1500
HEIGHT = 700
BUTTON_WIDTH = 200

# Initialize Pygame
pygame.init()

# Set up the window
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sokobond")

# Main game loop
def main():
    game_st = game.Game()
    if not game.build_level1(window, game_st):
        #GAME OVER
        pygame.quit()
        sys.exit()
    if not game.build_level2(window, game_st):
        #GAME OVER
        pygame.quit()
        sys.exit()
    #SUCCESS
    pygame.quit()
    sys.exit()
    

if __name__ == "__main__":
    main()
