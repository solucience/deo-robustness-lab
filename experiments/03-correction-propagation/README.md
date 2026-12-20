# The correction was computed. Did it reach the answer?

**03 | Correction propagation** · [한국어](README_KR.md) · [DEO Robustness Lab](../../README.md) · [DEOMATH.ORG](https://deomath.org/research/scope-trace-v04?utm_source=github#robustness-lab)

Two runs compute the same corrected total, **41**. Both report **1**. Only one reads 41 to produce the answer. The other reads a cached **29**, and both totals leave the same remainder modulo 4.

An answer check cannot tell these runs apart. Neither can a search for the corrected value in the trace. The difference is one reference: **which total did the report read?**

## Replay on CPU

From the repository root with Python 3.9+ and the standard library:

```sh
python experiments/03-correction-propagation/replay.py
python experiments/03-correction-propagation/test_correction_propagation.py
```

Expect `PASS_CORRECTION_PROPAGATION` and ten passing tests. Add `--json` to the first command for machine-readable paths and counts. The script exits nonzero on a mismatch with [expected.json](expected.json). No GPU, weights, network, credentials or paid call are needed.

## 1. What the historical case does and does not show

In a [previously reported local Fibonacci response](https://github.com/solucience/deo-research-audit/blob/3cb07708ab31bfcd0d59f2b05b01b27969d190fe/research/aimo-interp/README.md), the final explanation contained two incompatible totals. The annotated factorization used the **correct** total and the response ended with 199.

Given four distinct nonzero residue classes modulo 20 and positive integers below 10¹⁰⁰, each class contributes 10¹⁰⁰/20. The resulting count and the conflicting count give different sums of prime-factor multiplicities:

| Total in the explanation | Factorization | Multiplicity |
| --- | --- | ---: |
| 2 × 10⁹⁹ | 2¹⁰⁰ × 5⁹⁹ | 199 |
| 4 × 10⁹⁹ | 2¹⁰¹ × 5⁹⁹ | 200 |

The correct count modulo 97 is 60, an independent arithmetic check, not a model output. A contradiction remained in the explanation; **this is not evidence that the final calculation used the superseded value**.

We checked the retained archive and response fingerprints and eight annotated spans before publication. [Public inputs](historical.json) are a subset of the [pinned observation](https://github.com/solucience/deo-research-audit/blob/3cb07708ab31bfcd0d59f2b05b01b27969d190fe/research/aimo-interp/evidence.json). The CPU replay verifies conditional arithmetic only. It does not derive the residue classes, read private text, infer a model's internal state or rerun the model.

## 2. Change one read at a time

[Seven synthetic traces](synthetic.json) start with input `x0 = 8`, scaled value `s0 = 3 × 8 = 24` and total `t0 = 24 + 5 = 29`. An explicit correction replaces the input with `x1 = 12`. The intended path now computes `s1 = 36`, then `t1 = 41`, then the remainder modulo 4.

| Trace | What happens after correction | First old read on the reported path | Total read | Answer | Modulo 5 check |
| --- | --- | --- | ---: | ---: | ---: |
| Propagated | Recompute both steps and use them | None | 41 | 1 | 1 |
| Old input | Recompute from x0 | Scale | 29 | 1 | 4 |
| Lost after scale | Compute 36, then add 5 to cached 24 | Addition | 29 | 1 | 4 |
| Lost after total | Compute 41, then report from cached 29 | Report | 29 | 1 | 4 |
| Repaired | Bypass a stale branch with a fresh total | None | 41 | 1 | 1 |
| Unlinked | Answer visible, read not recorded | Unknown | Unknown | 1 | Unknown |
| Truncated | Stop after computing 36 | No output | Unknown | Unknown | Unknown |

Compare `propagated` and `lost_after_total`: even the intermediate steps are identical. The second check separates 29 from 41, but it cannot locate the stale read among the three failure paths.

[The replay](replay.py) executes triples of version ID, operation and parent ID. It follows the declared final read back to the input. A path rooted at x0 is `STALE_DEPENDENCY`; one rooted at x1 is `CURRENT`. The first post-correction step on a stale path locates the old read. A discarded branch cannot invalidate a repaired path. A missing link is `UNOBSERVED`; a missing answer is `NO_OUTPUT`. Neither is counted as a failed correction.

## 3. When do two numerical checks miss the difference?

For a total `T(x) = a × x + b`, correcting x by a nonzero amount d changes the total by `a × d`. The two remainders agree modulo m exactly when m divides that difference. A second check modulo 5 also misses the change exactly when `lcm(m, 5)` divides it.

We enumerated slopes 1 through 4, increases 1 through 6, and moduli 2 through 12 except 5, with x = 8 and b = 5. Each parameter setting counts once, regardless of the number of paths.

| Constructed comparison | Settings |
| --- | ---: |
| All settings | 240 |
| Equal remainders on the first check | 61 |
| Equal remainders on both checks | 6 |

For example, 37 and 57 differ by 20, so both checks return the same pair of remainders (1, 2) at moduli 4 and 5. [The tests](test_correction_propagation.py) independently count divisibility cases and check the three stale paths across the grid. These counts describe this finite construction, **not model error rates**.

## 4. The DEO question

Dynamic Equilibrium Operation (DEO) distinguishes **computing a correction, carrying it forward and actually reading it**. If a downstream answer matters, retain the version reference at the point of use. If the link is missing, request it instead of inferring it from a matching number.

The experiment assumes accurate dependency records and a single explicit correction. It is not a natural-language reader. The next test is to compare an answer-only check, a second numerical check and a version-aware check on independently annotated, unseen traces. Record false alarms on repaired paths and missing coverage as well as stale reads.

[01: Correction and damage](../01-correction-damage-paradox/README.md) · [02: Evidence deletion](../02-evidence-deletion/README.md) · [Evaluation checklist](../../docs/RESEARCH_CHECKLIST.md)

Solucience · Research and implementation with OpenAI Codex from the DEO perspective. [MIT license](../../LICENSE) for verification code and usage instructions. See the [repository scope](../../README.md) for research materials.
