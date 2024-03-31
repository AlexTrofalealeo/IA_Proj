""" board.py:
- Consists of the board object and board drawing.
"""
import pygame

# Constants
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
DARKER_GREY = (144,144,144)

""" Board class:
- Consists of the board and its elements.

Args:
    - width: board width.
    - height: board height.
    - border: board border.
    - valid_pos: board valid positions.
    - cross: list of the cross element positions.
    - circle: list of the circle element positions.
    - level: board level.
"""
class Board:
    # Initializes a Board object
    def __init__(self, width=0, height=0):
        self.width = width
        self.height = height
        self.border = []
        self.valid_pos = []
        self.cross = []
        self.circle = []
        self.level = 0
    
    # Builds level 1 Board object
    def build_board1(board):
        board.valid_pos = [                      (5,1), (6,1), (7,1), (8,1), 
                                                 (5,2), (6,2), (7,2), (8,2), 
                            (2,3), (3,3), (4,3), (5,3),        (7,3), (8,3), 
                            (2,4), (3,4), (4,4), (5,4),        (7,4), (8,4), 
                            (2,5), (3,5), (4,5), (5,5), (6,5), (7,5), (8,5), 
                            (2,6), (3,6), (4,6), (5,6)]
        
        board.level=1

    # Builds level 2 Board object
    def build_board2(board):
        board.valid_pos = [               (4,2),(5,2),(6,2),
                            (2,3), (3,3), (4,3),(5,3),(6,3),(7,3),
                                          (4,4),(5,4),(6,4)]
        
        board.level=2

    # Builds level 3 Board object
    def build_board3(board):
        board.valid_pos = [ (2,2), (3,2), (4,2),
                            (2,3), (3,3), (4,3),
                                          (4,4),
                            (2,5), (3,5), (4,5), (5,5),
                            (2,6), (3,6), (4,6), (5,6)]
        
        board.circle = [[(3,5), (4,5),
                        (3,6), (4,6)]]

        board.level=3

    # Builds level 4 Board object
    def build_board4(board):
        board.valid_pos = [        (3,2), (4,2), (5,2), 
                                          (4,3), 
                            (2,4), (3,4), (4,4), (5,4), (6,4),
                            (2,5), (3,5), (4,5), (5,5), (6,5) ]
        board.cross = [[(5,4), (6,4),
                        (5,5), (6,5)]]
        board.level=4

    # Builds level 5 Board object
    def build_board5(board):
        board.valid_pos = [             (5,2),(6,2),(7,2),
                                        (5,3),(6,3),(7,3),
                            (3,4),(4,4),(5,4),(6,4),(7,4),
                                        (5,5),
                                        (5,6)]
        board.circle = [[(6,2), (7,2),
                        (6,3), (7,3)]]
        board.level=5

    # Builds level 6 Board object
    def build_board6(board):
        board.valid_pos = [ (2,2),(3,2),(4,2),      (6,2),
                            (2,3),(3,3),(4,3),(5,3),(6,3),(7,3),
                            (2,4),(3,4),(4,4)]
        
        board.cross = [[(2,2), (3,2),
                        (2,3), (3,3)],
                        [(2,3), (3,3),
                        (2,4), (3,4)],
                        [(3,2), (4,2),
                        (3,3), (4,3)],
                        [(3,3), (4,3),
                        (3,4), (4,4)],]
        board.level=6

    # Builds level 7 Board object
    def build_board7(board):
        board.valid_pos = [ (2,2),(3,2),(4,2),(5,2),(6,2),
                                        (4,3),
                                        (4,4),
                            (2,5),(3,5),(4,5),(5,5),(6,5)]
        
        board.circle = [[(3,2), (4,2),
                        (3,3), (4,3)],
                        [(4,2), (5,2),
                        (4,3), (5,3)],
                        [(3,4), (4,4),
                        (3,5), (4,5)],
                        [(4,4), (5,4),
                        (4,5), (5,5)],]
        board.level=7

""" Draws the cross element
Args:
    - window: pygame window
    - i: horizontal position
    - j: vertical position
"""   
def draw_cross(window, i, j):
    pygame.draw.line(window, RED, ((i - 0.1) * SQUARE_SIZE, j * SQUARE_SIZE), ((i + 0.1) * SQUARE_SIZE, j * SQUARE_SIZE), 5)
    pygame.draw.line(window, RED, (i * SQUARE_SIZE, (j - 0.1) * SQUARE_SIZE), (i * SQUARE_SIZE, (j + 0.1) * SQUARE_SIZE), 5)

""" Draws the circle element
Args:
    - window: pygame window
    - i: horizontal position
    - j: vertical position
"""  
def draw_circle(window, i, j):
    pygame.draw.circle(window, BLUE, (i*SQUARE_SIZE,j*SQUARE_SIZE) ,0.2*SQUARE_SIZE/2, 6)

""" Draws the board
Args:
    - window: pygame window
    - board: Board class object to be drawn
""" 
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
                if (board.level == 7): color = DARKER_GREY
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

    # Print controls
    font = pygame.font.Font(None, 30)
    text = font.render("Arrows: MOVE", True, BLACK)
    text_rect = text.get_rect(center=(window.get_width()-100, window.get_height() - 140))
    window.blit(text, text_rect)
    text = font.render("u: UNDO", True, BLACK)
    text_rect = text.get_rect(center=(window.get_width()-100, window.get_height() - 110))
    window.blit(text, text_rect)
    text = font.render("r: RESET", True, BLACK)
    text_rect = text.get_rect(center=(window.get_width()-100, window.get_height() - 80))
    window.blit(text, text_rect)
    text = font.render("h: HINT", True, BLACK)
    text_rect = text.get_rect(center=(window.get_width()-100, window.get_height() - 50))
    window.blit(text, text_rect)
    text = font.render("e: EXIT", True, BLACK)
    text_rect = text.get_rect(center=(window.get_width()-100, window.get_height() - 20))
    window.blit(text, text_rect)

""" Prints the game time
Args:
    - window: pygame window
    - time: game time
""" 
def draw_time(window, time):
    font = pygame.font.Font(None, 36)
    text = font.render(f"Time: {time} ms", True, BLACK)
    text_rect = text.get_rect(center=(window.get_width()-100, 50))
    window.blit(text, text_rect)
    
