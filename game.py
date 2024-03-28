import pygame
import sys
import board
import molecules



class Game:
    def __init__(self):
        self.board = None
        self.atom = None
        self.free_molecules = []
        self.all = []
        self.objective = None


def reset_visited(atom):
    for x in atom.adj:
        x.visited=False

def test_objective(atom, objective):
    val = False
    if atom.name != objective.name:
        return False
    if len(atom.adj) != len(objective.adj):
        return False
    for b in objective.adj:
        for a in atom.adj:
            val = adjacent_test_objective(a, b)
            if val:
                a.visited=True
                break
        if not val:
            reset_visited(atom)
            return False
    reset_visited(atom)
    return True

def adjacent_test_objective(atom, objective):
    val = False
    if atom.name != objective.name or atom.visited == True:
        return False
    if len(atom.adj)-1 != len(objective.adj):
        return False
    for b in objective.adj:
        for a in atom.adj:
            val = adjacent_test_objective(a, b)
            if val:
                a.visited=True
                break
        if not val:
            reset_visited(atom)
            return False
    reset_visited(atom)
    return True

def build_level1(game):
    game.board = board.draw_board1()
    game.atom = molecules.Molecule(3, 5, "H", 1)
    game.atom.root_conn=-1
    game.free_molecules = [molecules.Molecule(5, 4, "O",2), molecules.Molecule(7, 3, "H")]
    game.all = [game.atom] + game.free_molecules
    game.objective = molecules.Molecule(0,0,"H",0,[molecules.Molecule(0,0,"O",0,[molecules.Molecule(0,0,"H")])])

def build_level2(game):
    game.board = board.draw_board2()
    game.atom = molecules.Molecule(2, 2, "O", 2)
    game.atom.root_conn=-1
    game.free_molecules = [molecules.Molecule(4, 2, "H"), molecules.Molecule(6, 2, "H")]
    game.all = [game.atom] + game.free_molecules
    game.objective = molecules.Molecule(0,0,"O",0,[molecules.Molecule(0,0,"H"), molecules.Molecule(0,0,"H")])

def build_level3(game):
    game.board = board.draw_board3()
    game.atom = molecules.Molecule(1, 4, "H")
    game.atom.root_conn=-1
    game.free_molecules = [molecules.Molecule(1, 2, "H"), molecules.Molecule(2, 5, "O", 2)]
    game.all = [game.atom] + game.free_molecules
    game.objective = molecules.Molecule(0,0,"H",0,[molecules.Molecule(0,0,"O", 0, [molecules.Molecule(0,0,"H")])])

def build_level4(game):
    game.board = board.draw_board4()
    game.atom = molecules.Molecule(1, 3, "H")
    game.atom.root_conn=-1
    game.free_molecules = [molecules.Molecule(2, 1, "H"), molecules.Molecule(4, 1, "H"), molecules.Molecule(4, 4, "N", 3)]
    game.all = [game.atom] + game.free_molecules
    game.objective = molecules.Molecule(0,0,"H",0,[molecules.Molecule(0,0,"N", 0, [molecules.Molecule(0,0,"H"), molecules.Molecule(0,0,"H")])])

def build_level5(game):
    game.board = board.draw_board5()
    game.atom = molecules.Molecule(5, 2, "O", 2)
    game.atom.root_conn=-1
    game.free_molecules = [molecules.Molecule(2, 3, "H"), molecules.Molecule(4, 5, "H")]
    game.all = [game.atom] + game.free_molecules
    game.objective = molecules.Molecule(0,0,"O",0,[molecules.Molecule(0,0,"H"), molecules.Molecule(0,0,"H")])

def play(window, game):

    # Start clock
    clock = pygame.time.Clock()
    start_time = pygame.time.get_ticks()

    # Initialize stack of previous moves
    moves_stack = [[(a.x,a.y) for a in game.all]]

    while True:
        # Calculate elapsed time
        current_time = pygame.time.get_ticks()
        elapsed_time = current_time - start_time

        # Draw board
        window.fill((255, 255, 255))
        board.draw_board(window, game.board)
        molecules.draw(window, game.atom, game.free_molecules)
        pygame.display.update()
        
        # Draw time
        board.draw_time(window, elapsed_time)
        pygame.display.update()
        clock.tick(60)

        # Test objective
        if test_objective(game.atom, game.objective):
            return True
    
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    if can_move(-1, 0, game.atom, game):
                        moves_stack.append([(a.x,a.y) for a in game.all])
                        move_left(game.atom, game)
                        check_overlap("left", game.atom, game)
                elif event.key == pygame.K_RIGHT:
                    if can_move(+1, 0, game.atom, game):
                        moves_stack.append([(a.x,a.y) for a in game.all])
                        move_right(game.atom, game)
                        check_overlap("right", game.atom, game)
                elif event.key == pygame.K_UP:
                    if can_move(0, -1, game.atom, game):
                        moves_stack.append([(a.x,a.y) for a in game.all])
                        move_up(game.atom, game)
                        check_overlap("up", game.atom, game)
                elif event.key == pygame.K_DOWN:
                    if can_move(0, 1, game.atom, game):
                        moves_stack.append([(a.x,a.y) for a in game.all])
                        move_down(game.atom, game)
                        check_overlap("down", game.atom, game)
                elif event.key == pygame.K_u:
                    if moves_stack:
                        last_move = moves_stack.pop()
                    else:
                        last_move = []
                    undo_move(game, last_move)
                elif event.key == pygame.K_r:
                    return False
                molecular_bond(game.atom, game.free_molecules)
                break_molecular_bond(game.atom, game)

def can_move(x, y, atom, game):
    atom.visited = True
    #check border collisions
    if (atom.x+x,atom.y+y) not in game.board.valid_pos:
        atom.visited = False
        return False
    #check free molecules push
    for m in game.free_molecules:
        if atom.x+x == m.x and atom.y+y == m.y:
            if not can_move(x, y, m, game):
                atom.visited = False
                return False
    #check rotation possibility
    if check_rotation(x,y,atom,game):
        if atom.root_conn==-1 and len(atom.adj)>1:
                atom.visited = False
                return False
        elif not single_adjacency(atom):
            atom.visited = False
            return False
        atom.visited=True
    #test can_move with adjacent molecules
    for a in atom.adj:
        if not a.visited:
            if not can_move(x, y, a, game):
                atom.visited = False
                return False
    atom.visited = False
    return True

def single_adjacency(atom):
    atom.visited = True
    if len(atom.adj)>2:
        atom.visited=False
        return False
    for a in atom.adj:
        if not a.visited:
            if not single_adjacency(a):
                atom.visited=False
                return False
    atom.visited=False
    return True

def check_overlap(dir, atom, game):
    atom.visited=True
    for m in game.free_molecules:
        if (atom.x,atom.y)==(m.x,m.y):
            if dir == "left":
                move_left(m, game)
            elif dir == "right":
                move_right(m, game)
            elif dir == "up":
                move_up(m, game)
            elif dir == "down":
                move_down(m, game)
    for a in atom.adj:
        if not a.visited:
            check_overlap(dir, a, game)
    atom.visited=False

def compare_pos(mol1, mol2):
    if mol1.x==mol2.x+1 and mol1.y==mol2.y:
        return True
    elif mol1.x==mol2.x-1 and mol1.y==mol2.y:
        return True
    elif mol1.y==mol2.y+1 and mol1.x==mol2.x:
        return True
    elif mol1.y==mol2.y-1 and mol1.x==mol2.x:
        return True
    return False

def molecular_bond(atom, free_molecules):
    atom.visited = True
    adj_mol = []
    for a in atom.adj:
        if not a.visited:
            molecular_bond(a, free_molecules)
    for m in free_molecules:
        if compare_pos(atom,m):
            if atom.conn_points>0 and m.conn_points>0:
                atom.conn_points -= 1
                m.conn_points -= 1
                adj_mol.append(m)
    for m in adj_mol:
        atom.adj.append(m)
        m.adj.append(atom)
        collect_molecules(m, free_molecules)
    adj_mol.clear()
    atom.visited = False

def break_molecular_bond(atom, game):
    atom.visited = True
    adj_mol = []
    for a in atom.adj:
        if not a.visited:
            if not compare_pos(atom, a):
               adj_mol.append(a)
            break_molecular_bond(a, game)
    for m in adj_mol:
        atom.adj.remove(m)
        m.adj.remove(atom)
        m.conn_points+=1
        atom.conn_points+=1
        release_molecules(m, game)
    adj_mol.clear()
    atom.visited = False
        
def move_left(atom, game):
    if check_rotation(-1,0,atom,game):
        rotate(atom, (atom.x-1,atom.y))
        return
    cut("left", atom, game)
    atom.visited = True
    atom.x -= 1
    for a in atom.adj:
        if not a.visited:
            move_left(a, game)
    atom.visited = False

def move_right(atom, game):
    if check_rotation(1,0,atom,game):
        rotate(atom, (atom.x+1,atom.y))
        return
    cut("right", atom, game)
    atom.visited = True
    atom.x += 1
    for a in atom.adj:
        if not a.visited:
            move_right(a, game)
    atom.visited = False

def move_up(atom, game):
    if check_rotation(0,-1,atom,game):
        rotate(atom, (atom.x,atom.y-1))
        return
    cut("up", atom, game)
    atom.visited = True
    atom.y -= 1
    for a in atom.adj:
        if not a.visited:
            move_up(a, game)
    atom.visited = False

def move_down(atom, game):
    if check_rotation(0,1,atom,game):
        rotate(atom, (atom.x,atom.y+1))
        return
    cut("down", atom, game)
    atom.visited = True
    atom.y += 1
    for a in atom.adj:
        if not a.visited:
            move_down(a, game)
    atom.visited = False

def undo_move(game, all):
    for i in range(0,len(all)):
        (game.all[i].x, game.all[i].y) = all[i]

def cut(dir, atom, game):
    if dir=="left": #left
        c1=1
        c2=3
    elif dir=="right": #right
        c1=0
        c2=2
    elif dir=="up": #up
        c1=2
        c2=3
    elif dir=="down": #down
        c1=0
        c2=1
    atom.visited = True
    rem = None
    for cross in game.board.cross:
        if (atom.x,atom.y) == cross[c1]:
            for a in atom.adj:
                if (a.x,a.y) == cross[c2]:
                    rem = a
                else:
                    if not a.visited:
                        cut(dir, a, game)
            if rem is not None:
                atom.adj.remove(rem)
                rem.adj.remove(atom)
                rem.conn_points+=1
                atom.conn_points+=1
                release_molecules(rem, game)
                rem = None      
        elif (atom.x,atom.y) == cross[c2]:
            for a in atom.adj:
                if (a.x,a.y) == cross[c1]:
                    rem = a
                else:
                    if not a.visited:
                        cut(dir, a, game)
            if rem is not None:
                atom.adj.remove(rem)
                rem.adj.remove(atom)
                rem.conn_points+=1
                atom.conn_points+=1
                release_molecules(rem, game)
                rem = None
    atom.visited = False

def check_rotation(x, y, atom, game):
    if x==-1: #left
        c1=1
        c2=3
    elif x==1: #right
        c1=0
        c2=2
    elif y==-1: #up
        c1=2
        c2=3
    elif y==1: #down
        c1=0
        c2=1
    for circle in game.board.circle:
        if (atom.x,atom.y) == circle[c1]:
            for a in atom.adj:
                if (a.x,a.y) == circle[c2]:
                    return True
        elif (atom.x,atom.y) == circle[c2]:
            for a in atom.adj:
                if (a.x,a.y) == circle[c1]:
                    return True
    return False

def rotate(atom, pos):
    atom.visited = True
    new_pos = (atom.x,atom.y)
    (atom.x,atom.y) = pos
    for a in atom.adj:
        if not a.visited:
            rotate(a, new_pos)
            break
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

def collect_molecules(mol, free_molecules):
    mol.visited = True
    if mol in free_molecules:
        free_molecules.remove(mol)
        mol.root_conn += 1
    for m in mol.adj:
        if not m.visited:
            collect_molecules(m, free_molecules)
    mol.visited = False