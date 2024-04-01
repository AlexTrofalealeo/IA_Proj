""" game.py:
- Consists of the game logic, states and the level loop.
"""
import pygame
import sys
import board
import molecules
import algorithm
import main


""" Game class:
- Consists of the game state.

Args:
    - board: Board class object with the board elements.
    - molecule: Molecule class object controlled by the player.
    - free_atoms: list of Molecule class objects to be caught by the player.
    - all: list of all Molecule class objects (molecule + free_atoms).
    - objective: Molecule class object representing the final state.
    - bestScore: minimum possible number of moves to reach the objective.
"""
class Game:
    # Initializes a Game object
    def __init__(self):
        self.board = None
        self.molecule = None
        self.free_atoms = []
        self.all = []
        self.objective = None
        self.bestScore = 0

    # Builds level 1 Game object
    def build_level1(game):
        game.board = board.Board()
        game.board.build_board1()
        game.molecule = molecules.Molecule(3, 5, "H", 1)
        game.molecule.root_conn=-1
        game.free_atoms = [molecules.Molecule(5, 4, "O",2), molecules.Molecule(7, 3, "H")]
        game.all = [game.molecule] + game.free_atoms
        game.objective = molecules.Molecule(0,0,"H",0,[molecules.Molecule(0,0,"O",0,[molecules.Molecule(0,0,"H")])])
        game.bestScore = 8

    # Builds level 2 Game object
    def build_level2(game):
        game.board = board.Board()
        game.board.build_board2()
        game.molecule = molecules.Molecule(2, 3, "O", 2)
        game.molecule.root_conn=-1
        game.free_atoms = [molecules.Molecule(4, 3, "H"), molecules.Molecule(6, 3, "H")]
        game.all = [game.molecule] + game.free_atoms
        game.objective = molecules.Molecule(0,0,"O",0,[molecules.Molecule(0,0,"H"), molecules.Molecule(0,0,"H")])
        game.bestScore = 6

    # Builds level 3 Game object
    def build_level3(game):
        game.board = board.Board()
        game.board.build_board3()
        game.molecule = molecules.Molecule(2, 5, "H")
        game.molecule.root_conn=-1
        game.free_atoms = [molecules.Molecule(2, 3, "H"), molecules.Molecule(3, 6, "O", 2)]
        game.all = [game.molecule] + game.free_atoms
        game.objective = molecules.Molecule(0,0,"H",0,[molecules.Molecule(0,0,"O", 0, [molecules.Molecule(0,0,"H")])])
        game.bestScore = 10

    # Builds level 4 Game object
    def build_level4(game):
        game.board = board.Board()
        game.board.build_board4()
        game.molecule = molecules.Molecule(2, 4, "H")
        game.molecule.root_conn=-1
        game.free_atoms = [molecules.Molecule(3, 2, "H"), molecules.Molecule(5, 2, "H"), molecules.Molecule(5, 5, "N", 3)]
        game.all = [game.molecule] + game.free_atoms
        game.objective = molecules.Molecule(0,0,"H",0,[molecules.Molecule(0,0,"N", 0, [molecules.Molecule(0,0,"H"), molecules.Molecule(0,0,"H")])])
        game.bestScore = 13

    # Builds level 5 Game object
    def build_level5(game):
        game.board = board.Board()
        game.board.build_board5()
        game.molecule = molecules.Molecule(6, 3, "O", 2)
        game.molecule.root_conn=-1
        game.free_atoms = [molecules.Molecule(3, 4, "H"), molecules.Molecule(5, 6, "H")]
        game.all = [game.molecule] + game.free_atoms
        game.objective = molecules.Molecule(0,0,"O",0,[molecules.Molecule(0,0,"H"), molecules.Molecule(0,0,"H")])
        game.bestScore = 13

    # Builds level 6 Game object
    def build_level6(game):
        game.board = board.Board()
        game.board.build_board6()
        game.molecule = molecules.Molecule(2, 3, "N", 3)
        game.molecule.root_conn=-1
        game.free_atoms = [molecules.Molecule(3, 2, "H"), molecules.Molecule(3, 4, "H"), molecules.Molecule(6, 2, "H")]
        game.all = [game.molecule] + game.free_atoms
        game.objective = molecules.Molecule(0,0,"N",0,[molecules.Molecule(0,0,"H"),molecules.Molecule(0,0,"H"),molecules.Molecule(0,0,"H")])
        game.bestScore = 16

    # Builds level 7 Game object
    def build_level7(game):
        game.board = board.Board()
        game.board.build_board7()
        game.molecule = molecules.Molecule(2, 2, "H")
        game.molecule.root_conn=-1
        game.free_atoms = [molecules.Molecule(2, 5, "H"), molecules.Molecule(6, 2, "O", 2), molecules.Molecule(6, 5, "O", 2)]
        game.all = [game.molecule] + game.free_atoms
        game.objective = molecules.Molecule(0,0,"H",0,[molecules.Molecule(0,0,"O", 0,[molecules.Molecule(0,0,"O", 0,[molecules.Molecule(0,0,"H")])])])
        game.bestScore = 18   

""" Resets the visited state of atoms adjacent to the molecule argument
Args:
    - molecule: molecule to be reset
"""
def reset_visited(molecule):
    for x in molecule.adj:
        x.visited=False

""" Test whether the final state has been reached 
Args:
    - molecule: current state of the molecule
    - objective: final state of the molecule
Returns:
    - True if the objective has been reached and False otherwise
"""
def test_objective(molecule, objective):
    # Function to test objective in adjacent atoms
    def adjacent_test_objective(molecule, objective):
        val = False
        if molecule.name != objective.name or molecule.visited == True:
            return False
        if len(molecule.adj)-1 != len(objective.adj):
            return False
        for b in objective.adj:
            for a in molecule.adj:
                val = adjacent_test_objective(a, b)
                if val:
                    a.visited=True
                    break
            if not val:
                reset_visited(molecule)
                return False
        reset_visited(molecule)
        return True
    
    val = False
    if molecule.name != objective.name:
        return False
    if len(molecule.adj) != len(objective.adj):
        return False
    for b in objective.adj:
        for a in molecule.adj:
            val = adjacent_test_objective(a, b)
            if val:
                a.visited=True
                break
        if not val:
            reset_visited(molecule)
            return False
    reset_visited(molecule)
    return True

""" Game level loop 
Args:
    - window: pygame window
    - game: game state
Returns:
    - level score
"""
def play(window, game):
    countMoves = 0
    countHints = 0
    # Start clock
    clock = pygame.time.Clock()
    start_time = pygame.time.get_ticks()

    # Initialize stack of previous moves
    moves_stack = []

    while True:
        # Calculate elapsed time
        current_time = pygame.time.get_ticks()
        elapsed_time = current_time - start_time

        # Draw board
        window.fill((255, 255, 255))
        board.draw_board(window, game.board)
        molecules.draw(window, game.molecule, game.free_atoms)

        # Draw time
        board.draw_time(window, elapsed_time)
        clock.tick(60)

        pygame.display.update()
        
        # Test objective
        if test_objective(game.molecule, game.objective):
            return round(((game.bestScore/(countMoves+countHints)) * 100) / ((elapsed_time/1000)*0.2))
    
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    if can_move(-1, 0, game.molecule, game):
                        moves_stack.append([(a.x,a.y) for a in game.all])
                        move_left(game.molecule, game)
                        check_overlap("left", game.molecule, game)
                        countMoves+=1
                elif event.key == pygame.K_RIGHT:
                    if can_move(+1, 0, game.molecule, game):
                        moves_stack.append([(a.x,a.y) for a in game.all])
                        move_right(game.molecule, game)
                        check_overlap("right", game.molecule, game)
                        countMoves+=1
                elif event.key == pygame.K_UP:
                    if can_move(0, -1, game.molecule, game):
                        moves_stack.append([(a.x,a.y) for a in game.all])
                        move_up(game.molecule, game)
                        check_overlap("up", game.molecule, game)
                        countMoves+=1
                elif event.key == pygame.K_DOWN:
                    if can_move(0, 1, game.molecule, game):
                        moves_stack.append([(a.x,a.y) for a in game.all])
                        move_down(game.molecule, game)
                        check_overlap("down", game.molecule, game)
                        countMoves+=1
                elif event.key == pygame.K_u:
                    if len(moves_stack)==1:
                            last_move = moves_stack[0]
                            countMoves-=1
                    elif moves_stack:
                        last_move = moves_stack.pop()
                        countMoves-=1
                    else:
                        last_move = []
                    undo_move(game, last_move)
                elif event.key == pygame.K_r:
                    return 0
                elif event.key == pygame.K_h:
                    moves_stack.append([(a.x,a.y) for a in game.all])
                    state = algorithm.State(game)
                    algorithm.a_star(state)
                    undo_move(game, moves_stack[-1])
                    molecular_bond(game.molecule, game.free_atoms)
                    break_molecular_bond(game.molecule, game)
                    if state.path:
                        move=state.path[0]
                        move(game.molecule, game)
                        if move==move_left:
                            check_overlap("left", game.molecule, game)            
                        elif move==move_right:
                            check_overlap("right", game.molecule, game) 
                        elif move==move_up:
                            check_overlap("up", game.molecule, game) 
                        elif move==move_down:
                            check_overlap("down", game.molecule, game)
                        countMoves+=1
                        countHints+=1
                    else:
                        if len(moves_stack)==1:
                            last_move = moves_stack[0]
                            countMoves-=1
                            countHints+=1
                        elif moves_stack:
                            last_move = moves_stack.pop()
                            countMoves-=1
                            countHints+=1
                        else:
                            last_move = []
                        undo_move(game, last_move)
                elif event.key == pygame.K_e:
                    main.main()
                molecular_bond(game.molecule, game.free_atoms)
                break_molecular_bond(game.molecule, game)

""" Checks if the move is possible
Args:
    - x: horizontal movement value
    - y: vertical movement value
    - molecule: current state of the molecule
    - game: game state
Returns:
    - True if the move is possible and False otherwise
"""
def can_move(x, y, molecule, game):
    # Checks if each molecule only has one adjacent atom
    def single_adjacency(molecule):
        molecule.visited = True
        if len(molecule.adj)>2:
            molecule.visited=False
            return False
        for a in molecule.adj:
            if not a.visited:
                if not single_adjacency(a):
                    molecule.visited=False
                    return False
        molecule.visited=False
        return True
    
    molecule.visited = True
    #check border collisions
    if (molecule.x+x,molecule.y+y) not in game.board.valid_pos:
        molecule.visited = False
        return False
    #check free molecules push
    for m in game.free_atoms:
        if molecule.x+x == m.x and molecule.y+y == m.y:
            if not can_move(x, y, m, game):
                molecule.visited = False
                return False
    #check cut possibility
    rem = cut(x, y, molecule, game)
    #check rotation possibility
    if check_rotation(x,y,molecule,game):
        if molecule.root_conn==-1 and len(molecule.adj)>1:
                molecule.visited = False
                return False
        elif not single_adjacency(molecule):
            molecule.visited = False
            return False
        for a in molecule.adj:
            if (a.x+x,a.y+y) == (molecule.x,molecule.y):
                molecule.visited = False
                return False
        molecule.visited=True
    #test can_move with adjacent molecules
    else:
        for a in molecule.adj:
            if not a.visited and a not in rem:
                if not can_move(x, y, a, game):
                    molecule.visited = False
                    return False
    molecule.visited = False
    return True

""" Fixes the possible existence of overlapping atoms
Args:
    - dir: move direction
    - molecule: current state of the molecule
    - game: game state
"""
def check_overlap(dir, molecule, game):
    molecule.visited=True
    for m in game.free_atoms:
        if (molecule.x,molecule.y)==(m.x,m.y):
            if dir == "left":
                move_left(m, game)
            elif dir == "right":
                move_right(m, game)
            elif dir == "up":
                move_up(m, game)
            elif dir == "down":
                move_down(m, game)
    for a in molecule.adj:
        if not a.visited:
            check_overlap(dir, a, game)
    molecule.visited=False

""" Checks whether two atoms are in adjacent positions
Args:
    - mol1: first atom
    - mol2: second atom
Returns:
    - True if adjacent and False otherwise
"""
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

""" Bonds atoms in adjacent positions if possible
Args:
    - molecule: current state of the molecule
    - free_atoms: list of free atoms
"""
def molecular_bond(molecule, free_atoms):
    molecule.visited = True
    adj_mol = []
    for a in molecule.adj:
        if not a.visited:
            molecular_bond(a, free_atoms)
    for m in free_atoms:
        if compare_pos(molecule,m):
            if molecule.conn_points>0 and m.conn_points>0:
                molecule.conn_points -= 1
                m.conn_points -= 1
                adj_mol.append(m)
    for m in adj_mol:
        molecule.adj.append(m)
        m.adj.append(molecule)
        collect_molecules(m, free_atoms)
    adj_mol.clear()
    molecule.visited = False

""" Breaks bond between non adjacent atoms
Args:
    - molecule: current state of the molecule
    - game: game state
"""
def break_molecular_bond(molecule, game):
    molecule.visited = True
    adj_mol = []
    for a in molecule.adj:
        if not a.visited:
            if not compare_pos(molecule, a):
               adj_mol.append(a)
            break_molecular_bond(a, game)
    for m in adj_mol:
        molecule.adj.remove(m)
        m.adj.remove(molecule)
        m.conn_points+=1
        molecule.conn_points+=1
        release_molecules(m, game)
    adj_mol.clear()
    molecule.visited = False

""" Moves the molecule left
Args:
    - molecule: current state of the molecule
    - game: game state
"""    
def move_left(molecule, game):
    # Looks for a rotation
    if check_rotation(-1,0,molecule,game):
        rotate(molecule, (molecule.x-1,molecule.y))
        return
    
    # Looks for a cut
    for rem in cut(-1, 0, molecule, game):
        molecule.adj.remove(rem)
        rem.adj.remove(molecule)
        rem.conn_points+=1
        molecule.conn_points+=1
        release_molecules(rem, game)
    molecule.visited = True
    molecule.x -= 1

    # Moves adjacent atoms
    for a in molecule.adj:
        if not a.visited:
            move_left(a, game)
    molecule.visited = False

""" Moves the molecule right
Args:
    - molecule: current state of the molecule
    - game: game state
"""
def move_right(molecule, game):
    # Looks for a rotation
    if check_rotation(1,0,molecule,game):
        rotate(molecule, (molecule.x+1,molecule.y))
        return
    
    # Looks for a cut
    for rem in cut(1, 0, molecule, game):
        molecule.adj.remove(rem)
        rem.adj.remove(molecule)
        rem.conn_points+=1
        molecule.conn_points+=1
        release_molecules(rem, game)
    molecule.visited = True
    molecule.x += 1

    # Moves adjacent atoms
    for a in molecule.adj:
        if not a.visited:
            move_right(a, game)
    molecule.visited = False

""" Moves the molecule up
Args:
    - molecule: current state of the molecule
    - game: game state
"""
def move_up(molecule, game):
    # Looks for a rotation
    if check_rotation(0,-1,molecule,game):
        rotate(molecule, (molecule.x,molecule.y-1))
        return
    
    # Looks for a cut
    for rem in cut(0, -1, molecule, game):
        molecule.adj.remove(rem)
        rem.adj.remove(molecule)
        rem.conn_points+=1
        molecule.conn_points+=1
        release_molecules(rem, game)
    molecule.visited = True
    molecule.y -= 1

    # Moves adjacent atoms
    for a in molecule.adj:
        if not a.visited:
            move_up(a, game)
    molecule.visited = False

""" Moves the molecule down
Args:
    - molecule: current state of the molecule
    - game: game state
"""
def move_down(molecule, game):
    # Looks for a rotation
    if check_rotation(0,1,molecule,game):
        rotate(molecule, (molecule.x,molecule.y+1))
        return
    
    # Looks for a cut
    for rem in cut(0, 1, molecule, game):
        molecule.adj.remove(rem)
        rem.adj.remove(molecule)
        rem.conn_points+=1
        molecule.conn_points+=1
        release_molecules(rem, game)
    molecule.visited = True
    molecule.y += 1

    # Moves adjacent atoms
    for a in molecule.adj:
        if not a.visited:
            move_down(a, game)
    molecule.visited = False

""" Undoes a move
Args:
    - game: game state
    - all: positions to reset
"""
def undo_move(game, all):
    for i in range(0,len(all)):
        (game.all[i].x, game.all[i].y) = all[i]

""" Looks for a cut in the move
Args:
    - x: horizontal movement value
    - y: vertical movement value
    - molecule: current state of the molecule
    - game: game state
Returns;
    - list of atoms to cut
"""
def cut(x, y, molecule, game):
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
    rem = []
    for cross in game.board.cross:
        if (molecule.x,molecule.y) == cross[c1]:
            for a in molecule.adj:
                if (a.x,a.y) == cross[c2]:
                    rem.append(a)
        elif (molecule.x,molecule.y) == cross[c2]:
            for a in molecule.adj:
                if (a.x,a.y) == cross[c1]:
                    rem.append(a)
    return rem

""" Looks for a rotation in the move
Args:
    - x: horizontal movement value
    - y: vertical movement value
    - molecule: current state of the molecule
    - game: game state
Returns:
    - True if rotation exists and False otherwise
"""
def check_rotation(x, y, molecule, game):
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
        if (molecule.x,molecule.y) == circle[c1]:
            for a in molecule.adj:
                if (a.x,a.y) == circle[c2]:
                    return True
        elif (molecule.x,molecule.y) == circle[c2]:
            for a in molecule.adj:
                if (a.x,a.y) == circle[c1]:
                    return True
    return False

""" Moves the molecule with the rotation
Args:
    - molecule: current state of the molecule
    - pos: position to move to
"""
def rotate(molecule, pos):
    molecule.visited = True
    new_pos = (molecule.x,molecule.y)
    (molecule.x,molecule.y) = pos
    for a in molecule.adj:
        if not a.visited:
            rotate(a, new_pos)
            break
    molecule.visited = False
        
""" Frees a molecule
Args:
    - mol: molecule to be released
    - game: game state
"""
def release_molecules(mol, game):
    mol.visited = True
    mol.root_conn -= 1
    if mol.root_conn == 0:         
        game.free_atoms.append(mol)
        for m in mol.adj:
            if not m.visited:
                release_molecules(m, game)
    mol.visited = False

""" Collects a molecule
Args:
    - mol: molecule to be collected
    - free_atoms: list of free atoms
"""
def collect_molecules(mol, free_atoms):
    mol.visited = True
    if mol in free_atoms:
        free_atoms.remove(mol)
        mol.root_conn += 1
    for m in mol.adj:
        if not m.visited:
            collect_molecules(m, free_atoms)
    mol.visited = False
