class GameState:
    def __init__(self, board=None, player='X'):
        self.size = 9
        self.board = board if board else [[' ' for _ in range(self.size)] for _ in range(self.size)]
        self.player = player

    def get_valid_moves(self):
        return [(i, j) for i in range(self.size) for j in range(self.size) if self.board[i][j] == ' ']

    def apply_move(self, move):
        i, j = move
        new_board = [row[:] for row in self.board]
        new_board[i][j] = self.player
        next_player = 'O' if self.player == 'X' else 'X'
        return GameState(new_board, next_player)

    def is_terminal(self):
        return self.get_winner() is not None or not self.get_valid_moves()

    def get_winner(self):
        directions = [(1, 0), (0, 1), (1, 1), (1, -1)]
        for i in range(self.size):
            for j in range(self.size):
                if self.board[i][j] == ' ':
                    continue
                for dx, dy in directions:
                    if self.check_line(i, j, dx, dy):
                        return self.board[i][j]
        return None

    def check_line(self, x, y, dx, dy):
        player = self.board[x][y]
        for k in range(1, 4):
            nx, ny = x + k * dx, y + k * dy
            if not (0 <= nx < self.size and 0 <= ny < self.size):
                return False
            if self.board[nx][ny] != player:
                return False
        return True
