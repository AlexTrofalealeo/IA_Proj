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

    window.fill((255, 255, 255))
    board.draw_board(window, game_st.board)
    molecules.draw(window, game_st.atom, game_st.free_molecules)
    pygame.display.update()

    # Start clock
    clock = pygame.time.Clock()
    start_time = pygame.time.get_ticks()
    delay_timer = 0
    
    # Run algorithm
    if alg == "dfs":
        if not dfs(state):
            return False
    elif alg == "bfs":
        if not bfs(state):
            return False
    elif alg == "ids":
        if not ids(state):
            return False
    elif alg == "greedy":
        if not greedy(state):
            return False
    
    # Main loop for showing moves
    for move in state.path:
        move(game_st.atom, game_st)
        if move == game.move_left:
            game.check_overlap("left", game_st.atom, game_st)            
        elif move == game.move_right:
            game.check_overlap("right", game_st.atom, game_st) 
        elif move == game.move_up:
            game.check_overlap("up", game_st.atom, game_st) 
        elif move == game.move_down:
            game.check_overlap("down", game_st.atom, game_st) 
        game.molecular_bond(game_st.atom, game_st.free_molecules)
        game.break_molecular_bond(game_st.atom, game_st)
        
        # Calculate elapsed time
        current_time = pygame.time.get_ticks()
        elapsed_time = current_time - start_time - delay_timer
        
        # Redraw board
        window.fill((255, 255, 255))
        board.draw_board(window, game_st.board)
        molecules.draw(window, game_st.atom, game_st.free_molecules)
        
        # Draw time
        board.draw_time(window, elapsed_time)
        pygame.display.update()
        clock.tick(60)
        
        # Delay for visualization
        pygame.time.delay(200)
        #delay_timer += 200
        
    return True

def dfs(state):
    # Test objective
    if game.test_objective(state.game.atom, state.game.objective):
        return True

    # Get possible moves
    possible_moves = []
    for (x,y) in [(-1,0),(1,0),(0,-1),(0,1)]:
        if game.can_move(x, y, state.game.atom, state.game):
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
        move(state.game.atom, state.game)
        if move==game.move_left:
            game.check_overlap("left", state.game.atom, state.game)            
        elif move==game.move_right:
            game.check_overlap("right", state.game.atom, state.game) 
        elif move==game.move_up:
            game.check_overlap("up", state.game.atom, state.game) 
        elif move==game.move_down:
            game.check_overlap("down", state.game.atom, state.game) 
        game.molecular_bond(state.game.atom, state.game.free_molecules)
        game.break_molecular_bond(state.game.atom, state.game)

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
                game.molecular_bond(state.game.atom, state.game.free_molecules)
                game.break_molecular_bond(state.game.atom, state.game)
        # Move rejected -> Undo
        else:
            if state.moves_stack:
                last_move = state.moves_stack.pop()
            else:
                last_move = []
            game.undo_move(state.game, last_move)
            game.molecular_bond(state.game.atom, state.game.free_molecules)
            game.break_molecular_bond(state.game.atom, state.game)

    if state.path:
        state.path.pop()
    return False


def bfs(state):
    # Add first state positions
    state.moves_stack = [[(a.x,a.y) for a in state.game.all]]
    
    queue = []
    for (x,y) in [(-1,0),(1,0),(0,-1),(0,1)]:
        if game.can_move(x, y, state.game.atom, state.game):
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
            move(state.game.atom, state.game)
            if move==game.move_left:
                game.check_overlap("left", state.game.atom, state.game)            
            elif move==game.move_right:
                game.check_overlap("right", state.game.atom, state.game) 
            elif move==game.move_up:
                game.check_overlap("up", state.game.atom, state.game) 
            elif move==game.move_down:
                game.check_overlap("down", state.game.atom, state.game) 
            game.molecular_bond(state.game.atom, state.game.free_molecules)
            game.break_molecular_bond(state.game.atom, state.game)

            # Add state positions
            state.moves_stack.append([(a.x,a.y) for a in state.game.all])

        # Test objective
        if game.test_objective(state.game.atom, state.game.objective):
            state.path = possible_moves
            return True

        # Get possible moves
        for (x,y) in [(-1,0),(1,0),(0,-1),(0,1)]:
            if game.can_move(x, y, state.game.atom, state.game):
                if x == -1:
                    # Move
                    game.move_left(state.game.atom, state.game)
                    game.check_overlap("left", state.game.atom, state.game)            
                    game.molecular_bond(state.game.atom, state.game.free_molecules)
                    game.break_molecular_bond(state.game.atom, state.game)

                    # Move accepted -> Proceed
                    if [(a.x,a.y) for a in state.game.all] not in state.moves_stack:
                        queue.append(possible_moves + [game.move_left])
                elif x == 1:
                    # Move
                    game.move_right(state.game.atom, state.game)
                    game.check_overlap("right", state.game.atom, state.game)            
                    game.molecular_bond(state.game.atom, state.game.free_molecules)
                    game.break_molecular_bond(state.game.atom, state.game)

                    # Move accepted -> Proceed
                    if [(a.x,a.y) for a in state.game.all] not in state.moves_stack:
                        queue.append(possible_moves + [game.move_right])
                elif y == -1:
                    # Move
                    game.move_up(state.game.atom, state.game)
                    game.check_overlap("up", state.game.atom, state.game)            
                    game.molecular_bond(state.game.atom, state.game.free_molecules)
                    game.break_molecular_bond(state.game.atom, state.game)

                    # Move accepted -> Proceed
                    if [(a.x,a.y) for a in state.game.all] not in state.moves_stack:
                        queue.append(possible_moves + [game.move_up])
                elif y == 1:
                    # Move
                    game.move_down(state.game.atom, state.game)
                    game.check_overlap("down", state.game.atom, state.game)            
                    game.molecular_bond(state.game.atom, state.game.free_molecules)
                    game.break_molecular_bond(state.game.atom, state.game)

                    # Move accepted -> Proceed
                    if [(a.x,a.y) for a in state.game.all] not in state.moves_stack:
                        queue.append(possible_moves + [game.move_down])
                
                game.undo_move(state.game, state.moves_stack[-1])
                game.molecular_bond(state.game.atom, state.game.free_molecules)
                game.break_molecular_bond(state.game.atom, state.game)

        game.undo_move(state.game, state.moves_stack[0])
        game.molecular_bond(state.game.atom, state.game.free_molecules)
        game.break_molecular_bond(state.game.atom, state.game)

        state.moves_stack = [state.moves_stack[0]]

    return False

def ids(state, depth=1):
    # Test objective
    if game.test_objective(state.game.atom, state.game.objective):
        return True

    # Get possible moves
    possible_moves = []
    for (x,y) in [(-1,0),(1,0),(0,-1),(0,1)]:
        if game.can_move(x, y, state.game.atom, state.game):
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
        move(state.game.atom, state.game)
        if move==game.move_left:
            game.check_overlap("left", state.game.atom, state.game)            
        elif move==game.move_right:
            game.check_overlap("right", state.game.atom, state.game) 
        elif move==game.move_up:
            game.check_overlap("up", state.game.atom, state.game) 
        elif move==game.move_down:
            game.check_overlap("down", state.game.atom, state.game) 
        game.molecular_bond(state.game.atom, state.game.free_molecules)
        game.break_molecular_bond(state.game.atom, state.game)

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
                    game.molecular_bond(state.game.atom, state.game.free_molecules)
                    game.break_molecular_bond(state.game.atom, state.game)
        # Move rejected -> Undo
        else:
            if state.moves_stack:
                last_move = state.moves_stack.pop()
            else:
                last_move = []
            game.undo_move(state.game, last_move)
            game.molecular_bond(state.game.atom, state.game.free_molecules)
            game.break_molecular_bond(state.game.atom, state.game)

    if state.path:
        state.path.pop()
    else:
        if ids(state, depth+1):
            return True
    return False


def greedy(state):
    print("comecou")
    if game.test_objective(state.game.atom, state.game.objective):
        return True
    for i in range(10):
        possible_moves = []
        for (x, y) in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            if game.can_move(x, y, state.game.atom, state.game):
                possible_moves.append((x, y))
        possible_moves.sort(key=lambda move: heuristic(state.game, move))
        print(possible_moves[0],possible_moves[1])

        # Verificar sobreposição e efetuar o movimento se não houver
        if possible_moves[0] == (-1, 0):
            game.check_overlap("left", state.game.atom, state.game)
            new_x = state.game.atom.x + possible_moves[0][0]
            new_y = state.game.atom.y + possible_moves[0][1]
            state.game.atom.x = new_x
            state.game.atom.y = new_y
            game.molecular_bond(state.game.atom, state.game.free_molecules)
            game.break_molecular_bond(state.game.atom, state.game)            
        elif possible_moves[0] == (1, 0):
            game.check_overlap("right", state.game.atom, state.game)
            new_x = state.game.atom.x + possible_moves[0][0]
            new_y = state.game.atom.y + possible_moves[0][1]
            state.game.atom.x = new_x
            state.game.atom.y = new_y
            game.molecular_bond(state.game.atom, state.game.free_molecules)
            game.break_molecular_bond(state.game.atom, state.game) 
        elif possible_moves[0] == (0, -1):
            game.check_overlap("up", state.game.atom, state.game)
            new_x = state.game.atom.x + possible_moves[0][0]
            new_y = state.game.atom.y + possible_moves[0][1]
            state.game.atom.x = new_x
            state.game.atom.y = new_y
            game.molecular_bond(state.game.atom, state.game.free_molecules)
            game.break_molecular_bond(state.game.atom, state.game) 
        elif possible_moves[0] == (0, 1):
            game.check_overlap("down", state.game.atom, state.game)
            new_x = state.game.atom.x + possible_moves[0][0]
            new_y = state.game.atom.y + possible_moves[0][1]
            state.game.atom.x = new_x
            state.game.atom.y = new_y
            game.molecular_bond(state.game.atom, state.game.free_molecules)
            game.break_molecular_bond(state.game.atom, state.game)

        # Se não houver sobreposição, efetuar o movimento e realizar as operações de ligação e quebra de moléculas
        else:
            # Verificar se o objetivo foi alcançado após o movimento
            if game.test_objective(state.game.atom, state.game.objective):
                return True
        # Nenhuma solução encontrada
    return False


def heuristic(game, move):
    new_x = game.atom.x + move[0]
    new_y = game.atom.y + move[1]
    print("entrou")
    distance_to_objective = math.sqrt(pow(new_x - game.free_molecules[0].x ,2) + pow(new_y - game.free_molecules[0].y,2))
    print(distance_to_objective)
    return distance_to_objective