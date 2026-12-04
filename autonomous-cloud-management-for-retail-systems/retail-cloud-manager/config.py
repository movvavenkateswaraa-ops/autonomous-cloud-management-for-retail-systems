"""All tunable settings in one place."""

SERVER_CAPACITY = 100        # requests/sec one server can handle
TARGET_UTILIZATION = 0.65    # aim to keep servers about 65% busy
MIN_SERVERS = 2
MAX_SERVERS = 20
SCALE_DOWN_COOLDOWN = 3      # quiet ticks required before removing a server
FAILURE_PROBABILITY = 0.03   # chance per tick that a server crashes
COST_PER_SERVER_TICK = 0.10  # simulated cost in USD
TICK_SECONDS = 1             # dashboard refresh speed
