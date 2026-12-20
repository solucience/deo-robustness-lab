"""Study 03: audit which version reached the report. Python 3.9+, offline."""

import argparse
import json
import re
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def multiplicity(n):
    """Only the positive 2,5-smooth counts in the published example."""
    if n <= 0:
        raise ValueError("Count must be positive")
    factors = 0
    for p in (2, 5):
        while n % p == 0:
            n //= p
            factors += 1
    if n != 1:
        raise ValueError("Unsupported count factor")
    return factors


def historical(record):
    # Conditional on four nonzero residue classes. No source-text inference.
    groups = record["residue_count_given"]
    modulus = record["modulus_given"]
    exponent = record["upper_bound_power_of_ten"]
    if (groups, modulus, exponent) != (4, 20, 100):
        raise ValueError("Unexpected historical inputs")
    total = (10**exponent // modulus) * groups
    texts = [record["correct_total"], record["incompatible_total_in_final_explanation"]]
    values = []
    for text in texts:
        match = re.fullmatch(r"([1-9])\*10\*\*([0-9]{1,3})", text)
        if not match:
            raise ValueError("Expected coefficient*10**exponent")
        values.append(int(match[1]) * 10**int(match[2]))
    factors = [multiplicity(n) for n in values]
    if (values[0] != total or factors != [record["correct_total_factor_multiplicity"],
                                        record["incompatible_total_factor_multiplicity"]]
            or total % 97 != record["correct_total_mod97_independent_check"]
            or record["model_reported_mod97"] is not False
            or (values[0] != values[1]) != record["written_final_explanation_count_conflict"]):
        raise ValueError("Historical arithmetic mismatch")
    return dict(correct_total=texts[0], conflicting_total=texts[1], multiplicities=factors,
                correct_total_mod97=total % 97, reported_answer_matches=record["final_answer"] == factors[0],
                count_conflict=values[0] != values[1])


def trace(p, before, case):
    # Immutable versions. Computing a newer node does not redirect an older edge.
    nodes = {}

    def compute(steps, after):
        for name, op, parent in steps:
            if not isinstance(name, str) or not name or name in nodes or name == "x1":
                raise ValueError("Invalid or duplicate version ID")
            if parent not in nodes:
                raise ValueError("Missing or forward dependency")
            source = nodes[parent]
            if op == "scale" and source["op"] == "input":
                value = source["value"] * p["scale"]
            elif op == "add" and source["op"] == "scale":
                value = source["value"] + p["offset"]
            else:
                raise ValueError("Invalid dependency role")
            nodes[name] = dict(op=op, parent=parent, value=value, after=after)

    nodes["x0"] = dict(op="input", parent=None, value=p["old"], after=False)
    compute(before, False)
    nodes["x1"] = dict(op="input", parent=None, value=p["corrected"], after=True)
    compute(case["after"], True)

    selected, answer = case["read"], case["reported"]
    if answer is not None and (type(answer) is not int or not 0 <= answer < p["modulus"]):
        raise ValueError("Invalid reported remainder")
    ref = (p["corrected"] * p["scale"] + p["offset"]) % p["modulus"]
    matches = None if answer is None else answer == ref
    if selected is None:
        return dict(status="NO_OUTPUT" if answer is None else "UNOBSERVED",
                    first_stale_read=None, path=None, total=None, answer_matches=matches, probe=None)
    if selected not in nodes or nodes[selected]["op"] != "add":
        raise ValueError("Report must reference a known total")
    total = nodes[selected]["value"]
    if total % p["modulus"] != answer:
        raise ValueError("Report contradicts the declared read")

    # Only the ancestry of the selected total can invalidate this report.
    path = []
    node = selected
    while node is not None:
        path.append(node)
        node = nodes[node]["parent"]
    path.reverse()
    stale = path[0] == "x0"
    first = None
    if stale:
        first = next((nodes[k]["op"] for k in path if nodes[k]["after"]), "report")
    return dict(status="STALE_DEPENDENCY" if stale else "CURRENT", first_stale_read=first,
                path=path, total=total, answer_matches=matches, probe=total % p["probe"])


def synthetic(data):
    p = data["parameters"]
    if (any(type(p[k]) is not int for k in ("old", "corrected", "scale", "offset", "modulus", "probe"))
            or p["old"] == p["corrected"] or p["scale"] == 0 or min(p["modulus"], p["probe"]) < 2):
        raise ValueError("Invalid revision or arithmetic parameters")
    total = p["corrected"] * p["scale"] + p["offset"]
    ref = dict(total=total, answer=total % p["modulus"], probe=total % p["probe"])
    return dict(reference=ref, cases={name: trace(p, data["before_correction"], case)
                                      for name, case in data["cases"].items()})


def sweep():
    # Compare old and fresh totals once per parameter setting, not once per path.
    trials = primary = both = 0
    for scale, delta, modulus in product(range(1, 5), range(1, 7), range(2, 13)):
        if modulus == 5:
            continue
        old = scale * 8 + 5
        fresh = scale * (8 + delta) + 5
        trials += 1
        if old % modulus == fresh % modulus:
            primary += 1
            if old % 5 == fresh % 5:
                both += 1
    return dict(settings=trials, primary_collisions=primary, double_collisions=both)


def replay():
    report = dict(historical_arithmetic=historical(read("historical.json")),
                  synthetic=synthetic(read("synthetic.json")), synthetic_sweep=sweep())
    if report != read("expected.json"):
        raise ValueError("Mismatch with expected.json: " + json.dumps(report))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print the verified report")
    args = parser.parse_args()
    result = replay()
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("Historical counts only, no model rerun:", result["historical_arithmetic"])
        print("Synthetic case: status, first stale read, total, answer match, probe")
        for name, row in result["synthetic"]["cases"].items():
            print(name, row["status"], row["first_stale_read"], row["total"],
                  row["answer_matches"], row["probe"])
        print("Synthetic sweep:", result["synthetic_sweep"])
        print("PASS_CORRECTION_PROPAGATION")
