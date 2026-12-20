"""Offline regression and independent controls for study 03."""

import unittest
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from math import lcm
from pathlib import Path
from unittest.mock import patch

# Other studies also expose replay.py.
spec = spec_from_file_location("correction_propagation", Path(__file__).with_name("replay.py"))
replay = module_from_spec(spec)
spec.loader.exec_module(replay)


class CorrectionTests(unittest.TestCase):
    def setUp(self):
        self.data = replay.read("synthetic.json")
        self.cases = self.data["cases"]

    def test_frozen_report(self):
        self.assertEqual(replay.replay(), replay.read("expected.json"))

    def test_wrong_expectation_fails(self):
        files = {name: replay.read(name) for name in
                 ("synthetic.json", "historical.json", "expected.json")}
        files["expected.json"]["synthetic"]["cases"]["unlinked"]["status"] = "CURRENT"
        with patch.object(replay, "read", side_effect=files.__getitem__):
            with self.assertRaisesRegex(ValueError, "Mismatch"):
                replay.replay()

    def test_history_checks_arithmetic_not_model_dependencies(self):
        record = replay.read("historical.json")
        result = replay.historical(record)
        self.assertTrue(result["reported_answer_matches"] and result["count_conflict"])
        self.assertEqual(result["multiplicities"], [199, 200])
        self.assertNotIn("path", result)
        for key in ("correct_total_mod97_independent_check", "correct_total_factor_multiplicity"):
            with self.assertRaises(ValueError):
                replay.historical(dict(record, **{key: 0}))

    def test_alternate_input_with_same_answer_and_probe(self):
        # Totals 37 and 57 differ by 20, invisible modulo both 4 and 5.
        self.data["parameters"].update(scale=4, corrected=13)
        result = replay.synthetic(self.data)["cases"]
        for name in ("old_input", "lost_after_scale", "lost_after_total"):
            self.assertTrue(result[name]["answer_matches"])
            self.assertEqual(result[name]["probe"], result["propagated"]["probe"])
            self.assertEqual(result[name]["status"], "STALE_DEPENDENCY")

    def test_complete_subtotal_can_still_be_bypassed(self):
        self.assertEqual(self.cases["propagated"]["after"], self.cases["lost_after_total"]["after"])
        result = replay.synthetic(self.data)["cases"]
        self.assertEqual(result["propagated"]["status"], "CURRENT")
        self.assertEqual(result["lost_after_total"]["first_stale_read"], "report")

    def test_unselected_stale_branch_does_not_taint_repair(self):
        result = replay.synthetic(self.data)["cases"]["repaired"]
        self.assertEqual(result["status"], "CURRENT")
        self.assertNotIn("t1", result["path"])

    def test_missing_link_and_absent_output_are_not_errors(self):
        result = replay.synthetic(self.data)["cases"]
        self.assertEqual(result["unlinked"]["status"], "UNOBSERVED")
        self.assertTrue(result["unlinked"]["answer_matches"])
        self.assertEqual(result["truncated"]["status"], "NO_OUTPUT")
        self.assertIsNone(result["truncated"]["answer_matches"])

    def test_label_order_and_version_names_do_not_determine_use(self):
        self.data["cases"] = {"anonymous": {
            "after": [["a", "scale", "x1"], ["b", "add", "a"], ["c", "add", "s0"]],
            "read": "b", "reported": 1}}
        result = replay.synthetic(self.data)["cases"]["anonymous"]
        self.assertEqual(result["path"], ["x1", "a", "b"])
        self.assertEqual(result["status"], "CURRENT")

    def test_malformed_paths_fail(self):
        case = self.cases["propagated"]
        for change in ({"read": "s1"}, {"read": "missing"}, {"reported": False},
                       {"reported": 2}, {"after": [["s0", "scale", "x1"]]},
                       {"after": [["t1", "add", "x1"]]}, {"after": [["t1", "add", "later"]]}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                replay.trace(self.data["parameters"], self.data["before_correction"], dict(case, **change))

    def test_sweep_against_divisibility_and_actual_paths(self):
        trials = primary = both = 0
        for a, delta, m in product(range(1, 5), range(1, 7), range(2, 13)):
            if m == 5:
                continue
            trials += 1
            primary += (a * delta) % m == 0
            both += (a * delta) % lcm(m, 5) == 0
            self.data["parameters"].update(scale=a, corrected=8 + delta, modulus=m)
            for name, stage in (("old_input", "scale"), ("lost_after_scale", "add"),
                                ("lost_after_total", "report")):
                case = dict(self.cases[name], reported=(a * 8 + 5) % m)
                row = replay.trace(self.data["parameters"], self.data["before_correction"], case)
                self.assertEqual(row["answer_matches"], (a * delta) % m == 0)
                self.assertEqual(row["first_stale_read"], stage)
        self.assertEqual(replay.sweep(), dict(settings=trials, primary_collisions=primary,
                                              double_collisions=both))


if __name__ == "__main__":
    unittest.main()
