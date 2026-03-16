from pysat.solvers import Glucose3
from itertools import combinations

class CSPColoringSolver:
    def __init__(self, matrix):
        self.matrix = matrix
        self.rows = len(matrix)
        self.cols = len(matrix[0])
        self.solver = Glucose3()
        self.clauses = []
        self.model = None

    def var(self, i, j):
        """Map cell (i, j) to a SAT variable."""
        return i * self.cols + j + 1

    def get_neighbors(self, i, j):
        """Get variables representing the 3x3 neighborhood of cell (i, j)."""
        neighbors = []
        for di in [-1, 0, 1]:
            for dj in [-1, 0, 1]:
                ni, nj = i + di, j + dj
                if 0 <= ni < self.rows and 0 <= nj < self.cols:
                    neighbors.append(self.var(ni, nj))
        return neighbors

    def generate_clauses(self):
        """Generate SAT clauses based on matrix constraints."""
        for i in range(self.rows):
            for j in range(self.cols):
                val = self.matrix[i][j]
                if val == '.':
                    continue
                val = int(val)
                neighbors = self.get_neighbors(i, j)

                # At least 'val' green: prohibit more than len - val greens
                for comb in combinations(neighbors, val + 1):
                    self.clauses.append([-v for v in comb])

                # At most 'val' green: prohibit fewer than val greens
                for comb in combinations(neighbors, len(neighbors) - val + 1):
                    self.clauses.append(list(comb))

    def solve(self):
        """Run the SAT solver."""
        self.generate_clauses()
        for clause in self.clauses:
            self.solver.add_clause(clause)
        if self.solver.solve():
            self.model = self.solver.get_model()
            return True
        return False

    def get_assignment(self, i, j):
        """Check if variable for cell (i, j) is true in the model."""
        if self.model is None:
            return False
        return self.var(i, j) in self.model
