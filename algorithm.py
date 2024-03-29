import pygame
import game
import board
import molecules
import math


class State:
    def __init__(self, game_st):
        self.game = game_st
        self.path = []
        self.moves_stack = []

def ai_solve(window, alg, init_game_st):
    state = State(init_game_st)

    # Get initial game state -> drawing purposes
    game_st = game.Game()
    if init_game_st.board.level == 1:
        game.build_level1(game_st)
    elif init_game_st.board.level == 2:
        game.build_level2(game_st)
    elif init_game_st.board.level == 3:
        game.build_level3(game_st)
    elif init_game_st.board.level == 4:
        game.build_level4(game_st)
    elif init_game_st.board.level == 5:
        game.build_level5(game_st)
    elif init_game_st.board.level == 6:
        game.build_level6(game_st)
    elif init_game_st.board.level == 7:
        game.build_level7(game_st)

    window.fill((255, 255, 255))
    board.draw_board(window, game_st.board)
    molecules.draw(window, game_st.molecule, game_st.free_atoms)
    pygame.display.update()

    # Start clock
    clock = pygame.time.Clock()
    start_time = pygame.time.get_ticks()
    delay_timer = 0
    
    # Run algorithm
    if alg == "dfs":
        if not dfs(state):
            return 0
    elif alg == "bfs":
        if not bfs(state):
            return 0
    elif alg == "ids":
        if not ids(state):
            return 0
    elif alg == "greedyfindNext":
        if not greedy(state,"findNext"):
            return 0
    elif alg == "greedymst":
        if not greedy(state,"mst"):
            return 0
    elif alg == "a*findNext":
        if not a_star(state,"findNext"):
            return 0
    elif alg == "a*mst":
        if not a_star(state,"mst"):
            return 0
    
    # Main loop for showing moves
    for move in state.path:
        move(game_st.molecule, game_st)
        if move == game.move_left:
            game.check_overlap("left", game_st.molecule, game_st)            
        elif move == game.move_right:
            game.check_overlap("right", game_st.molecule, game_st) 
        elif move == game.move_up:
            game.check_overlap("up", game_st.molecule, game_st) 
        elif move == game.move_down:
            game.check_overlap("down", game_st.molecule, game_st) 
        game.molecular_bond(game_st.molecule, game_st.free_atoms)
        game.break_molecular_bond(game_st.molecule, game_st)
        
        # Calculate elapsed time
        current_time = pygame.time.get_ticks()
        elapsed_time = current_time - start_time - delay_timer
        
        # Redraw board
        window.fill((255, 255, 255))
        board.draw_board(window, game_st.board)
        molecules.draw(window, game_st.molecule, game_st.free_atoms)
        
        # Draw time
        board.draw_time(window, elapsed_time)
        pygame.display.update()
        clock.tick(60)
        
        # Delay for visualization
        pygame.time.delay(200)
        #delay_timer += 200

    # Calculate elapsed time
    current_time = pygame.time.get_ticks()
    elapsed_time = current_time - start_time - delay_timer

    return round(((init_game_st.bestScore/len(state.path)) * 100) / ((elapsed_time/1000)*0.2))

def dfs(state):
    # Test objective
    if game.test_objective(state.game.molecule, state.game.objective):
        return True

    # Get possible moves
    possible_moves = []
    for (x,y) in [(-1,0),(1,0),(0,-1),(0,1)]:
        if game.can_move(x, y, state.game.molecule, state.game):
            if x == -1:
                possible_moves.append(game.move_left)
            elif x == 1:
                possible_moves.append(game.move_right)
            elif y == -1:
                possible_moves.append(game.move_up)
            elif y == 1:
                possible_moves.append(game.move_down)
    
    # Try possible moves
    for move in possible_moves:

        # Add previous state positions
        state.moves_stack.append([(a.x,a.y) for a in state.game.all])

        # Move
        move(state.game.molecule, state.game)
        if move==game.move_left:
            game.check_overlap("left", state.game.molecule, state.game)            
        elif move==game.move_right:
            game.check_overlap("right", state.game.molecule, state.game) 
        elif move==game.move_up:
            game.check_overlap("up", state.game.molecule, state.game) 
        elif move==game.move_down:
            game.check_overlap("down", state.game.molecule, state.game) 
        game.molecular_bond(state.game.molecule, state.game.free_atoms)
        game.break_molecular_bond(state.game.molecule, state.game)

        # Move accepted -> Proceed
        if [(a.x,a.y) for a in state.game.all] not in state.moves_stack:
            state.path.append(move)

            if dfs(state): # Success -> Objective found
                return True
            else: # Failure -> Undo last move
                if state.moves_stack:
                    last_move = state.moves_stack.pop()
                else:
                    last_move = []
                game.undo_move(state.game, last_move)
                game.molecular_bond(state.game.molecule, state.game.free_atoms)
                game.break_molecular_bond(state.game.molecule, state.game)
        # Move rejected -> Undo
        else:
            if state.moves_stack:
                last_move = state.moves_stack.pop()
            else:
                last_move = []
            game.undo_move(state.game, last_move)
            game.molecular_bond(state.game.molecule, state.game.free_atoms)
            game.break_molecular_bond(state.game.molecule, state.game)

    if state.path:
        state.path.pop()
    return False


def bfs(state):
    # Add first state positions
    state.moves_stack = [[(a.x,a.y) for a in state.game.all]]
    
    queue = []
    for (x,y) in [(-1,0),(1,0),(0,-1),(0,1)]:
        if game.can_move(x, y, state.game.molecule, state.game):
            if x == -1:
                queue.append([game.move_left])
            elif x == 1:
                queue.append([game.move_right])
            elif y == -1:
                queue.append([game.move_up])
            elif y == 1:
                queue.append([game.move_down])

    while queue:
        
        if len(queue)==1:
            possible_moves = queue.pop()
        else:
            possible_moves = queue[0]
            queue = queue[1:]


        for move in possible_moves:
            # Move
            move(state.game.molecule, state.game)
            if move==game.move_left:
                game.check_overlap("left", state.game.molecule, state.game)            
            elif move==game.move_right:
                game.check_overlap("right", state.game.molecule, state.game) 
            elif move==game.move_up:
                game.check_overlap("up", state.game.molecule, state.game) 
            elif move==game.move_down:
                game.check_overlap("down", state.game.molecule, state.game) 
            game.molecular_bond(state.game.molecule, state.game.free_atoms)
            game.break_molecular_bond(state.game.molecule, state.game)

            # Add state positions
            state.moves_stack.append([(a.x,a.y) for a in state.game.all])

        # Test objective
        if game.test_objective(state.game.molecule, state.game.objective):
            state.path = possible_moves
            return True

        # Get possible moves
        for (x,y) in [(-1,0),(1,0),(0,-1),(0,1)]:
            if game.can_move(x, y, state.game.molecule, state.game):
                if x == -1:
                    # Move
                    game.move_left(state.game.molecule, state.game)
                    game.check_overlap("left", state.game.molecule, state.game)            
                    game.molecular_bond(state.game.molecule, state.game.free_atoms)
                    game.break_molecular_bond(state.game.molecule, state.game)

                    # Move accepted -> Proceed
                    if [(a.x,a.y) for a in state.game.all] not in state.moves_stack:
                        queue.append(possible_moves + [game.move_left])
                elif x == 1:
                    # Move
                    game.move_right(state.game.molecule, state.game)
                    game.check_overlap("right", state.game.molecule, state.game)            
                    game.molecular_bond(state.game.molecule, state.game.free_atoms)
                    game.break_molecular_bond(state.game.molecule, state.game)

                    # Move accepted -> Proceed
                    if [(a.x,a.y) for a in state.game.all] not in state.moves_stack:
                        queue.append(possible_moves + [game.move_right])
                elif y == -1:
                    # Move
                    game.move_up(state.game.molecule, state.game)
                    game.check_overlap("up", state.game.molecule, state.game)            
                    game.molecular_bond(state.game.molecule, state.game.free_atoms)
                    game.break_molecular_bond(state.game.molecule, state.game)

                    # Move accepted -> Proceed
                    if [(a.x,a.y) for a in state.game.all] not in state.moves_stack:
                        queue.append(possible_moves + [game.move_up])
                elif y == 1:
                    # Move
                    game.move_down(state.game.molecule, state.game)
                    game.check_overlap("down", state.game.molecule, state.game)            
                    game.molecular_bond(state.game.molecule, state.game.free_atoms)
                    game.break_molecular_bond(state.game.molecule, state.game)

                    # Move accepted -> Proceed
                    if [(a.x,a.y) for a in state.game.all] not in state.moves_stack:
                        queue.append(possible_moves + [game.move_down])
                
                game.undo_move(state.game, state.moves_stack[-1])
                game.molecular_bond(state.game.molecule, state.game.free_atoms)
                game.break_molecular_bond(state.game.molecule, state.game)

        game.undo_move(state.game, state.moves_stack[0])
        game.molecular_bond(state.game.molecule, state.game.free_atoms)
        game.break_molecular_bond(state.game.molecule, state.game)

        state.moves_stack = [state.moves_stack[0]]

    return False

def ids(state, depth=1):
    # Test objective
    if game.test_objective(state.game.molecule, state.game.objective):
        return True

    # Get possible moves
    possible_moves = []
    for (x,y) in [(-1,0),(1,0),(0,-1),(0,1)]:
        if game.can_move(x, y, state.game.molecule, state.game):
            if x == -1:
                possible_moves.append(game.move_left)
            elif x == 1:
                possible_moves.append(game.move_right)
            elif y == -1:
                possible_moves.append(game.move_up)
            elif y == 1:
                possible_moves.append(game.move_down)
    
    # Try possible moves
    for move in possible_moves:

        # Add previous state positions
        state.moves_stack.append([(a.x,a.y) for a in state.game.all])

        # Move
        move(state.game.molecule, state.game)
        if move==game.move_left:
            game.check_overlap("left", state.game.molecule, state.game)            
        elif move==game.move_right:
            game.check_overlap("right", state.game.molecule, state.game) 
        elif move==game.move_up:
            game.check_overlap("up", state.game.molecule, state.game) 
        elif move==game.move_down:
            game.check_overlap("down", state.game.molecule, state.game) 
        game.molecular_bond(state.game.molecule, state.game.free_atoms)
        game.break_molecular_bond(state.game.molecule, state.game)

        # Move accepted -> Proceed
        if [(a.x,a.y) for a in state.game.all] not in state.moves_stack and len(state.path)<depth:
                state.path.append(move)

                if ids(state, depth): # Success -> Objective found
                    return True
                else: # Failure -> Undo last move
                    if state.moves_stack:
                        last_move = state.moves_stack.pop()
                    else:
                        last_move = []
                    game.undo_move(state.game, last_move)
                    game.molecular_bond(state.game.molecule, state.game.free_atoms)
                    game.break_molecular_bond(state.game.molecule, state.game)
        # Move rejected -> Undo
        else:
            if state.moves_stack:
                last_move = state.moves_stack.pop()
            else:
                last_move = []
            game.undo_move(state.game, last_move)
            game.molecular_bond(state.game.molecule, state.game.free_atoms)
            game.break_molecular_bond(state.game.molecule, state.game)

    if state.path:
        state.path.pop()
    else:
        if ids(state, depth+1):
            return True
    return False


def greedy(state,heuristicType):

    # Test objective
    if game.test_objective(state.game.molecule, state.game.objective):
        return True

    # Get possible moves
    possible_moves = []
    for (x, y) in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        if game.can_move(x, y, state.game.molecule , state.game):
            if x == -1:
                possible_moves.append(game.move_left)
            elif x == 1:
                possible_moves.append(game.move_right)
            elif y == -1:
                possible_moves.append(game.move_up)
            elif y == 1:
                possible_moves.append(game.move_down)
    
    possible_moves.sort(key=lambda move: heuristic(state, move,heuristicType))
    if not possible_moves:
        if state.path:
            state.path.pop()
        return False
    
    for move in possible_moves:

         # Add previous state positions
        state.moves_stack.append([(a.x,a.y) for a in state.game.all])

        # Move
        move(state.game.molecule, state.game)
        if move==game.move_left:
            game.check_overlap("left", state.game.molecule, state.game)            
        elif move==game.move_right:
            game.check_overlap("right", state.game.molecule, state.game) 
        elif move==game.move_up:
            game.check_overlap("up", state.game.molecule, state.game) 
        elif move==game.move_down:
            game.check_overlap("down", state.game.molecule, state.game) 
        game.molecular_bond(state.game.molecule, state.game.free_atoms)
        game.break_molecular_bond(state.game.molecule, state.game)

        # Move accepted -> Proceed
        if [(a.x,a.y) for a in state.game.all] not in state.moves_stack:
                state.path.append(move)

                if greedy(state,heuristicType): # Success -> Objective found
                    return True
                else: # Failure -> Undo last move
                    if state.moves_stack:
                        last_move = state.moves_stack.pop()
                    else:
                        last_move = []
                    game.undo_move(state.game, last_move)
                    game.molecular_bond(state.game.molecule, state.game.free_atoms)
                    game.break_molecular_bond(state.game.molecule, state.game)
        # Move rejected -> Undo
        else:
            if state.moves_stack:
                last_move = state.moves_stack.pop()
            else:
                last_move = []
            game.undo_move(state.game, last_move)
            game.molecular_bond(state.game.molecule, state.game.free_atoms)
            game.break_molecular_bond(state.game.molecule, state.game)
    
    if state.path:
        state.path.pop()
    return False

def a_star(state,heuristicType = "findNext"):

    # Add first state positions
    state.moves_stack = [([(a.x,a.y) for a in state.game.all],[])]
    
    queue = []
    for (x,y) in [(-1,0),(1,0),(0,-1),(0,1)]:
        if game.can_move(x, y, state.game.molecule, state.game):
            if x == -1:
                queue.append([game.move_left])
            elif x == 1:
                queue.append([game.move_right])
            elif y == -1:
                queue.append([game.move_up])
            elif y == 1:
                queue.append([game.move_down])

    while queue:
        if len(queue)==1:
            possible_moves = queue.pop()
        else:
            queue.sort(key=lambda moves: len(moves) + a_star_heuristic(state, moves,heuristicType))
            possible_moves = queue[0]
            queue = queue[1:]

        for i in range(0,len(possible_moves)):
            # Move
            possible_moves[i](state.game.molecule, state.game)
            if possible_moves[i]==game.move_left:
                game.check_overlap("left", state.game.molecule, state.game)            
            elif possible_moves[i]==game.move_right:
                game.check_overlap("right", state.game.molecule, state.game) 
            elif possible_moves[i]==game.move_up:
                game.check_overlap("up", state.game.molecule, state.game) 
            elif possible_moves[i]==game.move_down:
                game.check_overlap("down", state.game.molecule, state.game) 
            game.molecular_bond(state.game.molecule, state.game.free_atoms)
            game.break_molecular_bond(state.game.molecule, state.game)

            # Add state positions
            state.moves_stack.append(([(a.x,a.y) for a in state.game.all],possible_moves[:i+1]))

        # Test objective
        if game.test_objective(state.game.molecule, state.game.objective):
            state.path = possible_moves
            return True

        # Get possible moves
        for (x,y) in [(-1,0),(1,0),(0,-1),(0,1)]:
            if game.can_move(x, y, state.game.molecule, state.game):
                if x == -1:
                    # Move
                    game.move_left(state.game.molecule, state.game)
                    game.check_overlap("left", state.game.molecule, state.game)            
                    game.molecular_bond(state.game.molecule, state.game.free_atoms)
                    game.break_molecular_bond(state.game.molecule, state.game)

                    new_moves = possible_moves + [game.move_left]
                    found = False
                    for positions, moves in state.moves_stack:
                        if [(a.x,a.y) for a in state.game.all] == positions:
                            found = True
                            game.undo_move(state.game, state.moves_stack[0][0])
                            game.molecular_bond(state.game.molecule, state.game.free_atoms)
                            game.break_molecular_bond(state.game.molecule, state.game)
                            if len(new_moves) + a_star_heuristic(state, new_moves,heuristicType) < len(moves) + a_star_heuristic(state, moves,heuristicType):
                                if moves in queue:
                                    queue.remove(moves)
                                queue.append(new_moves)
                                moves = new_moves
                            break
                    if not found:
                        queue.append(new_moves)
                elif x == 1:
                    # Move
                    game.move_right(state.game.molecule, state.game)
                    game.check_overlap("right", state.game.molecule, state.game)            
                    game.molecular_bond(state.game.molecule, state.game.free_atoms)
                    game.break_molecular_bond(state.game.molecule, state.game)

                    new_moves = possible_moves + [game.move_right]
                    found = False
                    for positions, moves in state.moves_stack:
                        if [(a.x,a.y) for a in state.game.all] == positions:
                            found = True
                            game.undo_move(state.game, state.moves_stack[0][0])
                            game.molecular_bond(state.game.molecule, state.game.free_atoms)
                            game.break_molecular_bond(state.game.molecule, state.game)
                            if len(new_moves) + a_star_heuristic(state, new_moves,heuristicType) < len(moves) + a_star_heuristic(state, moves,heuristicType):
                                if moves in queue:
                                    queue.remove(moves)
                                queue.append(new_moves)
                                moves = new_moves
                            break
                    if not found:
                        queue.append(new_moves)
                elif y == -1:
                    # Move
                    game.move_up(state.game.molecule, state.game)
                    game.check_overlap("up", state.game.molecule, state.game)            
                    game.molecular_bond(state.game.molecule, state.game.free_atoms)
                    game.break_molecular_bond(state.game.molecule, state.game)

                    new_moves = possible_moves + [game.move_up]
                    found = False
                    for positions, moves in state.moves_stack:
                        if [(a.x,a.y) for a in state.game.all] == positions:
                            found = True
                            game.undo_move(state.game, state.moves_stack[0][0])
                            game.molecular_bond(state.game.molecule, state.game.free_atoms)
                            game.break_molecular_bond(state.game.molecule, state.game)
                            if len(new_moves) + a_star_heuristic(state, new_moves,heuristicType) < len(moves) + a_star_heuristic(state, moves,heuristicType):
                                if moves in queue:
                                    queue.remove(moves)
                                queue.append(new_moves)
                                moves = new_moves
                            break
                    if not found:
                        queue.append(new_moves)
                elif y == 1:
                    # Move
                    game.move_down(state.game.molecule, state.game)
                    game.check_overlap("down", state.game.molecule, state.game)            
                    game.molecular_bond(state.game.molecule, state.game.free_atoms)
                    game.break_molecular_bond(state.game.molecule, state.game)

                    new_moves = possible_moves + [game.move_down]
                    found = False
                    for positions, moves in state.moves_stack:
                        if [(a.x,a.y) for a in state.game.all] == positions:
                            found = True
                            game.undo_move(state.game, state.moves_stack[0][0])
                            game.molecular_bond(state.game.molecule, state.game.free_atoms)
                            game.break_molecular_bond(state.game.molecule, state.game)
                            if len(new_moves) + a_star_heuristic(state, new_moves,heuristicType) < len(moves) + a_star_heuristic(state, moves,heuristicType):
                                if moves in queue:
                                    queue.remove(moves)
                                queue.append(new_moves)
                                moves = new_moves
                            break
                    if not found:
                        queue.append(new_moves)
                
                game.undo_move(state.game, state.moves_stack[-1][0])
                game.molecular_bond(state.game.molecule, state.game.free_atoms)
                game.break_molecular_bond(state.game.molecule, state.game)

        game.undo_move(state.game, state.moves_stack[0][0])
        game.molecular_bond(state.game.molecule, state.game.free_atoms)
        game.break_molecular_bond(state.game.molecule, state.game)

    return False
    


def heuristic(state, move, heuristicType):
    last_move = [(a.x,a.y) for a in state.game.all]

    # Move
    move(state.game.molecule, state.game)
    if move==game.move_left:
        game.check_overlap("left", state.game.molecule, state.game)            
    elif move==game.move_right:
        game.check_overlap("right", state.game.molecule, state.game) 
    elif move==game.move_up:
        game.check_overlap("up", state.game.molecule, state.game) 
    elif move==game.move_down:
        game.check_overlap("down", state.game.molecule, state.game) 
    game.molecular_bond(state.game.molecule, state.game.free_atoms)
    game.break_molecular_bond(state.game.molecule, state.game)
    if(heuristicType=="findNext"):
        min_dist = find_next(state.game.molecule, state.game.objective, state.game.free_atoms)
    if(heuristicType=="mst"):
        min_dist = mst(state.game.molecule, state.game.objective, state.game.free_atoms)

    # Undo last move
    game.undo_move(state.game, last_move)
    game.molecular_bond(state.game.molecule, state.game.free_atoms)
    game.break_molecular_bond(state.game.molecule, state.game)
        
    return min_dist

def a_star_heuristic(state, moves, heuristicType):
    last_move = [(a.x,a.y) for a in state.game.all]

    for move in moves:
        # Move
        move(state.game.molecule, state.game)
        if move==game.move_left:
            game.check_overlap("left", state.game.molecule, state.game)            
        elif move==game.move_right:
            game.check_overlap("right", state.game.molecule, state.game) 
        elif move==game.move_up:
            game.check_overlap("up", state.game.molecule, state.game) 
        elif move==game.move_down:
            game.check_overlap("down", state.game.molecule, state.game) 
        game.molecular_bond(state.game.molecule, state.game.free_atoms)
        game.break_molecular_bond(state.game.molecule, state.game)

    if(heuristicType=="findNext"):
        min_dist = find_next(state.game.molecule, state.game.objective, state.game.free_atoms)
    if(heuristicType=="mst"):
        min_dist = mst(state.game.molecule, state.game.objective, state.game.free_atoms)


    # Undo last move
    game.undo_move(state.game, last_move)
    game.molecular_bond(state.game.molecule, state.game.free_atoms)
    game.break_molecular_bond(state.game.molecule, state.game)
        
    return min_dist

def find_next(molecule, objective, free_atoms):
    min_dist = math.inf
    molecule.visited = True
    for o in objective.adj:
        val = False
        for a in molecule.adj:
            if o.name == a.name and not a.visited:
                val = True
                new_min = find_next(a, o, free_atoms)
                if new_min < min_dist:
                    min_dist = new_min
                a.visited = True
                break
        if val == False:
            for free in free_atoms:
                if free.name == o.name:
                    #new_min = math.sqrt(pow(molecule.x - free.x,2) + pow(molecule.y - free.y,2))
                    new_min = abs(molecule.x - free.x) + abs(molecule.y - free.y)
                    if new_min < min_dist:
                        min_dist = new_min
    
    molecule.visited = False
    game.reset_visited(molecule)
    return min_dist

def mst(molecule, objective, free_atoms):
    if objective.adj:
        min_dist = math.inf
    else:
        min_dist = 0
    objectives_completed = 0
    molecule.visited = True
    for o in objective.adj:
        val = False
        for a in molecule.adj:
            if o.name == a.name and not a.visited:
                val = True
                objectives_completed+=1
                new_min = mst(a, o, free_atoms)
                if new_min < min_dist:
                    min_dist = new_min
                a.visited = True
                break
        if val == False:
            for free in free_atoms:
                if free.name == o.name:
                    new_min = abs(molecule.x - free.x) + abs(molecule.y - free.y) + mst(free, o, free_atoms)
                    if new_min < min_dist:
                        min_dist = new_min
    
    molecule.visited = False
    game.reset_visited(molecule)
    return min_dist - objectives_completed

