import pygame

SQUARE_SIZE = 80
GRAY = (220, 220, 220)
LIGHT_BLUE = (173, 216, 230)
WHITE = (255, 255, 255)

class Board:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.border = []
        self.valid_pos = []
        self.cross = []
        self.circle = []
        self.level=0
        
def draw_cross(window, i, j):
    pygame.draw.line(window, (255, 0, 0), ((i - 0.2) * SQUARE_SIZE, j * SQUARE_SIZE), ((i + 0.2) * SQUARE_SIZE, j * SQUARE_SIZE), 5)
    pygame.draw.line(window, (255, 0, 0), (i * SQUARE_SIZE, (j - 0.2) * SQUARE_SIZE), (i * SQUARE_SIZE, (j + 0.2) * SQUARE_SIZE), 5)

def draw_circle(window, i, j):
    pygame.draw.circle(window, (0, 0, 255), (i*SQUARE_SIZE,j*SQUARE_SIZE) ,0.2*SQUARE_SIZE/2, 6)

def draw_board1():
    board = Board(6, 6)
    board.valid_pos = [ (1,1), (2,1), (3,1), (4,1), (5,1), (6,1), 
                  (1,2), (2,2), (3,2), (4,2), (5,2), (6,2),
                  (1,3), (2,3), (3,3), (4,3), (5,3), (6,3),
                  (1,4), (2,4), (3,4), (4,4), (5,4), (6,4),
                  (1,5), (2,5), (3,5), (4,5), (5,5), (6,5),
                  (1,6), (2,6), (3,6), (4,6), (5,6), (6,6),]
    board.circle = [[(4,3), (5,3),
                    (4,4), (5,4)],]
    """ # Testing
    board.cross = [[(4,3), (5,3),
                    (4,4), (5,4)],] """
    board.level=1
    return board

def draw_board2():
    board = Board(5, 5)
    board.valid_pos = [        (2,1), (3,1), (4,1), 
                                      (3,2), 
                        (1,3), (2,3), (3,3), (4,3), (5,3),
                        (1,4), (2,4), (3,4), (4,4), (5,4) ]
    board.cross = [[(4,3), (5,3),
                    (4,4), (5,4)]]
    board.level=2
    return board

def draw_board(window, board):
    for i in range(window.get_width() // SQUARE_SIZE):
        for j in range(window.get_height() // SQUARE_SIZE):
            if (i,j) in board.valid_pos:
                color = GRAY
            elif any((i+x,j+y) in board.valid_pos for x in range(-1,2) for y in range(-1,2)):
                color = LIGHT_BLUE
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

    
