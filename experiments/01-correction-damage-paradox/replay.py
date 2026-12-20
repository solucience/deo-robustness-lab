"""Offline paired audit. Run with Python 3.9+; no model or training data needed."""

import argparse
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
LABELS = ("robust", "fragile")
BASE, CHECK, CANDIDATE = 50, 60, 75


def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def compare(pairs):
    """Count paired flips, never inferring turnover from net accuracy."""
    totals, before, after = Counter(), Counter(), Counter()
    corrections = damage = 0
    for (truth, old, new), count in pairs.items():
        if not all(label in LABELS for label in (truth, old, new)):
            raise ValueError("Missing or invalid binary label")
        if type(count) is not int or count <= 0:
            raise ValueError("Expected positive integer counts")
        totals[truth] += count
        if old == truth:
            before[truth] += count
        if new == truth:
            after[truth] += count
        if old != new:
            if new == truth:
                corrections += count
            else:
                damage += count

    if not all(totals[label] for label in LABELS):
        raise ValueError("Balanced accuracy requires both classes")

    def metrics(hits):
        ba = sum(Fraction(hits[k], totals[k]) for k in LABELS) / 2
        return dict(correct=sum(hits.values()), total=sum(totals.values()),
                    robust_hits=hits["robust"], fragile_hits=hits["fragile"],
                    balanced_accuracy=round(float(ba), 6))

    return dict(baseline=metrics(before), candidate=metrics(after),
                changes=dict(corrections=corrections, damage=damage))


def historical(transitions):
    pairs = Counter()
    for row in transitions:
        key = row["truth"], row["baseline"], row["candidate"]
        if key in pairs:
            raise ValueError("Duplicate aggregate stratum")
        pairs[key] = row["count"]
    result = compare(pairs)
    reverse = compare({(y, b, a): n for (y, a, b), n in pairs.items()})
    result["full_rollback"] = dict(
        correct=reverse["candidate"]["correct"],
        recovered_damage=reverse["changes"]["corrections"],
        lost_corrections=reverse["changes"]["damage"])
    return result


def predict(score, threshold):
    return "robust" if score >= threshold else "fragile"


def synthetic(rows):
    if len({r["id"] for r in rows}) != len(rows):
        raise ValueError("Duplicate synthetic ID")
    for arm in ("mixed", "separated"):
        if any(type(r[arm]) is not int or not 0 <= r[arm] <= 100 for r in rows):
            raise ValueError("Expected integer scores in [0, 100]")
    if sorted(r["mixed"] for r in rows) != sorted(r["separated"] for r in rows):
        raise ValueError("Control must preserve the score histogram")
    for t in (BASE, CANDIDATE):
        if any(predict(r["mixed"], t) != predict(r["separated"], t) for r in rows):
            raise ValueError("Control must preserve each endpoint decision")

    def audit(arm, start, end):
        return compare(Counter((r["truth"], predict(r[arm], start),
                                predict(r[arm], end)) for r in rows))

    endpoints = audit("mixed", BASE, CANDIDATE)
    result = dict(baseline_50=endpoints["baseline"], candidate_75=endpoints["candidate"],
                  changes=endpoints["changes"])
    for arm in ("mixed", "separated"):
        partial = audit(arm, BASE, CHECK)
        reverse = audit(arm, CANDIDATE, CHECK)["changes"]
        # A retrospective ceiling, not a rule for choosing a deployment threshold.
        sweep = [audit(arm, BASE, t)["changes"] for t in range(BASE, CANDIDATE + 1)]
        result[arm] = dict(
            at_60=partial["candidate"], kept=partial["changes"],
            recovered_damage=reverse["corrections"], lost_corrections=reverse["damage"],
            max_corrections_without_damage=max(s["corrections"] for s in sweep
                                               if s["damage"] == 0))
    return result


def replay():
    return {"historical_aggregate": historical(read("historical_counts.json")["transitions"]),
            "synthetic": synthetic(read("synthetic.json")["rows"])}


def verify(result, expected):
    if result != expected:
        raise ValueError("Replay differs from expected.json: " + json.dumps(result))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print verified results as JSON")
    args = parser.parse_args()
    report = replay()
    verify(report, read("expected.json"))
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        hist = report["historical_aggregate"]
        print("Historical counts only (no model rerun):", hist["changes"])
        for name in ("mixed", "separated"):
            item = report["synthetic"][name]
            print(f"Synthetic {name}: at 60 {item['kept']}; "
                  f"max corrections with zero damage = {item['max_corrections_without_damage']}")
        print("PASS_CORRECTION_DAMAGE")
