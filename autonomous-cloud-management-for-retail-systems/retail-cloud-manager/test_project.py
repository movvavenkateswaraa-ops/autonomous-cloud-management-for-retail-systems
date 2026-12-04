import unittest

import config
from autoscaler import AutoScaler
from cloud_manager import CloudManager
from predictor import LoadPredictor


class TestProject(unittest.TestCase):
    def test_predictor_follows_trend(self):
        p = LoadPredictor()
        for load in (100, 200, 300):
            p.add(load)
        self.assertEqual(p.predict(), 400)

    def test_scaler_limits(self):
        s = AutoScaler()
        self.assertEqual(s.desired(0), config.MIN_SERVERS)
        self.assertEqual(s.desired(10**6), config.MAX_SERVERS)

    def test_scale_down_waits_for_cooldown(self):
        s = AutoScaler()
        results = [s.decide(10, 100, 100) for _ in range(config.SCALE_DOWN_COOLDOWN)]
        self.assertEqual(results[-1], 9)
        self.assertTrue(all(r == 10 for r in results[:-1]))

    def test_all_servers_healthy_after_step(self):
        m = CloudManager(seed=1)
        for _ in range(200):
            m.step()
            self.assertTrue(all(s.healthy for s in m.servers))


if __name__ == "__main__":
    unittest.main()
