"""Run with python test_replay.py, or unittest discovery from this directory."""

import unittest
from collections import Counter
from itertools import combinations

import replay


class PairedAuditTests(unittest.TestCase):
    def setUp(self):
        self.rows = replay.read("synthetic.json")["rows"]
        self.counts = replay.read("historical_counts.json")["transitions"]

    def test_fixed_report(self):
        replay.verify(replay.replay(), replay.read("expected.json"))

    def test_wrong_expected_value_fails(self):
        expected = replay.read("expected.json")
        expected["synthetic"]["mixed"]["kept"]["damage"] = 0
        with self.assertRaisesRegex(ValueError, "differs"):
            replay.verify(replay.replay(), expected)

    def test_history_and_reversal(self):
        h = replay.historical(self.counts)
        self.assertEqual(h["candidate"]["correct"] - h["baseline"]["correct"], 7 - 11)
        self.assertGreater(h["candidate"]["balanced_accuracy"], h["baseline"]["balanced_accuracy"])
        self.assertEqual(h["full_rollback"], dict(correct=33, recovered_damage=11, lost_corrections=7))

    def test_same_total_can_hide_turnover(self):
        toy = replay.synthetic(self.rows)
        self.assertEqual(toy["mixed"]["at_60"]["correct"], toy["baseline_50"]["correct"])
        self.assertEqual(toy["mixed"]["kept"], dict(corrections=1, damage=1))

    def test_exhaustive_five_switch_control(self):
        # Keep two fragile and three robust labels inside the switching band.
        band = [r for r in self.rows if 50 <= r["mixed"] < 75]
        self.assertEqual([r["mixed"] for r in band], [55, 55, 65, 65, 70])
        ceilings = Counter()
        for fragile in combinations(range(5), 2):
            for i, row in enumerate(band):
                row["truth"] = "fragile" if i in fragile else "robust"
            trial = replay.synthetic(self.rows)
            self.assertEqual(trial["changes"], dict(corrections=2, damage=3))
            ceilings[trial["mixed"]["max_corrections_without_damage"]] += 1
        self.assertEqual(ceilings, {0: 9, 2: 1})

    def test_order_and_threshold_boundary(self):
        self.assertEqual(replay.predict(60, 60), "robust")
        self.assertEqual(replay.synthetic(self.rows), replay.synthetic(self.rows[::-1]))

    def test_unpaired_or_changed_controls_fail(self):
        for changes in ({"id": "S02"}, {"mixed": None}, {"truth": "unknown"}, {"mixed": 21}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                replay.synthetic([{**self.rows[0], **changes}, *self.rows[1:]])
        self.rows[0]["mixed"], self.rows[2]["mixed"] = 55, 20
        with self.assertRaisesRegex(ValueError, "endpoint"):
            replay.synthetic(self.rows)

    def test_invalid_counts_fail(self):
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            replay.historical(self.counts + self.counts)
        with self.assertRaisesRegex(ValueError, "both classes"):
            replay.historical(self.counts[:1])
        for count in (0, -1, 0.5, True):
            with self.subTest(count=count), self.assertRaisesRegex(ValueError, "positive integer"):
                replay.historical([{**self.counts[0], "count": count}, *self.counts[1:]])


if __name__ == "__main__":
    unittest.main()
