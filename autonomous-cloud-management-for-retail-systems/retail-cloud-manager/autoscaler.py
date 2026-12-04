"""Decides how many servers are needed."""
import math

import config


class AutoScaler:
    def __init__(self):
        self.quiet_ticks = 0

    def desired(self, load):
        needed = math.ceil(load / (config.SERVER_CAPACITY * config.TARGET_UTILIZATION))
        return min(config.MAX_SERVERS, max(config.MIN_SERVERS, needed))

    def decide(self, current, load, predicted):
        """Return the new server count. Scales up fast, scales down slowly."""
        target = self.desired(max(load, predicted))
        if target > current:
            self.quiet_ticks = 0
            return target
        if target < current:
            self.quiet_ticks += 1
            if self.quiet_ticks >= config.SCALE_DOWN_COOLDOWN:
                self.quiet_ticks = 0
                return current - 1
            return current
        self.quiet_ticks = 0
        return current
