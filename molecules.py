import pygame
import math

SQUARE_SIZE = 80
RADIUS = SQUARE_SIZE // 3

atom_colors = {"O" : (100,149,237),
               "H" : (255,99,71),
               "N" : (154,205,50),
               "C" : (255,255,102)}

class Molecule:
    def __init__(self, x, y, name="O", conn_points=1):
        self.x = x
        self.y = y
        self.conn_points = conn_points
        self.name = name
        self.top_conn = False
        self.bottom_conn = False
        self.left_conn = False
        self.right_conn = False


def draw_molecules(window, molecules):
    for mol in molecules:
        mol_color = atom_colors.get(mol.name)

        # Draw mol
        pygame.draw.circle(window, mol_color, (mol.x * SQUARE_SIZE + SQUARE_SIZE // 2, mol.y * SQUARE_SIZE + SQUARE_SIZE // 2), RADIUS)

        # Draw border
        if molecules[0]==mol:
            border = (RADIUS) // 5
        else:
            border = (RADIUS) // 8
        pygame.draw.circle(window, (0, 0, 0), (mol.x * SQUARE_SIZE + SQUARE_SIZE // 2, mol.y * SQUARE_SIZE + SQUARE_SIZE // 2), RADIUS + 1, border)

        # Draw atom connections
        if mol.top_conn:
            pygame.draw.rect(window, (0, 0, 0), (mol.x * SQUARE_SIZE + SQUARE_SIZE // 2 - (((RADIUS) // 8) // 2), mol.y * SQUARE_SIZE, (RADIUS) // 8, SQUARE_SIZE // 6 + 1))
        if mol.bottom_conn:
            pygame.draw.rect(window, (0, 0, 0), (mol.x * SQUARE_SIZE + SQUARE_SIZE // 2 - (((RADIUS) // 8) // 2), mol.y * SQUARE_SIZE + SQUARE_SIZE // 2 + RADIUS, (RADIUS) // 8, SQUARE_SIZE // 6 + 1))
        if mol.left_conn:
            pygame.draw.rect(window, (0, 0, 0), (mol.x * SQUARE_SIZE, mol.y * SQUARE_SIZE + SQUARE_SIZE // 2 - (((RADIUS) // 8) // 2), SQUARE_SIZE // 6 + 1, (RADIUS) // 8))
        if mol.right_conn:
            pygame.draw.rect(window, (0, 0, 0), (mol.x * SQUARE_SIZE + SQUARE_SIZE // 2 + RADIUS, mol.y * SQUARE_SIZE + SQUARE_SIZE // 2 - (((RADIUS) // 8) // 2), SQUARE_SIZE // 6 + 1, (RADIUS) // 8))


        for i in range(mol.conn_points):
            angle = i * (360 / mol.conn_points)  # Calculate angle for each connection
            angle_rad = math.radians(angle)  # Convert angle to radians
            offset_x = int((RADIUS ) * math.cos(angle_rad))  # Calculate x offset
            offset_y = int((RADIUS ) * math.sin(angle_rad))  # Calculate y offset
            pygame.draw.circle(window, (255, 255, 255), (mol.x * SQUARE_SIZE + SQUARE_SIZE // 2 + offset_x, mol.y * SQUARE_SIZE + SQUARE_SIZE // 2 + offset_y), SQUARE_SIZE // 10)  # Draw white circle
            pygame.draw.circle(window, (0, 0, 0), (mol.x * SQUARE_SIZE + SQUARE_SIZE // 2 + offset_x, mol.y * SQUARE_SIZE + SQUARE_SIZE // 2 + offset_y), SQUARE_SIZE // 10 + 1, (SQUARE_SIZE // 10) // 3)  # Draw border


        # Draw letter
        font = pygame.font.Font(None, SQUARE_SIZE // 2)
        text_surface = font.render(mol.name, True, (0, 0, 0))
        text_rect = text_surface.get_rect(center=(mol.x * SQUARE_SIZE + SQUARE_SIZE // 2, mol.y * SQUARE_SIZE + SQUARE_SIZE // 2))
        window.blit(text_surface, text_rect)
