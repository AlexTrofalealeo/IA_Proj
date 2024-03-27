import pygame
import sys
import game
import board
import molecules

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

            """ # Refresh visited states ?
            if len(state.game.free_molecules) < num_free_molecules:
                state.visited.clear()
                if move==game.move_left:
                    state.visited.append((state.game.atom.x-1,state.game.atom.y))
                elif move==game.move_right:
                    state.visited.append((state.game.atom.x+1,state.game.atom.y))
                elif move==game.move_up:
                    state.visited.append((state.game.atom.x,state.game.atom.y-1))
                elif move==game.move_down:
                    state.visited.append((state.game.atom.x,state.game.atom.y+1))
            elif len(state.game.free_molecules) > num_free_molecules:
                state.visited.clear()
            if (state.game.atom.x,state.game.atom.y) not in state.visited: """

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
