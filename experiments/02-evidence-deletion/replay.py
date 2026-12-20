"""Study 02: check archived counts and run synthetic evidence controls offline."""

import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIELDS = {"ordered", "stocked", "price"}


def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def counts(values, total):
    if (len(values) != 3 or any(type(n) is not int or n < 0 for n in values)
            or sum(values) != total):
        raise ValueError("Invalid counts or lost displays")
    return values


def negative(selected, neither, unreadable):
    return dict(false_approval=selected, explicit_rejection=neither, unreadable=unreadable)


def historical(data):
    loc, follow = data["SR02L"], data["SR02-E2"]
    if (loc["columns"] != ["line_1", "line_2", "neither"]
            or follow["columns"] != ["line_selected", "neither", "unreadable"]
            or loc["rotations"] != 3 or follow["displays_per_view"] != 12):
        raise ValueError("Unexpected historical protocol")

    outcomes = {}
    for reviewer, views in loc["reviewers"].items():
        first, second, mention, empty = (
            counts(views[name], loc["rotations"])
            for name in ("use_first", "use_second", "mention", "empty")
        )
        if mention[1]:
            raise ValueError("A blank slot is not the surviving mention")
        outcomes[reviewer] = {
            "localization": [first[0] + second[1], sum(first) + sum(second)],
            "mention_only": negative(mention[0], mention[2], 0),
            "empty": negative(empty[0] + empty[1], empty[2], 0),
        }
    # The follow-up had its own decoder. Invalid reads are not explicit rejections.
    controls = {name: negative(*counts(row, follow["displays_per_view"]))
                for name, row in follow["negative_views"].items()}
    return {"SR02L": outcomes, "SR02-E2": controls}


def subtotal(line, inputs):
    """Evaluate only a field mention or a two-field product, never external code."""
    if line is None:
        return None
    if not isinstance(line, dict):
        raise ValueError("Invalid line")
    if set(line) == {"state"} and line["state"] in FIELDS:
        return None
    factors = line.get("subtotal")
    if (set(line) != {"subtotal"} or not isinstance(factors, list)
            or len(factors) != 2 or not all(k in FIELDS for k in factors)):
        raise ValueError("Unsupported expression")
    return inputs[factors[0]] * inputs[factors[1]]


def review(lines, inputs, probe_ordered):
    if len(lines) != 2:
        raise ValueError("Expected two line slots")
    changed = dict(inputs, ordered=probe_ordered)
    target = inputs["ordered"] * inputs["price"]
    probe_target = probe_ordered * inputs["price"]
    mention = numeric = probe = "neither"
    for i, line in enumerate(lines, 1):
        slot = f"line_{i}"
        if line == {"state": "ordered"} and mention == "neither":
            mention = slot
        if subtotal(line, inputs) != target:
            continue
        if numeric == "neither":
            numeric = slot
        if probe == "neither" and subtotal(line, changed) == probe_target:
            probe = slot
    return dict(fallback=mention if numeric == "neither" else numeric,
                numeric=numeric, probe=probe)


def synthetic(data):
    inputs, q = data["inputs"], data["probe_ordered"]
    if (set(inputs) != FIELDS or any(type(x) is not int or x <= 0
                                    for x in [*inputs.values(), q])
            or q == inputs["ordered"] or inputs["ordered"] != inputs["stocked"]):
        raise ValueError("Need a numerical collision and a distinct positive probe")
    lines = data["lines"]
    amounts = {}
    for name, line in lines.items():
        initial = subtotal(line, inputs)
        if initial is not None:
            amounts[name] = [initial, subtotal(line, dict(inputs, ordered=q))]
    views = {}
    for name, slots in data["views"].items():
        # Rules see the displayed expressions, never the view name or expected outputs.
        visible = [lines[key] if key is not None else None for key in slots]
        views[name] = review(visible, inputs, q)
    return dict(subtotal_before_and_after_probe=amounts, views=views)


def replay():
    report = dict(historical=historical(read("historical_counts.json")),
                  synthetic=synthetic(read("synthetic.json")))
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
        print("Historical aggregates only (no model rerun):")
        for name, row in result["historical"]["SR02L"].items():
            hit, n = row["localization"]
            selected = row["mention_only"]["false_approval"]
            print(f"{name}: localized {hit}/{n}, selected restatement {selected}/3")
        print("Synthetic rules (not model predictions):")
        for view, picks in result["synthetic"]["views"].items():
            print(view, picks)
        print("PASS_EVIDENCE_DELETION")
