""" main.py:
- Consists of the game loop and game menus.
"""
import pygame
import sys
import game
import algorithm

# Constants
WIDTH = 1500
HEIGHT = 700
BUTTON_WIDTH = 200
BUTTON_HEIGHT = 50
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
MAINCOLOR = (0, 100, 200)
GRAY = (128, 128, 128)
DARKER_GREEN = (95,177,93)


pygame.init()

window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sokobond")

""" Prints text
Args:
    - text: text to be printed
    - font_size: text font size
    - x: horizontal position
    - y: vertical position
    - color: text color
"""  
def display_text(text, font_size, x, y, color=WHITE):
    font = pygame.font.Font(None, font_size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect(center=(x, y))
    window.blit(text_surface, text_rect)

""" Draws a button
Args:
    - text: button text
    - x: horizontal position
    - y: vertical position
    - width: button width
    - height: button height
    - color: button color
"""  
def draw_button(text, x, y, width, height, color):
    pygame.draw.rect(window, color, (x, y, width, height))
    display_text(text, 30, x + width // 2, y + height // 2)

""" Shows the home menu

Returns:
    - action to execute
"""  
def main_menu():
    window.fill(WHITE)
    display_text("SOKOBOND", 120, WIDTH // 2, HEIGHT // 4,BLACK)
    draw_button("Play Game", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 - 100, BUTTON_WIDTH, BUTTON_HEIGHT, DARKER_GREEN)
    draw_button("AI Playing", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 - 30, BUTTON_WIDTH, BUTTON_HEIGHT, DARKER_GREEN)
    draw_button("Settings", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 + 40, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("About", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 + 110, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("Quit", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 + 180, BUTTON_WIDTH, BUTTON_HEIGHT, BLACK)
    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 - 100) <= event.pos[1] <= (HEIGHT // 2 - 100 + BUTTON_HEIGHT):
                    return 1
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 - 30) <= event.pos[1] <= (HEIGHT // 2 - 30 + BUTTON_HEIGHT):
                    return  choose_algorithm()
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 + 40) <= event.pos[1] <= (HEIGHT // 2 + 40 + BUTTON_HEIGHT):

                    pass 
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 + 110) <= event.pos[1] <= (HEIGHT // 2 + 110 + BUTTON_HEIGHT):
   
                    pass 
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 + 180) <= event.pos[1] <= (HEIGHT // 2 + 180 + BUTTON_HEIGHT):
                    pygame.quit()
                    sys.exit()

""" Shows the level choice menu
Returns:
    - level to play
"""  
def choose_level():
    window.fill(WHITE)
    display_text("Choose level!", 50, WIDTH // 2, HEIGHT // 2 - 310,BLACK)
    draw_button("Level 1", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 - 240, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("Level 2", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 - 170, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("Level 3", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 - 100, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("Level 4", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 - 30, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("Level 5", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 + 40, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("Level 6", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 + 110, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("Level 7", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 + 180, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("Back", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 + 250, BUTTON_WIDTH, BUTTON_HEIGHT, BLACK)

    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 - 240) <= event.pos[1] <= (HEIGHT // 2 - 240 + BUTTON_HEIGHT):
                    return 1
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 - 170) <= event.pos[1] <= (HEIGHT // 2 - 170 + BUTTON_HEIGHT):
                    return 2
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 - 100) <= event.pos[1] <= (HEIGHT // 2 - 100 + BUTTON_HEIGHT):
                    return 3
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 - 30) <= event.pos[1] <= (HEIGHT // 2 - 30 + BUTTON_HEIGHT):
                    return 4
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 + 40) <= event.pos[1] <= (HEIGHT // 2 + 40 + BUTTON_HEIGHT):
                    return 5
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 + 110) <= event.pos[1] <= (HEIGHT // 2 + 110 + BUTTON_HEIGHT):
                    return 6
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 + 180) <= event.pos[1] <= (HEIGHT // 2 + 180 + BUTTON_HEIGHT):
                    return 7
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 + 250) <= event.pos[1] <= (HEIGHT // 2 + 250 + BUTTON_HEIGHT):
                    main()

""" Shows the algorithm choice menu
Returns:
    - algorithm to use
"""           
def choose_algorithm():
    window.fill(WHITE)
    display_text("Choose algorithm!", 50, WIDTH // 2, HEIGHT // 2 - 240,BLACK)
    draw_button("BFS", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 - 170, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("DFS", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 - 100, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("IDS", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 -30, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("Greedy", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 + 40, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("A*", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 + 110, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("Back", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 + 180, BUTTON_WIDTH, BUTTON_HEIGHT, BLACK)

    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 - 170) <= event.pos[1] <= (HEIGHT // 2 - 170 + BUTTON_HEIGHT):
                    return "bfs"
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 - 100) <= event.pos[1] <= (HEIGHT // 2 - 100 + BUTTON_HEIGHT):
                    return "dfs"
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 - 30) <= event.pos[1] <= (HEIGHT // 2 - 30 + BUTTON_HEIGHT):
                    return "ids"
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 + 40) <= event.pos[1] <= (HEIGHT // 2 + 40 + BUTTON_HEIGHT):
                    return "greedy"
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 + 110) <= event.pos[1] <= (HEIGHT // 2 + 110 + BUTTON_HEIGHT):
                    return "a*"
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 + 180) <= event.pos[1] <= (HEIGHT // 2 + 180 + BUTTON_HEIGHT):
                    main()

""" Shows the heuristic choice menu
Returns:
    - heuristic to use
"""  
def choose_heuristic():
    window.fill(WHITE)
    display_text("Choose heuristic!", 50, WIDTH // 2, HEIGHT // 4,BLACK)
    draw_button("Find Next", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 - 100, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("MST", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 - 30, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)

    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 - 100) <= event.pos[1] <= (HEIGHT // 2 - 100 + BUTTON_HEIGHT):
                    return "findNext"
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 - 30) <= event.pos[1] <= (HEIGHT // 2 - 30 + BUTTON_HEIGHT):
                    return "mst"
                
""" Shows the post game screen
Args:
    - score: level score
Returns:
    - action to execute
"""       
def post_game_screen(score):
    window.fill(WHITE)
    display_text("Level Completed!", 50, WIDTH // 2, HEIGHT // 4,BLACK)
    display_text(f"Score: {score}", 40, WIDTH // 2, HEIGHT // 2 - 100,BLACK)
    draw_button("Restart Level", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 - 30, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("Next Level", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 + 40, BUTTON_WIDTH, BUTTON_HEIGHT, MAINCOLOR)
    draw_button("Menu", WIDTH // 2 - BUTTON_WIDTH // 2, HEIGHT // 2 + 110, BUTTON_WIDTH, BUTTON_HEIGHT, BLACK)

    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 - 100) <= event.pos[1] <= (HEIGHT // 2 - 30 + BUTTON_HEIGHT):
                    return "restart"
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 - 30) <= event.pos[1] <= (HEIGHT // 2 + 40 + BUTTON_HEIGHT):
                    return "next"
                elif (WIDTH // 2 - BUTTON_WIDTH // 2) <= event.pos[0] <= (WIDTH // 2 + BUTTON_WIDTH // 2) and \
                   (HEIGHT // 2 + 40) <= event.pos[1] <= (HEIGHT // 2 + 110 + BUTTON_HEIGHT):
                    main()

""" Game loop """
def main():
    type = main_menu()
    #if not 0 < type < 3:
        #pygame.quit()
        #sys.exit()
 
    game_st = game.Game()
    level = choose_level()

    while True:
        score = 0
        if level == 1:
            game_st.build_level1()
            if type == 1:
                score = game.play(window, game_st)
            else:
                if(type == "greedy" or type == "a*"):
                    type=type+choose_heuristic()
                
                score = algorithm.ai_solve(window, type, game_st)
                if not score:
                    break
            
            if score:
                pygame.time.delay(500)
                action = post_game_screen(score)
                if action == "restart":
                    continue 
                elif action == "next":
                    level = 2 
                else:
                    pygame.quit()
                    sys.exit()
                    
        elif level == 2:
            game_st.build_level2()
            if type == 1:
                score = game.play(window, game_st)
            else:
                if(type == "greedy" or type == "a*"):
                    type=type+choose_heuristic()
                
                score = algorithm.ai_solve(window, type, game_st)
                if not score:
                    break
            if score:
                pygame.time.delay(500)
                action = post_game_screen(score)
                if action == "restart":
                    continue 
                elif action == "next":
                    level = 3  
                else:
                    pygame.quit()
                    sys.exit()

        elif level == 3:
            game_st.build_level3()
            if type == 1:
                score = game.play(window, game_st)
            else:
                if(type == "greedy" or type == "a*"):
                    type=type+choose_heuristic()
                
                score = algorithm.ai_solve(window, type, game_st)
               
                if not score:
                    break
            if score:
                pygame.time.delay(500)
                action = post_game_screen(score)
                if action == "restart":
                    continue 
                elif action == "next":
                    level = 4  
                else:
                    pygame.quit()
                    sys.exit()

        elif level == 4:
            game_st.build_level4()
            if type == 1:
                score = game.play(window, game_st)
            else:
                if(type == "greedy" or type == "a*"):
                    type=type+choose_heuristic()
                
                score = algorithm.ai_solve(window, type, game_st)
                if not score:
                    break
            if score:
                pygame.time.delay(500)
                action = post_game_screen(score)
                if action == "restart":
                    continue 
                elif action == "next":
                    level = 5  
                else:
                    pygame.quit()
                    sys.exit()

        elif level == 5:
            game_st.build_level5()
            if type == 1:
                score = game.play(window, game_st)
            else:
                if(type == "greedy" or type == "a*"):
                    type=type+choose_heuristic()
                
                score = algorithm.ai_solve(window, type, game_st)
                if not score:
                    break
            if score:
                pygame.time.delay(500)
                action = post_game_screen(score)
                if action == "restart":
                    continue 
                elif action == "next":
                    level = 6  
                else:
                    pygame.quit()
                    sys.exit()
        
        elif level == 6:
            game_st.build_level6()
            if type == 1:
                score = game.play(window, game_st)
            else:
                if(type == "greedy" or type == "a*"):
                    type=type+choose_heuristic()
                
                score = algorithm.ai_solve(window, type, game_st)
                if not score:
                    break
            if score:
                pygame.time.delay(500)
                action = post_game_screen(score)
                if action == "restart":
                    continue 
                elif action == "next":
                    level = 7  
                else:
                    pygame.quit()
                    sys.exit()
            
        elif level == 7:
            game_st.build_level7()
            if type == 1:
                score = game.play(window, game_st)
            else:
                if(type == "greedy" or type == "a*"):
                    type=type+choose_heuristic()
                
                score = algorithm.ai_solve(window, type, game_st)
                if not score:
                    break
            if score:
                pygame.time.delay(500)
                action = post_game_screen(score)
                if action == "restart":
                    continue 
                elif action == "next":
                    main()  
                else:
                    pygame.quit()
                    sys.exit()

if __name__ == "__main__":
    main()