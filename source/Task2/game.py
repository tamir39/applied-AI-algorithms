#file dùng pygame để minh họa và dùng chuột để thực hiện
import pygame
import sys
from state import GameState
from problem import TicTacToeProblem
from alpha_beta import alpha_beta

SCREEN_SIZE =600
GRID_SIZE =9
CELL_SIZE = SCREEN_SIZE// GRID_SIZE
LINE_WIDTH = 4
CIRCLE_RADIUS = CELL_SIZE // 3
CROSS_WIDTH = 15

WHITE = (255, 255, 255)
LINE_COLOR = (28, 170, 156)
CIRCLE_COLOR = (242, 85, 96)
CROSS_COLOR = (28, 170, 156)

pygame.init()
screen = pygame.display.set_mode((SCREEN_SIZE, SCREEN_SIZE))
pygame.display.set_caption("Tic Tac Toe 9x9")
FONT = pygame.font.SysFont(None, 60)

def draw_board(screen, state):
    screen.fill(WHITE)
    for i in range(GRID_SIZE + 1):
        pygame.draw.line(screen, LINE_COLOR, (0, i * CELL_SIZE), (SCREEN_SIZE, i * CELL_SIZE), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (i * CELL_SIZE, 0), (i * CELL_SIZE, SCREEN_SIZE), LINE_WIDTH)

    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            if state.board[i][j] == 'X':
                draw_cross(screen, i, j)
            elif state.board[i][j] == 'O':
                draw_circle(screen, i, j)
    pygame.display.update()

def draw_cross(screen, row, col):
    cx = col * CELL_SIZE + CELL_SIZE // 2
    cy = row * CELL_SIZE + CELL_SIZE // 2
    offset = CELL_SIZE // 3
    pygame.draw.line(screen, CROSS_COLOR, (cx - offset, cy - offset), (cx + offset, cy + offset), CROSS_WIDTH)
    pygame.draw.line(screen, CROSS_COLOR, (cx - offset, cy + offset), (cx + offset, cy - offset), CROSS_WIDTH)

def draw_circle(screen, row, col):
    cx = col * CELL_SIZE + CELL_SIZE // 2
    cy = row * CELL_SIZE + CELL_SIZE // 2
    pygame.draw.circle(screen, CIRCLE_COLOR, (cx, cy), CIRCLE_RADIUS, CROSS_WIDTH)

def show_winner(screen, winner):
    text = FONT.render(f"{winner} wins!", True, (255, 0, 0))
    rect = text.get_rect(center=(SCREEN_SIZE // 2, SCREEN_SIZE // 2))
    screen.blit(text, rect)
    pygame.display.update()
    pygame.time.wait(3000)

def show_draw(screen):
    text = FONT.render("Draw!", True, (0, 0, 0))
    rect = text.get_rect(center=(SCREEN_SIZE // 2, SCREEN_SIZE // 2))
    screen.blit(text, rect)
    pygame.display.update()
    pygame.time.wait(3000)

def main():
    problem = TicTacToeProblem()
    state = problem.initial_state
    running = True
    clock = pygame.time.Clock()

    while running:
        draw_board(screen, state)

        winner = state.get_winner()
        if winner:
            show_winner(screen, winner)
            running = False
            continue
        elif not state.get_valid_moves():
            show_draw(screen)
            running = False
            continue

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and state.player == 'X':
                x, y = event.pos
                row, col = y // CELL_SIZE, x // CELL_SIZE

                if (row, col) in state.get_valid_moves():
                    state = state.apply_move((row, col))

                    if not state.is_terminal():
                        _, move = alpha_beta(state, problem, 3, float('-inf'), float('inf'), True, 'O')
                        if move:
                            state = state.apply_move(move)

        clock.tick(30)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
