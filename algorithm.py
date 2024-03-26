import pygame
import sys
import game
import board
import molecules
#sys.setrecursionlimit(10000)

class State:
    def __init__(self, game_st):
        self.game = game_st
        self.visited = []
        self.path = []
        self.last_move = None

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

    # Run algorithm
    if alg == "dfs":
        if not dfs(state):
            return False

    # Show moves  
    for move in state.path:
        pygame.time.delay(500)
        window.fill((255, 255, 255))
        board.draw_board(window, game_st.board)
        molecules.draw(window, game_st.atom, game_st.free_molecules)
        pygame.display.update()
        move(game_st.atom, game_st)
    return True

def dfs(state):
        # Test objective
        if game.test_objective(state.game.atom, state.game.objective):
            return True

        state.visited.append((state.game.atom.x,state.game.atom.y))

        # Get possible moves
        possible_moves = []
        for (x,y) in [(-1,0),(1,0),(0,-1),(0,1)]:
            if game.can_move(x, y, state.game.atom, state.game):
                if (state.game.atom.x+x,state.game.atom.y+y) not in state.visited:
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
            free_molecules = state.game.free_molecules.copy()
            move(state.game.atom, state.game)
            game.molecular_bond(state.game.atom, state.game.free_molecules)

            # Refresh visited states ?
            """ if len(state.game.free_molecules) < len(free_molecules):
                state.visited.clear()
                if move==game.move_left:
                    state.visited.append((state.game.atom.x-1,state.game.atom.y))
                elif move==game.move_right:
                    state.visited.append((state.game.atom.x+1,state.game.atom.y))
                elif move==game.move_up:
                    state.visited.append((state.game.atom.x,state.game.atom.y-1))
                elif move==game.move_down:
                    state.visited.append((state.game.atom.x,state.game.atom.y+1))
            elif len(state.game.free_molecules) > len(free_molecules):
                state.visited.clear() """

            state.path.append(move)
            if dfs(state):
                return True
            """ else:
                undo_move(state.last_move) """ #after rotation? added free molecules? removed molecules? free molecules movement?
                
        state.visited.pop()
        if state.path:
            state.last_move = state.path.pop()
        return False
