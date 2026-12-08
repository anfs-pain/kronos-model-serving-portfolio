import unittest
from demo import bars, composite, forecast, dispatch

class ServingTests(unittest.TestCase):
    def test_deterministic(self):
        self.assertEqual(forecast(), forecast())
        self.assertTrue(0 <= forecast()["score"] <= 1)

    def test_asof(self):
        self.assertEqual(bars("short", 80)[1:], bars("short", 81)[:-1])

    def test_no_lookahead(self):
        calls = []
        class Recorder:
            def score(self, observations):
                calls.extend(observations)
                return .25
        value = forecast("short", 90, Recorder())
        self.assertEqual(tuple(calls), bars("short", 90))
        self.assertEqual(value["score"], .25)

    def test_composite(self):
        data = composite(90)
        self.assertEqual(len(data["components"]), 2)
        self.assertTrue(all(x["as_of"] == 90 for x in data["components"]))

    def test_validation(self):
        for resolution, index in [("none", 100), ("long", 0), ("short", True)]:
            with self.assertRaises(ValueError):
                bars(resolution, index)
        with self.assertRaises(ValueError):
            dispatch("unknown")
