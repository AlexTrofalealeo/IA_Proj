import pygame

SQUARE_SIZE = 80

class Molecule:
    def __init__(self, x, y, name="O", links=1):
        self.x = x
        self.y = y
        self.links = links
        self.name = name


def draw_molecules(window, molecules):
    for mol in molecules:
        mol_color = (100,149,237)

        # Draw mol
        pygame.draw.circle(window, mol_color, (mol.x * SQUARE_SIZE + SQUARE_SIZE // 2, mol.y * SQUARE_SIZE + SQUARE_SIZE // 2), SQUARE_SIZE // 3)

        # Draw border
        pygame.draw.circle(window, (0, 0, 0), (mol.x * SQUARE_SIZE + SQUARE_SIZE // 2, mol.y * SQUARE_SIZE + SQUARE_SIZE // 2), SQUARE_SIZE // 3 + 1, (SQUARE_SIZE // 3) // 5)

        # Draw letter
        font = pygame.font.Font(None, SQUARE_SIZE // 2)
        text_surface = font.render(mol.name, True, (0, 0, 0))
        text_rect = text_surface.get_rect(center=(mol.x * SQUARE_SIZE + SQUARE_SIZE // 2, mol.y * SQUARE_SIZE + SQUARE_SIZE // 2))
        window.blit(text_surface, text_rect)

