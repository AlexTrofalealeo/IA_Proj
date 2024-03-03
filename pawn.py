import pygame
import math

SQUARE_SIZE = 80

def draw_pawn(window, x, y):
    pawn_color = (100,149,237)

    # Draw pawn
    pygame.draw.circle(window, pawn_color, (x * SQUARE_SIZE + SQUARE_SIZE // 2, y * SQUARE_SIZE + SQUARE_SIZE // 2), SQUARE_SIZE // 3)

    # Draw border
    pygame.draw.circle(window, (0, 0, 0), (x * SQUARE_SIZE + SQUARE_SIZE // 2, y * SQUARE_SIZE + SQUARE_SIZE // 2), SQUARE_SIZE // 3 + 1, (SQUARE_SIZE // 3) // 5)

    # Draw letter
    font = pygame.font.Font(None, SQUARE_SIZE // 2)
    text_surface = font.render("O", True, (0, 0, 0))
    text_rect = text_surface.get_rect(center=(x * SQUARE_SIZE + SQUARE_SIZE // 2, y * SQUARE_SIZE + SQUARE_SIZE // 2))
    window.blit(text_surface, text_rect)
