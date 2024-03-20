import pygame
import sys
import board
import molecules

class Game:
    def __init__(self):
        self.board = board.Board(0,0)
        self.atom = molecules.Molecule(0,0)
        self.free_molecules = []
        self.objective = []

def build_level1(window, game):
    game.board = board.draw_board1()
    game.atom = molecules.Molecule(4, 4, "O", 2)
    game.free_molecules = [molecules.Molecule(1, 1, "H"), molecules.Molecule(6, 6, "H"), molecules.Molecule(1, 4, "N",2)]
    game.objective = {"O":1, "H":2}
    return play(window, game)

def build_level2(window, game):
    game.board = board.draw_board2()
    game.atom = molecules.Molecule(1, 3, "H")
    game.free_molecules = [molecules.Molecule(2, 1, "H"), molecules.Molecule(4, 1, "H"), molecules.Molecule(4, 4, "N", 3)]
    game.objective = {"N":1, "H":3}
    return play(window, game)

def play(window, game):
    while True:
        """ if {atom.name: sum(1 for a in game.atom if a.name == atom.name) for atom in game.atom} == game.objective:
            return True """
        window.fill((255, 255, 255))
        board.draw_board(window, game.board)
        molecules.draw(window, game.atom, game.free_molecules)
        pygame.display.update()
    
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    if can_move("left", game.atom, game):
                        move_left(game.atom, game)
                elif event.key == pygame.K_RIGHT:
                    if can_move("right", game.atom, game):
                        move_right(game.atom, game)
                elif event.key == pygame.K_UP:
                    if can_move("up", game.atom, game):
                        move_up(game.atom, game)
                elif event.key == pygame.K_DOWN:
                    if can_move("down", game.atom, game):
                        move_down(game.atom, game)
"""
! TODO - Verificar colisões com moleculas de um atomo após cross
"""
def can_move(dir, atom, game):
    atom.visited = True
    if dir=="left":
        #move_left(atom.copy(), game.copy())
        if (atom.x-1,atom.y) in game.board.border:
            atom.visited = False
            return False
        else:
            for m in game.free_molecules:
                if atom.x - 1 == m.x and atom.y == m.y:
                    atom.visited = False
                    return False
    elif dir=="right":
        if (atom.x+1,atom.y) in game.board.border:
            atom.visited = False
            return False
        else:
            for m in game.free_molecules:
                if atom.x + 1 == m.x and atom.y == m.y:
                    atom.visited = False
                    return False
    elif dir=="up":
        if (atom.x,atom.y-1) in game.board.border:
            atom.visited = False
            return False
        else:
            for m in game.free_molecules:
                if atom.x == m.x and atom.y - 1 == m.y:
                    atom.visited = False
                    return False
    elif dir=="down":
        if (atom.x,atom.y+1) in game.board.border:
            atom.visited = False
            return False
        else:
            for m in game.free_molecules:
                if atom.x == m.x and atom.y + 1 == m.y:
                    atom.visited = False
                    return False
    for a in atom.adj:
        if not a.visited:
            if can_move(dir, a, game) == False:
                atom.visited = False
                return False
    atom.visited = False
    return True

def compare_pos(mol1, mol2):
    if mol1.conn_points>0 and mol2.conn_points>0:
        if mol1.x==mol2.x+1 and mol1.y==mol2.y:
            mol1.conn_points -= 1
            mol2.conn_points -= 1
            return True
        elif mol1.x==mol2.x-1 and mol1.y==mol2.y:
            mol1.conn_points -= 1
            mol2.conn_points -= 1
            return True
        elif mol1.y==mol2.y+1 and mol1.x==mol2.x:
            mol1.conn_points -= 1
            mol2.conn_points -= 1
            return True
        elif mol1.y==mol2.y-1 and mol1.x==mol2.x:
            mol1.conn_points -= 1
            mol2.conn_points -= 1
            return True
    return False

def move_left(atom, game):
    left_cross(atom, game)
    atom.visited = True
    adj_mol= []
    atom.x -= 1
    for a in atom.adj:
        if not a.visited:
            move_left(a, game)
    for m in game.free_molecules:
        if compare_pos(atom,m):
            adj_mol.append(m)
    for m in adj_mol:
        atom.adj.append(m)
        m.adj.append(atom)
        collect_molecules(m, game)
    adj_mol.clear()
    atom.visited = False

def move_right(atom, game):
    right_cross(atom, game)
    atom.visited = True
    adj_mol= []
    atom.x += 1
    for a in atom.adj:
        if not a.visited:
            move_right(a, game)
    for m in game.free_molecules:
        if compare_pos(atom,m):
            adj_mol.append(m)
    for m in adj_mol:
        atom.adj.append(m)
        m.adj.append(atom)
        collect_molecules(m, game)
    adj_mol.clear()
    atom.visited = False

def move_up(atom, game):
    up_cross(atom, game)
    atom.visited = True
    adj_mol= []
    atom.y -= 1
    for a in atom.adj:
        if not a.visited:
            move_up(a, game)
    for m in game.free_molecules:
        if compare_pos(atom,m):
            adj_mol.append(m)
    for m in adj_mol:
        atom.adj.append(m)
        m.adj.append(atom)
        collect_molecules(m, game)
    adj_mol.clear()
    atom.visited = False

def move_down(atom, game):
    down_cross(atom, game)
    atom.visited = True
    adj_mol= []
    atom.y += 1
    for a in atom.adj:
        if not a.visited:
            move_down(a, game)
    for m in game.free_molecules:
        if compare_pos(atom,m):
            adj_mol.append(m)
    for m in adj_mol:
        atom.adj.append(m)
        m.adj.append(atom)
        collect_molecules(m, game)
    adj_mol.clear()
    atom.visited = False

def left_cross(atom, game):
    atom.visited = True
    rem = None
    for cross in game.board.cross:
        if (atom.x,atom.y) == cross[1]:
            for a in atom.adj:
                if (a.x,a.y) == cross[3]:
                    rem = a
                else:
                    if not a.visited:
                        left_cross(a, game)
            if rem is not None:
                atom.adj.remove(rem)
                rem.adj.remove(atom)
                rem.conn_points+=1
                atom.conn_points+=1
                release_molecules(rem, game)
                rem = None      
        elif (atom.x,atom.y) == cross[3]:
            for a in atom.adj:
                if (a.x,a.y) == cross[1]:
                    rem = a
                else:
                    if not a.visited:
                        left_cross(a, game)
            if rem is not None:
                atom.adj.remove(rem)
                rem.adj.remove(atom)
                rem.conn_points+=1
                atom.conn_points+=1
                release_molecules(rem, game)
                rem = None
    atom.visited = False

def right_cross(atom, game):
    atom.visited = True
    rem = None
    for cross in game.board.cross:
        if (atom.x,atom.y) == cross[0]:
            for a in atom.adj:
                if (a.x,a.y) == cross[2]:
                    rem = a
                else:
                    if not a.visited:
                        right_cross(a, game)
            if rem is not None:
                atom.adj.remove(rem)
                rem.adj.remove(atom)
                rem.conn_points+=1
                atom.conn_points+=1
                release_molecules(rem, game)
                rem = None      
        elif (atom.x,atom.y) == cross[2]:
            for a in atom.adj:
                if (a.x,a.y) == cross[0]:
                    rem = a
                else:
                    if not a.visited:
                        right_cross(a, game)
            if rem is not None:
                atom.adj.remove(rem)
                rem.adj.remove(atom)
                rem.conn_points+=1
                atom.conn_points+=1
                release_molecules(rem, game)
                rem = None
    atom.visited = False

def up_cross(atom, game):
    atom.visited = True
    rem = None
    for cross in game.board.cross:
        if (atom.x,atom.y) == cross[2]:
            for a in atom.adj:
                if (a.x,a.y) == cross[3]:
                    rem = a
                else:
                    if not a.visited:
                        up_cross(a, game)
            if rem is not None:
                atom.adj.remove(rem)
                rem.adj.remove(atom)
                rem.conn_points+=1
                atom.conn_points+=1
                release_molecules(rem, game)
                rem = None      
        elif (atom.x,atom.y) == cross[3]:
            for a in atom.adj:
                if (a.x,a.y) == cross[2]:
                    rem = a
                else:
                    if not a.visited:
                        up_cross(a, game)
            if rem is not None:
                atom.adj.remove(rem)
                rem.adj.remove(atom)
                rem.conn_points+=1
                atom.conn_points+=1
                release_molecules(rem, game)
                rem = None
    atom.visited = False

def down_cross(atom, game):
    atom.visited = True
    rem = None
    for cross in game.board.cross:
        if (atom.x,atom.y) == cross[0]:
            for a in atom.adj:
                if (a.x,a.y) == cross[1]:
                    rem = a
                else:
                    if not a.visited:
                        down_cross(a, game)
            if rem is not None:
                atom.adj.remove(rem)
                rem.adj.remove(atom)
                rem.conn_points+=1
                atom.conn_points+=1
                release_molecules(rem, game)
                rem = None      
        elif (atom.x,atom.y) == cross[1]:
            for a in atom.adj:
                if (a.x,a.y) == cross[0]:
                    rem = a
                else:
                    if not a.visited:
                        down_cross(a, game)
            if rem is not None:
                atom.adj.remove(rem)
                rem.adj.remove(atom)
                rem.conn_points+=1
                atom.conn_points+=1
                release_molecules(rem, game)
                rem = None
    atom.visited = False

def release_molecules(mol, game):
    mol.visited = True
    mol.root_conn -= 1
    if mol.root_conn == 0:         
        game.free_molecules.append(mol)
        for m in mol.adj:
            if not m.visited:
                release_molecules(m, game)
    mol.visited = False

def collect_molecules(mol, game):
    mol.visited = True
    if mol in game.free_molecules:
        game.free_molecules.remove(mol)
        mol.root_conn += 1
    for m in mol.adj:
        if not m.visited:
            collect_molecules(m, game)
    mol.visited = False
