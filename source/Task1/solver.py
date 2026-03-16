import numpy as np
import random

class SimulatedAnnealingSolver:
    def __init__(self, func, start=(0, 0), step=np.pi/32):
        self.func = func
        self.x, self.y = start
        self.step = step
        self.path = [(self.x, self.y)]
        self.history = []
        self.max_iter = 0

    def neighbors(self, x, y):
        steps = [0, self.step, -self.step]
        return [(x + dx, y + dy) for dx in steps for dy in steps if not (dx == 0 and dy == 0)]

    def schedule(self, t):
        return max(0.1, 1.0 - t * 0.0001)

    def search(self, max_iter=10000):
        self.max_iter = max_iter
        for t in range(max_iter):
            T = self.schedule(t)
            current_val = self.func(self.x, self.y)
            next_x, next_y = random.choice(self.neighbors(self.x, self.y))
            next_val = self.func(next_x, next_y)
            delta = next_val - current_val
            accepted = False
            if delta > 0 or random.random() < np.exp(delta / T):
                self.x, self.y = next_x, next_y
                self.path.append((self.x, self.y))
                accepted = True

            self.history.append({
                'iteration': t,
                'temperature': T,
                'current_x': self.x,
                'current_y': self.y,
                'current_value': current_val,
                'next_x': next_x,
                'next_y': next_y,
                'next_value': next_val,
                'delta_energy': delta,
                'accepted': accepted
            })
        return self.x, self.y

    def get_path(self):
        return self.path

    def get_history(self):
        return self.history