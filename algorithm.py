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