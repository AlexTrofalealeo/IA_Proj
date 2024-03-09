import pygame
import sys
import board
import molecules

class Game:
    def __init__(self):
        self.board = board.Board(0,0)
        self.atom = []
        self.free_molecules = []
        self.objective = []

def build_level1(window, game):
    game.board = board.draw_board1(window)
    game.atom = [molecules.Molecule(4, 4, "O", 2)]
    game.free_molecules = [molecules.Molecule(1, 1, "H"), molecules.Molecule(6, 6, "H")]
    game.objective = {"O":1, "H":2}
    return play(window, game)

def build_level2(window, game):
    game.board = board.draw_board2(window)
    game.atom = [molecules.Molecule(4, 4, "H")]
    game.free_molecules = [molecules.Molecule(2, 1, "H"), molecules.Molecule(4, 1, "H"), molecules.Molecule(1, 3, "N", 3)]
    game.objective = {"N":1, "H":3}
    return play(window, game)

def play(window, game):
    while True:
        if {atom.name: sum(1 for a in game.atom if a.name == atom.name) for atom in game.atom} == game.objective:
            return True
        window.fill((255, 255, 255))
        board.draw_board(window, game.board)
        molecules.draw_molecules(window, game.atom+game.free_molecules)
        pygame.display.update()
    
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    if can_move("left", game.board, game.atom, game.free_molecules):
                        adj_mol= []
                        for a in game.atom:
                            a.x -= 1
                        for x in game.atom:
                            for m in game.free_molecules:
                                if compare_pos(x,m):
                                    adj_mol.append(m)
                            for m in adj_mol:
                                game.atom.append(m)
                                game.free_molecules.remove(m)
                            adj_mol.clear()
                elif event.key == pygame.K_RIGHT:
                    if can_move("right", game.board, game.atom, game.free_molecules):
                        adj_mol= []
                        for a in game.atom:
                            a.x += 1
                        for x in game.atom:
                            for m in game.free_molecules:
                                if compare_pos(x,m):
                                    adj_mol.append(m)
                            for m in adj_mol:
                                game.atom.append(m)
                                game.free_molecules.remove(m)
                            adj_mol.clear()
                elif event.key == pygame.K_UP:
                    if can_move("up", game.board, game.atom, game.free_molecules):
                        adj_mol= []
                        for a in game.atom:
                            a.y -= 1
                        for x in game.atom:
                            for m in game.free_molecules:
                                if compare_pos(x,m):
                                    adj_mol.append(m)
                            for m in adj_mol:
                                game.atom.append(m)
                                game.free_molecules.remove(m)
                            adj_mol.clear()
                elif event.key == pygame.K_DOWN:
                    if can_move("down", game.board, game.atom, game.free_molecules):
                        adj_mol= []
                        for a in game.atom:
                            a.y += 1
                        for x in game.atom:
                            for m in game.free_molecules:
                                if compare_pos(x,m):
                                    adj_mol.append(m)
                            for m in adj_mol:
                                game.atom.append(m)
                                game.free_molecules.remove(m)
                            adj_mol.clear()

def compare_pos(mol1, mol2):
    if mol1.conn_points>0 and mol2.conn_points>0:
        if mol1.x==mol2.x+1 and mol1.y==mol2.y:
            mol1.conn_points -= 1
            mol2.conn_points -= 1
            mol2.right_conn = True
            mol1.left_conn = True
            return True
        elif mol1.x==mol2.x-1 and mol1.y==mol2.y:
            mol1.conn_points -= 1
            mol2.conn_points -= 1
            mol1.right_conn = True
            mol2.left_conn = True
            return True
        elif mol1.y==mol2.y+1 and mol1.x==mol2.x:
            mol1.conn_points -= 1
            mol2.conn_points -= 1
            mol1.top_conn = True
            mol2.bottom_conn = True
            return True
        elif mol1.y==mol2.y-1 and mol1.x==mol2.x:
            mol1.conn_points -= 1
            mol2.conn_points -= 1
            mol2.top_conn = True
            mol1.bottom_conn = True
            return True
    return False
    
def can_move(dir, board, atom, mol):
    if dir=="left":
        for a in atom:
            if (a.x-1,a.y) in board.border:
                return False
            else:
                for m in mol:
                    if a.x - 1 == m.x and a.y == m.y:
                        return False
    elif dir=="right":
        for a in atom:
            if (a.x+1,a.y) in board.border:
                return False
            else:
                for m in mol:
                    if a.x + 1 == m.x and a.y == m.y:
                        return False
    elif dir=="up":
        for a in atom:
            if (a.x,a.y-1) in board.border:
                return False
            else:
                for m in mol:
                    if a.x == m.x and a.y - 1 == m.y:
                        return False
    elif dir=="down":
        for a in atom:
            if (a.x,a.y+1) in board.border:
                return False
            else:
                for m in mol:
                    if a.x == m.x and a.y + 1 == m.y:
                        return False
    return True