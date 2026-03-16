from sympy import symbols, sin, cos, lambdify
from solver import SimulatedAnnealingSolver
from visualizer import SimulatedAnnealingVisualizer
import matplotlib.pyplot as plt

x, y = symbols('x y')
f_expr = sin(x/8) + cos(y/4) - sin(x*y/16) + cos(x**2/16) + sin(y**2/8)
f_func = lambdify((x, y), f_expr, modules=["numpy"])

if __name__ == "__main__":
    sa_solver = SimulatedAnnealingSolver(f_func)

    best_x, best_y = sa_solver.search()
    print(f"Best found point: ({best_x:.4f}, {best_y:.4f}) with value: {f_func(best_x, best_y):.4f}")

    path = sa_solver.get_path()

    sa_visualizer = SimulatedAnnealingVisualizer(f_func)

    sa_visualizer.animate(path, 0.01)
    sa_visualizer.result()
    plt.show()
