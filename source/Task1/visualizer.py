import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

class SimulatedAnnealingVisualizer:
    def __init__(self, func):
        self.func = func
        self.fig, self.ax, self.X, self.Y, self.Z = self.plot_surface()
        self.text = self.ax.text(0, 0, 0, "Iteration: 0, (x, y): (0.00, 0.00)", color='red')
        self.path = []

    def plot_surface(self):
        fig = plt.figure(figsize=(10, 6))
        ax = fig.add_subplot(111, projection='3d')
        X = np.linspace(-10, 10, 100)
        Y = np.linspace(-10, 10, 100)
        X, Y = np.meshgrid(X, Y)
        Z = self.func(X, Y)
        ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8)
        return fig, ax, X, Y, Z

    def update(self, frame):
        if frame > 0:
            self.ax.plot(
                [self.path[frame-1][0], self.path[frame][0]],
                [self.path[frame-1][1], self.path[frame][1]],
                [self.func(self.path[frame-1][0], self.path[frame-1][1]), self.func(self.path[frame][0], self.path[frame][1])],
                color='black',
                linewidth=2
            )
        self.ax.set_title(f'Simulated Annealing - Iteration {frame}')
        self.text.set_position((self.path[frame][0], self.path[frame][1]))
        self.text.set_text(f"Iteration: {frame}, (x, y): ({self.path[frame][0]:.2f}, {self.path[frame][1]:.2f})")

    def animate(self, path, interval=100):
        self.path = path
        self.ani = FuncAnimation(self.fig, self.update, frames=len(path), interval=interval, repeat=False)

    def result(self):
        if not self.path:
            print("No path to display. Please run animate(path) first.")
            return

        x_vals = [p[0] for p in self.path]
        y_vals = [p[1] for p in self.path]
        z_vals = [self.func(x, y) for x, y in self.path]

        self.ax.plot(x_vals, y_vals, z_vals, color='red', linewidth=2, label='Final Path')
        self.ax.scatter(x_vals[-1], y_vals[-1], z_vals[-1], color='black', s=50, label='Final Point')
        self.ax.legend()
        self.ax.set_title("Final Result of Simulated Annealing")
