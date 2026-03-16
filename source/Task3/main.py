from Visualize import CSPVisualizer
from CSP import CSPColoringSolver

if __name__ == "__main__":
    matrix = [
        ['.', 2, 3, '.', '.', 1, '.', '.', '.', '.'],
        ['.', '.', '.', '.', 3, '.', 2, '.', '.', 6],
        ['.', '.', 5, '.', 5, 3, '.', 5, 6, 4],
        ['.', 4, '.', 5, '.', 5, '.', 6, '.', 3],
        ['.', '.', 4, '.', 5, '.', 6, '.', '.', 3],
        ['.', '.', '.', 2, '.', 5, '.', '.', '.', '.'],
        [4, '.', 1, '.', '.', '.', 1, 1, '.', '.'],
        [4, '.', 1, '.', '.', '.', 1, '.', 4, '.'],
        ['.', '.', '.', '.', 6, '.', '.', '.', '.', 4],
        ['.', 4, 4, '.', '.', '.', '.', 4, '.', '.']
    ]

    solver = CSPColoringSolver(matrix)
    if solver.solve():
        print("SAT model found.")
        visualizer = CSPVisualizer(solver)
        visualizer.visualize()
    else:
        print("No solution found.")
