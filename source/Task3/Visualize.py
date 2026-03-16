import pygame

CELL_SIZE = 50
MARGIN = 2
FONT_SIZE = 24
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

class CSPVisualizer:
    def __init__(self, solver):
        self.solver = solver
        self.rows = solver.rows
        self.cols = solver.cols
        self.matrix = solver.matrix

    def visualize(self):
        pygame.init()
        width = self.cols * (CELL_SIZE + MARGIN)
        height = self.rows * (CELL_SIZE + MARGIN)
        screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("CSP Coloring Visualization")
        font = pygame.font.SysFont(None, FONT_SIZE)

        running = True
        while running:
            screen.fill(BLACK)
            for i in range(self.rows):
                for j in range(self.cols):
                    x = j * (CELL_SIZE + MARGIN)
                    y = i * (CELL_SIZE + MARGIN)
                    rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)

                    color = GREEN if self.solver.get_assignment(i, j) else RED
                    pygame.draw.rect(screen, color, rect)

                    val = self.matrix[i][j]
                    if val != '.':
                        text = font.render(str(val), True, WHITE)
                        text_rect = text.get_rect(center=rect.center)
                        screen.blit(text, text_rect)

            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

        pygame.quit()
