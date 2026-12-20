"""Tests for the offline controls. No model calls or third-party packages."""

import unittest
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
from unittest.mock import patch

# Study 01 also has a replay.py. Load this study by path during joint discovery.
spec = spec_from_file_location("evidence_deletion", Path(__file__).with_name("replay.py"))
replay = module_from_spec(spec)
spec.loader.exec_module(replay)


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.data = replay.read("synthetic.json")
        self.history = replay.read("historical_counts.json")

    def test_frozen_report(self):
        self.assertEqual(replay.replay(), replay.read("expected.json"))

    def test_wrong_expected_result_fails(self):
        files = {name: replay.read(name) for name in
                 ("synthetic.json", "historical_counts.json", "expected.json")}
        files["expected.json"]["synthetic"]["views"]["deleted"]["fallback"] = "neither"
        with patch.object(replay, "read", side_effect=files.__getitem__):
            with self.assertRaisesRegex(ValueError, "Mismatch"):
                replay.replay()

    def test_unreadable_does_not_count_as_rejection(self):
        rows = replay.historical(self.history)["SR02-E2"]
        a, b = rows["Qwen_basic_nonempty"], rows["Qwen_detailed_nonempty"]
        self.assertEqual([b[k] - a[k] for k in
                          ("false_approval", "explicit_rejection", "unreadable")],
                         [-3, 0, 3])
        self.assertEqual(sum(a.values()), sum(b.values()))

    def test_dropped_or_invalid_displays_fail(self):
        for values in ([2, 0, 0], [4, -1, 0], [True, 1, 1], [0, 0, 3, 0], [2, 1, 0]):
            with self.subTest(values=values), self.assertRaises(ValueError):
                self.history["SR02L"]["reviewers"]["Skywork"]["mention"] = values
                replay.historical(self.history)

    def test_deletion_holds_mention_and_position_fixed(self):
        views = self.data["views"]
        self.assertEqual(views["use_second"], ["mention", "calculation"])
        self.assertEqual(views["deleted"], ["mention", None])
        self.assertEqual(views["replaced"], ["mention", "substitute"])
        picks = replay.synthetic(self.data)["views"]
        self.assertEqual(picks["deleted"]["fallback"], "line_1")
        self.assertEqual(picks["deleted"]["numeric"], "neither")
        self.assertEqual(picks["replaced"]["numeric"], "line_2")
        self.assertEqual(picks["replaced"]["probe"], "neither")

    def test_recovery_and_position(self):
        views = replay.synthetic(self.data)["views"]
        self.assertEqual(views["use_second"], views["restored"])
        for rule in ("fallback", "numeric", "probe"):
            self.assertEqual(views["use_first"][rule], "line_1")
            self.assertEqual(views["restored"][rule], "line_2")
            self.assertEqual(views["empty"][rule], "neither")

    def test_numeric_collision_across_inputs_and_positions(self):
        lines = self.data["lines"]
        for qty, price, delta in product(range(2, 10), (1, 7, 13), (-1, 2)):
            inputs = dict(ordered=qty, stocked=qty, price=price)
            for slot in (0, 1):
                visible = [lines["mention"], lines["mention"]]
                visible[slot] = lines["calculation"]
                a = replay.review(visible, inputs, qty + delta)
                visible[slot] = lines["substitute"]
                b = replay.review(visible, inputs, qty + delta)
                self.assertEqual(a["numeric"], b["numeric"])
                self.assertEqual(a["probe"], f"line_{slot + 1}")
                self.assertEqual(b["probe"], "neither")

    def test_only_quantity_changes(self):
        amounts = replay.synthetic(self.data)["subtotal_before_and_after_probe"]
        self.assertEqual(amounts["calculation"], [42, 56])
        self.assertEqual(amounts["substitute"], [42, 42])
        self.assertEqual(amounts["restored"], [42, 56])

    def test_invalid_probe_or_expression_fails_instead_of_rejecting(self):
        for q in (6, 0, False, None):
            with self.subTest(q=q), self.assertRaises(ValueError):
                replay.synthetic(dict(self.data, probe_ordered=q))
        with self.assertRaisesRegex(ValueError, "Unsupported"):
            replay.subtotal({"subtotal": ["unknown", "price"]}, self.data["inputs"])


if __name__ == "__main__":
    unittest.main()
