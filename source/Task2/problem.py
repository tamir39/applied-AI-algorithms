from state import GameState

class TicTacToeProblem:
    def __init__(self):
        self.initial_state = GameState()

    def actions(self, state):
        return self.sort_moves(state.get_valid_moves(), state.size)

    def sort_moves(self, moves, size):
        center = size // 2
        return sorted(moves, key=lambda move: (move[0] - center)**2 + (move[1] - center)**2)

    def result(self, state, action):
        return state.apply_move(action)

    def is_terminal(self, state):
        return state.is_terminal()

    def utility(self, state, player):
        winner = state.get_winner()
        if winner == player:
            return 1_000_000
        elif winner is not None:
            return -1_000_000
        return self.heuristic(state, player)

    def heuristic(self, state, player):
        score = 0
        opponent = 'O' if player == 'X' else 'X'
        for line in self.extract_lines(state.board):
            score += self.evaluate_line(line, player, opponent)
        return score

    def extract_lines(self, board):
        size = len(board)
        lines = []
        for i in range(size):
            lines.append(board[i])
            lines.append([board[j][i] for j in range(size)])
        for d in range(-size + 1, size):
            lines.append([board[i][i - d] for i in range(max(d, 0), min(size + d, size)) if 0 <= i - d < size])
            lines.append([board[i][size - 1 - i + d] for i in range(max(0, d), min(size, size + d)) if 0 <= size - 1 - i + d < size])
        return lines

    def evaluate_line(self, line, player, opponent):
        score = 0
        for i in range(len(line) - 3):
            window = line[i:i + 4]
            player_count = window.count(player)
            opponent_count = window.count(opponent)
            empty_count = window.count(' ')
            if player_count == 4:
                score += 1_000_000
            elif player_count == 3 and opponent_count == 0 and empty_count == 1:
                score += 10_000
            elif player_count == 2 and opponent_count == 0 and empty_count == 2:
                score += 1_000
            elif player_count == 1 and opponent_count == 0 and empty_count == 3:
                score += 100
            if opponent_count == 4:
                score -= 1_000_000
            elif opponent_count == 3 and player_count == 0 and empty_count == 1:
                score -= 20_000
            elif opponent_count == 2 and player_count == 0 and empty_count == 2:
                score -= 2_000
        return score
