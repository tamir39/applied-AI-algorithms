def alpha_beta(state, problem, depth, alpha, beta, maximizing_player, player):
    if depth == 0 or problem.is_terminal(state):
        return problem.utility(state, player), None
    best_move = None
    if maximizing_player:
        value = float('-inf')
        for action in problem.actions(state):
            child = problem.result(state, action)
            child_value, _ = alpha_beta(child, problem, depth - 1, alpha, beta, False, player)
            if child_value > value:
                value = child_value
                best_move = action
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return value, best_move
    else:
        value = float('inf')
        for action in problem.actions(state):
            child = problem.result(state, action)
            child_value, _ = alpha_beta(child, problem, depth - 1, alpha, beta, True, player)
            if child_value < value:
                value = child_value
                best_move = action
            beta = min(beta, value)
            if beta <= alpha:
                break
        return value, best_move
