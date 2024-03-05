import pygame
import sys
import board
import molecules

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
    main_mol = molecules.Molecule(x, y, "O", 2)
    mol2 = molecules.Molecule(1, 1)
    mol3 = molecules.Molecule(6, 6)
    atom = [main_mol]
    free_molecules = [mol2,mol3]
    while True:
        window.fill(GRAY)
        board.draw_board(window)
        molecules.draw_molecules(window, atom+free_molecules)
        pygame.display.update()
    
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and main_mol.x > 1:
                    for x in atom:
                        for m in free_molecules:
                            if compare_pos(x,m):
                                atom.append(m)
                                free_molecules.remove(m)
                    if can_move("left",atom, free_molecules):
                        for a in atom:
                            a.x -= 1
                elif event.key == pygame.K_RIGHT and main_mol.x < BOARD_SIZE - 2:
                    for x in atom:
                        for m in free_molecules:
                            if compare_pos(x,m):
                                atom.append(m)
                                free_molecules.remove(m)
                    if can_move("right",atom, free_molecules):
                        for a in atom:
                            a.x += 1
                elif event.key == pygame.K_UP and main_mol.y > 1:
                    for x in atom:
                        for m in free_molecules:
                            if compare_pos(x,m):
                                atom.append(m)
                                free_molecules.remove(m)
                    if can_move("up",atom, free_molecules):
                        for a in atom:
                            a.y -= 1
                elif event.key == pygame.K_DOWN and main_mol.y < BOARD_SIZE - 2:
                    for x in atom:
                        for m in free_molecules:
                            if compare_pos(x,m):
                                atom.append(m)
                                free_molecules.remove(m)
                    if can_move("down",atom, free_molecules):
                        for a in atom:
                            a.y += 1

def compare_pos(mol1, mol2):
    if ((mol1.x==mol2.x+1 or mol1.x==mol2.x-1) and mol1.y==mol2.y) or ((mol1.y==mol2.y+1 or mol1.y==mol2.y-1) and mol1.x==mol2.x):
        if mol1.links>0 and mol2.links>0:
            mol1.links -= 1
            mol2.links -= 1
            return True
    return False
    
def can_move(dir, atom, mol):
    if dir=="left":
        for a in atom:
            if a.x <= 1:
                return False
            else:
                for m in mol:
                    if a.x - 1 == m.x and a.y == m.y:
                        return False
    elif dir=="right":
        for a in atom:
            if a.x >= BOARD_SIZE - 2:
                return False
            else:
                for m in mol:
                    if a.x + 1 == m.x and a.y == m.y:
                        return False
    elif dir=="up":
        for a in atom:
            if a.y <= 1:
                return False
            else:
                for m in mol:
                    if a.x == m.x and a.y - 1 == m.y:
                        return False
    elif dir=="down":
        for a in atom:
            if a.y >= BOARD_SIZE - 2:
                return False
            else:
                for m in mol:
                    if a.x == m.x and a.y + 1 == m.y:
                        return False
    return True
            
    


if __name__ == "__main__":
    main()
