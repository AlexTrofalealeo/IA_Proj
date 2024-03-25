import pygame
import math

SQUARE_SIZE = 80
RADIUS = SQUARE_SIZE // 3

atom_colors = {"O" : (100,149,237),
               "H" : (255,99,71),
               "N" : (154,205,50),
               "C" : (255,255,102)}

class Molecule:
    def __init__(self, x, y, name, conn_points=1, adj=None):
        self.x = x
        self.y = y
        self.name = name
        self.conn_points = conn_points
        self.adj = adj if adj is not None else []
        self.visited = False
        self.root_conn = 0
        self.electron_angle = 0

def get_rotation_speed(num_electrons):
  return 1 / num_electrons

def draw(window, atom, molecules):
    atom.visited = True
    for m in molecules:
        draw_molecule(window, m, RADIUS//8)
        for c in m.adj:
            draw_connection(window, m, c)
    draw_molecule(window, atom, RADIUS//5)
    for a in atom.adj:
        draw_connection(window, atom, a)
        if not a.visited:
            draw_atom(window, a)
    atom.visited = False

def draw_atom(window, atom):
    atom.visited = True
    draw_molecule(window, atom, RADIUS//8)
    for a in atom.adj:
        draw_connection(window, atom, a)
        if not a.visited:
            draw_atom(window, a)
    atom.visited = False

def draw_molecule(window, mol, border):
    mol_color = atom_colors.get(mol.name)

    # Draw mol
    pygame.draw.circle(window, mol_color, (mol.x * SQUARE_SIZE + SQUARE_SIZE // 2, mol.y * SQUARE_SIZE + SQUARE_SIZE // 2), RADIUS)
    
    # Draw border
    pygame.draw.circle(window, (0, 0, 0), (mol.x * SQUARE_SIZE + SQUARE_SIZE // 2, mol.y * SQUARE_SIZE + SQUARE_SIZE // 2), RADIUS + 1, border)

    # Draw letter
    font = pygame.font.Font(None, SQUARE_SIZE // 2)
    text_surface = font.render(mol.name, True, (0, 0, 0))
    text_rect = text_surface.get_rect(center=(mol.x * SQUARE_SIZE + SQUARE_SIZE // 2, mol.y * SQUARE_SIZE + SQUARE_SIZE // 2))
    window.blit(text_surface, text_rect)

    for i in range(mol.conn_points):
        electron_angle = mol.electron_angle + i * (360 / mol.conn_points)
        angle_rad = math.radians(electron_angle)
        offset_x = int((RADIUS ) * math.cos(angle_rad))  # Calculate x offset
        offset_y = int((RADIUS ) * math.sin(angle_rad))  # Calculate y offset
        pygame.draw.circle(window, (255, 255, 255), (mol.x * SQUARE_SIZE + SQUARE_SIZE // 2 + offset_x, mol.y * SQUARE_SIZE + SQUARE_SIZE // 2 + offset_y), SQUARE_SIZE // 10)  # Draw white circle
        pygame.draw.circle(window, (0, 0, 0), (mol.x * SQUARE_SIZE + SQUARE_SIZE // 2 + offset_x, mol.y * SQUARE_SIZE + SQUARE_SIZE // 2 + offset_y), SQUARE_SIZE // 10 + 1, (SQUARE_SIZE // 10) // 3)  # Draw border

        mol.electron_angle += get_rotation_speed(mol.conn_points)

    
def draw_connection(window, mol1, mol2):
    if mol1.x==mol2.x+1 and mol1.y==mol2.y: # 2-1
        pygame.draw.line(window, (0, 0, 0), (mol1.x * SQUARE_SIZE + SQUARE_SIZE // 2 - RADIUS, mol1.y * SQUARE_SIZE + SQUARE_SIZE // 2), (mol2.x * SQUARE_SIZE + SQUARE_SIZE // 2 + RADIUS, mol2.y * SQUARE_SIZE + SQUARE_SIZE // 2), 3)
    elif mol1.x==mol2.x-1 and mol1.y==mol2.y: #1-2
        pygame.draw.line(window, (0, 0, 0), (mol1.x * SQUARE_SIZE + SQUARE_SIZE // 2 + RADIUS, mol1.y * SQUARE_SIZE + SQUARE_SIZE // 2), (mol2.x * SQUARE_SIZE + SQUARE_SIZE // 2 - RADIUS, mol2.y * SQUARE_SIZE + SQUARE_SIZE // 2), 3)
    elif mol1.y==mol2.y+1 and mol1.x==mol2.x: #1v2
        pygame.draw.line(window, (0, 0, 0), (mol1.x * SQUARE_SIZE + SQUARE_SIZE // 2, mol1.y * SQUARE_SIZE + SQUARE_SIZE // 2 - RADIUS), (mol2.x * SQUARE_SIZE + SQUARE_SIZE // 2, mol2.y * SQUARE_SIZE + SQUARE_SIZE // 2 + RADIUS), 3)
    elif mol1.y==mol2.y-1 and mol1.x==mol2.x: #1^2
        pygame.draw.line(window, (0, 0, 0), (mol1.x * SQUARE_SIZE + SQUARE_SIZE // 2, mol1.y * SQUARE_SIZE + SQUARE_SIZE // 2 + RADIUS), (mol2.x * SQUARE_SIZE + SQUARE_SIZE // 2, mol2.y * SQUARE_SIZE + SQUARE_SIZE // 2 - RADIUS), 3)

