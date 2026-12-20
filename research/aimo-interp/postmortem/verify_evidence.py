"""Recheck aggregate arithmetic and optionally verify retained source hashes (CPU only)."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re


def require(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive-root", type=Path)
    parser.add_argument("--prior-release-root", type=Path)
    parser.add_argument("--gpu-package-root", type=Path)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    evidence = json.loads((here / "evidence.json").read_text(encoding="utf-8"))
    own = evidence["own_validation"]
    v04, v33 = own["v04"], own["v33"]
    require(sum(v04["routes"].values()) == v04["total"] == v04["valid"] == 21,
            "V04 route or output count mismatch")
    require(v04["correct"] == own["main_baseline_correct"] == 14 and v04["cpu_changes"] == 0,
            "V04 baseline discrepancy")
    require(v04["explicit_use_links"] == 0 and v04["natural_eos"] == 0,
            "V04 observation count discrepancy")
    gpu = {row["id"]: row for row in own["gpu_main"]}
    for row in gpu.values():
        require(row["correct"] == 14 and row["total"] == 21 and row["gpu_cases"] == 7
                and row["full_contrasts"] == 1 and row["changed"] == 0,
                f"Unexpected GPU comparison result: {row['id']}")
    token_delta = gpu[1027683]["generated_tokens"] - gpu[1027516]["generated_tokens"]
    elapsed_delta = round(gpu[1027683]["elapsed_seconds"] - gpu[1027516]["elapsed_seconds"], 1)
    require(token_delta == 27366 and elapsed_delta == 436.6, "GPU budget comparison discrepancy")
    for row in own["active_cpu_main"]:
        require(row["total"] == own["main_total"], f"Different denominator: {row['id']}")
        delta = row["correct"] - own["main_baseline_correct"]
        require(row["corrections"] + row["damage"] == row["changed"]
                and row["corrections"] - row["damage"] == delta,
                f"Correction/damage count discrepancy: {row['id']}")
    require(v33["unsupported"] + v33["children_started"] == v33["cpu_returned"] == v33["total"] == 14,
            "V33 routing count discrepancy")
    require(v33["gpu_forward"] == v33["accepted_receipts"] == 0 and v33["correct"] == 9,
            "V33 observation count discrepancy")
    local = evidence["local_research"]
    dual = local["dual_boundary"]
    require(dual["after_correct"] - dual["before_correct"] == dual["corrections"] - dual["damage"],
            "Dual boundary net correction discrepancy")
    cut = local["token_boundary"]
    require(cut["saved_tokens"] + cut["added_tokens"] == cut["total_tokens"] == 1393
            and int(cut["completed_value_text"]) == 407 + 370,
            "Continuation arithmetic discrepancy")
    fib = local["revision"]
    count = 2 * 10 ** 99
    require(count % 97 == fib["external_mod97_check"] == 60 and 100 + 99 == fib["final_answer"] == 199,
            "Count arithmetic discrepancy")
    nxt = evidence["next_experiment"]
    require(nxt["reference_rows"] + nxt["calibration_rows"] + nxt["evaluation_rows"] == nxt["pilot_rows"] == 107,
            "Pilot cohort count discrepancy")
    require(nxt["refit_total"] == nxt["evaluation_rows"] and nxt["refit_correct"] == 11
            and nxt["real_gpu_calls_at_preparation"] == 0 and nxt["development_exposed"] is True,
            "Pilot evidence scope discrepancy")

    sources = evidence["sources"]
    for name in ("README.md", "README_KR.md"):
        referenced = set(re.findall(r"E\d{2}", (here / name).read_text(encoding="utf-8")))
        require(referenced <= sources.keys(), f"Unknown source identifier in {name}")
    roots = {"archive": args.archive_root, "prior_release": args.prior_release_root,
             "gpu_package": args.gpu_package_root}
    verified, catalogued = 0, 0
    for identifier, group in sources.items():
        for item in group["files"]:
            catalogued += 1
            require(re.fullmatch(r"[0-9a-f]{64}", item["sha256"]) is not None,
                    f"Invalid digest: {identifier}")
            root = roots[item["root"]]
            if root is not None:
                root = root.resolve()
                path = (root / item["relative_path"]).resolve()
                require(path.is_relative_to(root), f"Unexpected source path: {identifier}")
                require(hashlib.sha256(path.read_bytes()).hexdigest() == item["sha256"],
                        f"Retained source hash mismatch: {identifier}/{item['relative_path']}")
                verified += 1
    print(json.dumps({"status": "PASS_AGGREGATE_CONSISTENCY", "source_groups": len(sources),
                      "catalogued_source_files": catalogued, "verified_retained_source_hashes": verified,
                      "gpu_token_delta": token_delta, "gpu_elapsed_delta_seconds": elapsed_delta,
                      "historical_gpu_reproduction": "NOT_RUN",
                      "independent_hidden_score": "UNMEASURED"}, indent=2))


if __name__ == "__main__":
    main()
