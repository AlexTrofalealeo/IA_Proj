import pygame
import game
import board
import molecules
import copy

class State:
    def __init__(self, game_st):
        self.game = game_st
        self.visited = []
        self.path = []
        self.last_move = None
        self.visited_positions = set()

def ai_solve(window, alg, init_game_st):
    state = State(init_game_st)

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

    if alg == "dfs":
        if not dfs(state):
            return False

    for move in state.path:
        pygame.time.delay(500)
        window.fill((255, 255, 255))
        board.draw_board(window, game_st.board)
        molecules.draw(window, game_st.atom, game_st.free_molecules)
        pygame.display.update()
        move(game_st.atom, game_st)
    return True

def dfs(state):
    if game.test_objective(state.game.atom, state.game.objective):
        return True

    state.visited_positions.add((state.game.atom.x, state.game.atom.y))

    possible_moves = []
    for (x, y) in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        new_x = state.game.atom.x + x
        new_y = state.game.atom.y + y

        if 0 <= new_x < state.game.board.width and 0 <= new_y < state.game.board.height:
            if game.can_move(x, y, state.game.atom, state.game):
                if (new_x, new_y) not in state.visited_positions:
                    if x == -1:
                        possible_moves.append(game.move_left)
                    elif x == 1:
                        possible_moves.append(game.move_right)
                    elif y == -1:
                        possible_moves.append(game.move_up)
                    elif y == 1:
                        possible_moves.append(game.move_down)

    for move in possible_moves:
        new_state = copy.deepcopy(state)
        free_molecules = new_state.game.free_molecules.copy()

        move(new_state.game.atom, new_state.game)
        game.molecular_bond(new_state.game.atom, new_state.game.free_molecules)
        new_state.path.append(move)

        if dfs(new_state):
            return True
    
    state.visited_positions.remove((state.game.atom.x, state.game.atom.y))

    print("Nenhuma solução encontrada.")
    return False