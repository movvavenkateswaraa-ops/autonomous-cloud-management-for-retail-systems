"""The control loop: monitor -> heal -> predict -> scale -> record."""
import itertools
import random

import config
from autoscaler import AutoScaler
from predictor import LoadPredictor
from simulator import RetailTraffic, Server


class CloudManager:
    def __init__(self, seed=None):
        self.rng = random.Random(seed)
        self.traffic = RetailTraffic(seed=seed)
        self.predictor = LoadPredictor()
        self.scaler = AutoScaler()
        self._ids = itertools.count(1)
        self.servers = [self._new_server() for _ in range(config.MIN_SERVERS)]
        self.tick = 0
        self.total_cost = 0.0
        self.total_requests = 0
        self.dropped_requests = 0

    def _new_server(self):
        return Server(next(self._ids))

    def _inject_failures(self):
        for server in self.servers:
            if self.rng.random() < config.FAILURE_PROBABILITY:
                server.healthy = False

    def _heal(self):
        """Replace every crashed server with a fresh one."""
        failed = sum(not s.healthy for s in self.servers)
        self.servers = [s if s.healthy else self._new_server() for s in self.servers]
        return failed

    def _resize(self, count):
        while len(self.servers) < count:
            self.servers.append(self._new_server())
        del self.servers[count:]

    def step(self):
        load, on_sale = self.traffic.next(self.tick)

        # Traffic arrives before the manager can react to failures.
        self._inject_failures()
        healthy = sum(s.healthy for s in self.servers)
        capacity = healthy * config.SERVER_CAPACITY
        dropped = max(0, load - capacity)
        utilization = min(1.0, load / capacity) if capacity else 1.0
        cost = len(self.servers) * config.COST_PER_SERVER_TICK

        healed = self._heal()
        self.predictor.add(load)
        predicted = self.predictor.predict()
        before = len(self.servers)
        self._resize(self.scaler.decide(before, load, predicted))

        self.total_cost += cost
        self.total_requests += load
        self.dropped_requests += dropped
        record = {
            "tick": self.tick, "load": load, "predicted": predicted,
            "servers": before, "next_servers": len(self.servers),
            "utilization": utilization, "dropped": dropped,
            "healed": healed, "sale": on_sale, "cost": self.total_cost,
        }
        self.tick += 1
        return record

    def availability(self):
        if not self.total_requests:
            return 100.0
        return 100 * (1 - self.dropped_requests / self.total_requests)
