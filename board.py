
import pygame

SQUARE_SIZE = 80
GRAY = (240,240,240)
BLUE = (3,146,255)
LIGHT_BLUE = (173, 216, 230)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
LIGHT_RED = (255,129,115)
GREEN = (0, 213, 0)
YELLOW = (255,209,82) 
BLACK = (44, 46, 46)
CYAN = (40,204,153)
DARKER_GREEN = (95,177,93)

class Board:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.border = []
        self.valid_pos = []
        self.cross = []
        self.circle = []
        self.plus = []
        self.level = 0
        
def draw_cross(window, i, j):
    pygame.draw.line(window, RED, ((i - 0.1) * SQUARE_SIZE, j * SQUARE_SIZE), ((i + 0.1) * SQUARE_SIZE, j * SQUARE_SIZE), 5)
    pygame.draw.line(window, RED, (i * SQUARE_SIZE, (j - 0.1) * SQUARE_SIZE), (i * SQUARE_SIZE, (j + 0.1) * SQUARE_SIZE), 5)

def draw_circle(window, i, j):
    pygame.draw.circle(window, BLUE, (i*SQUARE_SIZE,j*SQUARE_SIZE) ,0.2*SQUARE_SIZE/2, 6)

def draw_plus(window, i, j):
    pygame.draw.circle(window, GREEN, (i*SQUARE_SIZE,j*SQUARE_SIZE) ,0.3*SQUARE_SIZE/2, 8)
    pygame.draw.line(window, WHITE, ((i - 0.1) * SQUARE_SIZE, j * SQUARE_SIZE), ((i + 0.1) * SQUARE_SIZE, j * SQUARE_SIZE), 5)
    pygame.draw.line(window, WHITE, (i * SQUARE_SIZE, (j - 0.1) * SQUARE_SIZE), (i * SQUARE_SIZE, (j + 0.1) * SQUARE_SIZE), 5)

def draw_board1():
    board = Board(9, 9)
    board.valid_pos = [                      (5,1), (6,1), (7,1), (8,1), 
                                             (5,2), (6,2), (7,2), (8,2), 
                        (2,3), (3,3), (4,3), (5,3),        (7,3), (8,3), 
                        (2,4), (3,4), (4,4), (5,4),        (7,4), (8,4), 
                        (2,5), (3,5), (4,5), (5,5), (6,5), (7,5), (8,5), 
                        (2,6), (3,6), (4,6), (5,6)]
    
    #board.plus = [[(4,3), (5,3),
    #               (4,4), (5,4)],]
    board.level=1
    return board

def draw_board2():
    board = Board(8, 5)

    board.valid_pos = [                      (4,1),(5,1),(6,1),
                               (2,2), (3,2), (4,2),(5,2),(6,2),(7,2),
                                             (4,3),(5,3),(6,3)]
    
    board.level=2
    return board

def draw_board3():
    board = Board(7, 7)

    board.valid_pos = [ (1,1), (2,1), (3,1),
                        (1,2), (2,2), (3,2),
                                      (3,3),
                        (1,4), (2,4), (3,4), (4,4),
                        (1,5), (2,5), (3,5), (4,5)]
    
    board.circle = [[(2,4), (3,4),
                     (2,5), (3,5)]]

    board.level=3
    return board

def draw_board4():
    board = Board(5, 5)
    board.valid_pos = [        (2,1), (3,1), (4,1), 
                                      (3,2), 
                        (1,3), (2,3), (3,3), (4,3), (5,3),
                        (1,4), (2,4), (3,4), (4,4), (5,4) ]
    board.cross = [[(4,3), (5,3),
                    (4,4), (5,4)]]
    board.level=4
    return board

def draw_board5():
    board = Board(7, 7)
    board.valid_pos = [             (4,1),(5,1),(6,1),
                                    (4,2),(5,2),(6,2),
                        (2,3),(3,3),(4,3),(5,3),(6,3),
                                    (4,4),
                                    (4,5)]
    board.circle = [[(5,1), (6,1),
                     (5,2), (6,2)]]
    board.level=5
    return board

def draw_board6():
    board = Board(8, 5)
    board.valid_pos = [ (1,1),(2,1),(3,1),      (5,1),
                        (1,2),(2,2),(3,2),(4,2),(5,2),(6,2),
                        (1,3),(2,3),(3,3)]
    
    board.cross = [[(1,1), (2,1),
                     (1,2), (2,2)],
                     [(1,2), (2,2),
                     (1,3), (2,3)],
                     [(2,1), (3,1),
                     (2,2), (3,2)],
                     [(2,2), (3,2),
                     (2,3), (3,3)],]
    board.level=6
    return board

def draw_board7():
    board = Board(7, 6)
    board.valid_pos = [ (1,1),(2,1),(3,1),(4,1),(5,1),
                                    (3,2),
                                    (3,3),
                        (1,4),(2,4),(3,4),(4,4),(5,4)]
    
    board.circle = [[(2,1), (3,1),
                     (2,2), (3,2)],
                     [(3,1), (4,1),
                     (3,2), (4,2)],
                     [(2,3), (3,3),
                     (2,4), (3,4)],
                     [(3,3), (4,3),
                     (3,4), (4,4)],]
    board.level=7
    return board

def draw_board(window, board):
    for i in range(window.get_width() // SQUARE_SIZE):
        for j in range(window.get_height() // SQUARE_SIZE):
            if (i,j) in board.valid_pos:
                color = GRAY
            elif any((i+x,j+y) in board.valid_pos for x in range(-1,2) for y in range(-1,2)):
                if (board.level == 1): color = YELLOW
                if (board.level == 2): color = LIGHT_RED
                if (board.level == 3): color = LIGHT_BLUE
                if (board.level == 4): color = BLACK
                if (board.level == 5): color = DARKER_GREEN
                if (board.level == 6): color = CYAN
                if (board.level == 7): color = (220, 186, 219)
                board.border.append((i, j))
            else:
                color = WHITE
            pygame.draw.rect(window, color, (i * SQUARE_SIZE, j * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
            pygame.draw.rect(window, WHITE, (i * SQUARE_SIZE, j * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE), 1)
            for c in board.circle:
                if (i,j) == c[-1]:
                    draw_circle(window,i,j)
            for c in board.cross:
                if (i,j) == c[-1]:
                    draw_cross(window,i,j)
            for c in board.plus:
                if (i,j) == c[-1]:
                    draw_plus(window,i,j)

    # Print controls
    font = pygame.font.Font(None, 30)
    text = font.render("Arrows: MOVE", True, BLACK)
    text_rect = text.get_rect(center=(window.get_width()-100, window.get_height() - 80))
    window.blit(text, text_rect)
    text = font.render("u: UNDO", True, BLACK)
    text_rect = text.get_rect(center=(window.get_width()-100, window.get_height() - 60))
    window.blit(text, text_rect)
    text = font.render("r: RESET", True, BLACK)
    text_rect = text.get_rect(center=(window.get_width()-100, window.get_height() - 40))
    window.blit(text, text_rect)
    text = font.render("h: HINT", True, BLACK)
    text_rect = text.get_rect(center=(window.get_width()-100, window.get_height() - 20))
    window.blit(text, text_rect)

def draw_time(window, time):
    font = pygame.font.Font(None, 36)
    text = font.render(f"Time: {time} ms", True, BLACK)
    text_rect = text.get_rect(center=(window.get_width()-100, 50))
    window.blit(text, text_rect)
    
