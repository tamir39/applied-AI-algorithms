# file để thực hiện trên terminal(yêu cầu đề bài)
from problem import TicTacToeProblem
from alpha_beta import alpha_beta

def draw_board(board):
    size = len(board)
    print("\nCurrent board:")
    print("    " + "   ".join(f"{i}" for i in range(size)))
    for i, row in enumerate(board):
        row_str = f"{i:2d} | " + " | ".join(f"{cell:^1}" for cell in row) + " |"
        print(row_str)
        print("   +" + "---+" * size)

def stop(state):
    winner = state.get_winner()
    if winner:
        draw_board(state.board)
        print(f"{winner} wins!")
        return True
    elif not state.get_valid_moves():
        draw_board(state.board)
        print("It's a draw!")
        return True
    return False

def play_game():
    problem = TicTacToeProblem()
    state = problem.initial_state

    while True:
        draw_board(state.board)

        if state.player == 'X':
            move = input("Enter your move (row col): ").split()
            if move[0].lower() == 'stop':
                print("Game has been stopped.")
                break
            try:
                i, j = int(move[0]), int(move[1])
                if (i, j) not in state.get_valid_moves():
                    print("Invalid move. Try again.")
                    continue
                state = state.apply_move((i, j))
            except Exception as e:
                print("Invalid input. Try again.", e)
        else:
            print("Computer is thinking...")
            _, move = alpha_beta(state, problem, 3, float('-inf'), float('inf'), True, 'O')
            print(f"Computer plays: {move}")
            state = state.apply_move(move)

        if stop(state):
            break

if __name__ == "__main__":
    play_game()
