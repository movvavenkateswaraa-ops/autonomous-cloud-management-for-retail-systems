"""Forecasts the next tick's load from recent history (linear trend)."""
from collections import deque


class LoadPredictor:
    def __init__(self, window=5):
        self.history = deque(maxlen=window)

    def add(self, load):
        self.history.append(load)

    def predict(self):
        n = len(self.history)
        if n == 0:
            return 0
        if n == 1:
            return self.history[0]
        mean_x = (n - 1) / 2
        mean_y = sum(self.history) / n
        num = sum((x - mean_x) * (y - mean_y) for x, y in enumerate(self.history))
        den = sum((x - mean_x) ** 2 for x in range(n))
        forecast = mean_y + (num / den) * (n - mean_x)
        return max(0, int(forecast))
