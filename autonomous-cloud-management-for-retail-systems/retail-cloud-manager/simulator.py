"""Simulates retail store traffic and the servers that handle it."""
import math
import random


class RetailTraffic:
    """Requests/sec with a daily cycle, random noise and flash sales."""

    def __init__(self, base=300, seed=None):
        self.base = base
        self.rng = random.Random(seed)
        self.sale_ticks_left = 0

    def next(self, tick):
        hour = tick % 24
        daily = 1 + 0.6 * math.sin((hour - 8) / 24 * 2 * math.pi)
        if self.sale_ticks_left == 0 and self.rng.random() < 0.04:
            self.sale_ticks_left = 4
        sale = 1.0
        if self.sale_ticks_left:
            sale = 2.2
            self.sale_ticks_left -= 1
        load = self.base * daily * sale * self.rng.uniform(0.9, 1.1)
        return int(load), sale > 1


class Server:
    def __init__(self, server_id):
        self.id = server_id
        self.healthy = True
