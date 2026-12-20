# Can better detection make robustness decisions worse?

**01 | The correction-damage paradox** · [한국어](README_KR.md) · [DEO Robustness Lab](../../README.md) · [DEOMATH.ORG](https://deomath.org/research/scope-trace-v04?utm_source=github#robustness-lab)

A stricter classifier caught **7 more fragile cases** but rejected **11 more robust cases**. Undoing every change fixed the damage and erased every correction. Could a partial rollback keep the improvements?

The historical counts alone cannot answer that question. Below, two constructed examples have **the same predictions on every case before and after the change**, yet only one admits a damage-free partial rollback that keeps both corrections.

## Replay on CPU

From the repository root, run either command with Python 3.9+ and the standard library. No model, network, account or paid call is needed.

```sh
python experiments/01-correction-damage-paradox/replay.py
python experiments/01-correction-damage-paradox/test_replay.py
```

Expect `PASS_CORRECTION_DAMAGE` and eight passing tests. Add `--json` to the first command to get the verified report instead of the text summary. The script checks [expected.json](expected.json) and exits nonzero on a mismatch.

## 1. What changed in the development run?

Here the prediction is whether a model's reasoning is robust to a problem variation, **not** whether a particular answer is mathematically correct. A correction changes an incorrect classification to correct. Damage changes a correct classification to incorrect. Both are measured against the same baseline on paired cases.

| Policy | Robust correctly classified | Fragile correctly classified | Total correct | Balanced accuracy |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 29/31 | 4/12 | 33/43 | 63.44% |
| Candidate | 18/31 | 11/12 | 29/43 | 74.87% |
| Full rollback | 29/31 | 4/12 | 33/43 | 63.44% |

All 18 flips were from robust to fragile. Ordinary accuracy weights each case equally. Balanced accuracy averages the two class recalls, giving each class half the weight. With just 12 fragile cases and 31 robust cases, the two objectives disagree:

- Change in accuracy: `(7 - 11) / 43 = -9.30 percentage points`.
- Change in balanced accuracy: `(7/12 - 11/31) / 2 = +11.42 percentage points`.

Deltas use unrounded fractions. Neither objective is universally preferable. If each missed fragile case costs more than 11/7 times a false rejection of a robust case, the candidate reduces that two-error cost on this sample, ignoring intervention costs. That ratio is a break-even point, not an estimate of real costs.

**Source and scope.** This is a retrospective analysis of 43 repeatedly used development rows from 20 problem families. The archived CPU study held out each family in turn, using inner family splits to choose among thresholds 0.50 to 0.90 in 0.05 steps by family-weighted balanced recall. The baseline used 0.50. The table reports pooled out-of-fold rows, not the inner selection objective. This is not the official MAIN result, a new GPU run or an independent generalization test.

[Historical counts](historical_counts.json) contain six nonempty transition groups and fingerprints of two retained reports. Their counts were checked against the stored predictions and reference labels before publication. The public code recomputes the arithmetic and reverses the transitions. It does **not** reconstruct private inputs, verify the withheld files, retrain a classifier or recover historical scores.

## 2. What do the endpoint counts hide?

[The synthetic fixture](synthetic.json) has 12 invented rows. Predict robust when the integer score is at least the threshold. Raise the threshold from 50 to 75, then lower it to 60. The numbers are illustrative, not fitted probabilities or historical thresholds.

Both arms start at 9/12 correct and end at 8/12 before rollback. Both correct two cases and damage three. The only difference is that S04 and S05 exchange scores. The overall score histogram and both endpoint decisions for every row stay fixed.

| Row that changes at 75 | Reference | Mixed score | Separated score |
| --- | --- | ---: | ---: |
| S03 | Fragile | 55 | 55 |
| S04 | Robust | 55 | 65 |
| S05 | Fragile | 65 | 55 |
| S06 | Robust | 65 | 65 |
| S07 | Robust | 70 | 70 |

At 60 only scores below 60 in this band retain the change to fragile:

| Control | Corrections kept | Damage left | Damage repaired | Corrections lost | Correct |
| --- | ---: | ---: | ---: | ---: | ---: |
| Mixed | 1 | 1 | 2 | 1 | 9/12 |
| Separated | 2 | 0 | 3 | 0 | 11/12 |

In the mixed arm, S03 and S04 tie at 55. Every threshold that keeps even the first correction must retain at least one error. In the separated arm, both fragile cases lie below both 65s. At 60 we can keep both corrections without retaining any damage.

The code sweeps all 26 integer thresholds from 50 to 75. The maximum number of corrections at zero damage is **0 versus 2**. This uses reference labels after the fact to measure what a single threshold could achieve, not to select a live policy.

As a check, [the tests](test_replay.py) place two fragile labels in all ten possible pairs of the five fixed mixed-score positions. Only the pair at 55 permits a damage-free gain. This is a finite enumeration, **not** a success probability or ten model experiments.

## 3. The DEO question

Dynamic Equilibrium Operation (DEO) follows the same case through the original decision, intervention and rollback. In the mixed arm, 9/12 after partial rollback looks like baseline performance, but two cases have traded places. A total score misses both the repair and the new error.

Before adjusting a threshold again, ask **whether the available observation separates the cases you want to keep from those you want to undo**. If it cannot, test a genuinely different signal against a threshold-only control. Freeze the rule on development families, then compare corrections, damage, coverage and cost on untouched families. This example does not establish that a new signal works. [Next evaluation checklist](../../docs/RESEARCH_CHECKLIST.md)

Solucience · Research and implementation with OpenAI Codex from the DEO perspective. [License](../../LICENSE) for verification code and usage instructions. See the [repository scope](../../README.md) for research materials.
