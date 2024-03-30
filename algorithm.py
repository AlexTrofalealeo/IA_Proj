""" algorithm.py:
- Consists of the game solving algorithms, AI game states and the AI level loop.
"""
import pygame
import game
import board
import molecules
import math

""" State class:
- Consists of the AI game state.

Args:
    - game: Game class object with the game state.
    - path: list of the moves performed to get to the objective.
    - moves_stack: list of positions already visited.
"""
class State:
    # Initializes a State object
    def __init__(self, game_st):
        self.game = game_st
        self.path = []
        self.moves_stack = []

""" AI game level loop 
Args:
    - window: pygame window
    - alg: algorithm to use
    - init_game_st: game state
Returns:
    - level score
"""
def ai_solve(window, alg, init_game_st):
    state = State(init_game_st)

    # Get initial game state -> drawing purposes
    game_st = game.Game()
    if init_game_st.board.level == 1:
        game_st.build_level1()
    elif init_game_st.board.level == 2:
        game_st.build_level2()
    elif init_game_st.board.level == 3:
        game_st.build_level3()
    elif init_game_st.board.level == 4:
        game_st.build_level4()
    elif init_game_st.board.level == 5:
        game_st.build_level5()
    elif init_game_st.board.level == 6:
        game_st.build_level6()
    elif init_game_st.board.level == 7:
        game_st.build_level7()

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
        
        # Delay for visualization (estimated time it takes for a human to press a key)
        pygame.time.delay(200)

    # Calculate elapsed time
    current_time = pygame.time.get_ticks()
    elapsed_time = current_time - start_time - delay_timer

    return round(((init_game_st.bestScore/len(state.path)) * 100) / ((elapsed_time/1000)*0.2))

""" Solves the game using the DFS (Depth-First Search) algorithm
Args:
    - state: AI game state
Returns:
    - True if the game was solved and False otherwise
"""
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

""" Solves the game using the BFS (Breadth-First Search) algorithm
Args:
    - state: AI game state
Returns:
    - True if the game was solved and False otherwise
"""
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

""" Solves the game using the IDS (Iterative Deepening Search) algorithm
Args:
    - state: AI game state
    - depth: search depth
Returns:
    - True if the game was solved and False otherwise
"""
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

""" Solves the game using the Greedy algorithm
Args:
    - state: AI game state
    - heuristicType: heuristic to be used
Returns:
    - True if the game was solved and False otherwise
"""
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

""" Solves the game using the A* algorithm
Args:
    - state: AI game state
    - heuristicType: heuristic to be used
Returns:
    - True if the game was solved and False otherwise
"""
def a_star(state,heuristicType="mst"):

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
    
""" Calculates an heuristic distance to the objective for the Greedy algorithm
Args:
    - state: AI game state
    - move: move to perform
    - heuristicType: heuristic to be used
Returns:
    - heuristic distance to the objective
"""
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

    # Choose heuristic
    if(heuristicType=="findNext"):
        min_dist = find_next(state.game.molecule, state.game.objective, state.game.free_atoms)
    elif(heuristicType=="mst"):
        min_dist = mst(state.game.molecule, state.game.objective, state.game.free_atoms)

    # Undo last move
    game.undo_move(state.game, last_move)
    game.molecular_bond(state.game.molecule, state.game.free_atoms)
    game.break_molecular_bond(state.game.molecule, state.game)
        
    return min_dist

""" Calculates an heuristic distance to the objective for the A* algorithm
Args:
    - state: AI game state
    - moves: moves to perform
    - heuristicType: heuristic to be used
Returns:
    - heuristic distance to the objective
"""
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

    # Choose heuristic
    if(heuristicType=="findNext"):
        min_dist = find_next(state.game.molecule, state.game.objective, state.game.free_atoms)
    elif(heuristicType=="mst"):
        min_dist = mst(state.game.molecule, state.game.objective, state.game.free_atoms)


    # Undo last move
    game.undo_move(state.game, last_move)
    game.molecular_bond(state.game.molecule, state.game.free_atoms)
    game.break_molecular_bond(state.game.molecule, state.game)
        
    return min_dist

""" Calculates the distance to the closest objective using the distance between two points formula
Args:
    - molecule: molecule to check objective
    - objective: final molecule state
    - free_atoms: list of free atoms
Returns:
    - distance to the closest objective
"""
def find_next(molecule, objective, free_atoms):
    if objective.adj:
        min_dist = math.inf
    else:
        min_dist = 0
    molecule.visited = True
    for o in objective.adj:
        val = False
        for a in molecule.adj:
            if o.name == a.name and not a.visited: # One objective found
                val = True
                new_min = find_next(a, o, free_atoms)
                if new_min < min_dist:
                    min_dist = new_min
                a.visited = True
                break
        if val == False:
            for free in free_atoms:
                if free.name == o.name:
                    # Calculate closest objective distance
                    new_min = math.sqrt(pow(molecule.x - free.x,2) + pow(molecule.y - free.y,2))
                    if new_min < min_dist:
                        min_dist = new_min
    
    molecule.visited = False
    game.reset_visited(molecule)
    return min_dist

""" Calculates the heuristic distance according to the distance to the global objective and the objectives already achieved
Args:
    - molecule: molecule to check objective
    - objective: final molecule state
    - free_atoms: list of free atoms
Returns:
    - distance to the global objective taking into account the objectives already achieved
"""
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
            if o.name == a.name and not a.visited: # One objective found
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
                    # Calculate global objective distance
                    new_min = abs(molecule.x - free.x) + abs(molecule.y - free.y) + mst(free, o, free_atoms)
                    if new_min < min_dist:
                        min_dist = new_min
    
    molecule.visited = False
    game.reset_visited(molecule)
    return min_dist - objectives_completed

