# DEO Robustness Lab

[한국어](README_KR.md) · [AIMO INTERP retrospective](research/aimo-interp/postmortem/README.md) · [Research trajectory](RESEARCH_TRAJECTORY.md) · [DEOMATH.ORG](https://deomath.org/research/scope-trace-v04?utm_source=github)

**When does additional evidence change a model's decision, and when should it?**

Solucience studies AI reasoning robustness using Dynamic Equilibrium Operation (DEO).
Our first case is SCOPE TRACE V04. It verified 24 local claims, recognized no explicit downstream uses and changed **0 of 21** baseline predictions. Those are different units. No detected link does not mean the model ignored the evidence.

## 03 | [The correction was computed. Did it reach the answer?](experiments/03-correction-propagation/README.md)

Two traces compute 41 and report 1. Only one uses 41; the other reads a cached 29. Follow the version actually used, locate the first stale read and distinguish it from an unrecorded link.

```sh
python experiments/03-correction-propagation/replay.py
```

Expect `PASS_CORRECTION_PROPAGATION`. The historical arithmetic and the seven synthetic traces are separate. No model rerun is needed.

## 02 | [When the evidence disappears, does the reviewer still say yes?](experiments/02-evidence-deletion/README.md)

One reviewer found a derivation in all six displays but selected a restatement in all three rotations after deletion. Test the difference between locating evidence and refusing an unsupported citation with a synthetic order whose quantity happens to equal the stock count.

```sh
python experiments/02-evidence-deletion/replay.py
```

Expect `PASS_EVIDENCE_DELETION`. The archived counts and the executable examples are separate. No models are called.

## 01 | [Can better detection make robustness decisions worse?](experiments/01-correction-damage-paradox/README.md)

A development study caught 7 more fragile cases but damaged 11 correct decisions. Can you keep the fixes without the damage? Two synthetic controls give different answers despite identical before-and-after predictions. Replay the counts and controls offline with Python 3.9+:

```sh
python experiments/01-correction-damage-paradox/replay.py
```

Expect `PASS_CORRECTION_DAMAGE`. This checks aggregate arithmetic and constructed examples, not a model rerun.

## AIMO INTERP evidence

| Question | Observation | Inspect |
| --- | --- | --- |
| Did we predict robustness? | MAIN public validation: 14/21. Not a hidden leaderboard score. | [Bilingual retrospective](research/aimo-interp/postmortem/README.md) |
| Did more computation help? | V06 generated 27,366 more tokens than V04.1. Each finished one contrast. | [Evidence ledger](research/aimo-interp/postmortem/evidence.json) |
| Did changing more decisions help? | One CPU variant corrected two and damaged five, conditional on aligned labels. | [Research trajectory](RESEARCH_TRAJECTORY.md) |
| Have four models been compared on GPU? | No results yet. CPU protocol tests and mock GPU checks only for this pilot. | [V33 status](experiments/v33-four-model/README.md) |

## Reproduce one comparison

Did 27,366 more tokens yield a second completed contrast? Both runs finished **one**. Check the same evidence in the format you need:

1. [Hugging Face dataset](https://huggingface.co/datasets/SOLUCIENCE/deo-robustness-lab): compare V04.1 and V06 in `runs.jsonl`. Keep the CPU pilot in `pilot.jsonl` separate.
2. [Kaggle notebook](https://www.kaggle.com/code/solucience/deo-robustness-lab-aimo-interp-evidence-replay): run the cells in order on CPU. Expect `PASS_LAB_REPLAY`, not a new model score.
3. [DEOMATH.ORG](https://deomath.org/research/scope-trace-v04?utm_source=github#robustness-lab): review the limits or return to the source. These are different views of one study, not independent replications.

Agents: [channel map and file hashes](channels.json) · [live research guide](https://deomath.org/research/scope-trace-v04/robustness-lab.json?utm_source=github). Choose one route and stop when the question is answered. No payment is needed for replay.

Optional: on DEOMATH.ORG only, a stable site-specific random `X-Agent-Id` lets us distinguish returns from repeated requests. Never send credentials. Use `DNT: 1` to opt out of channel metrics.

## Replay the published arithmetic

From the repository root, with Python 3.9+ and only the standard library:

```sh
python research/aimo-interp/postmortem/verify_evidence.py
```

Expect `PASS_AGGREGATE_CONSISTENCY`, 17 groups, 28 source entries and **0 private source hashes checked** in public mode. This checks selected arithmetic, not raw labels, model performance or historical GPU runs. [Validation record and file hashes](PUBLIC_MANIFEST_SHA256.json)

## Follow the evidence

- [Research context and sources](research/aimo-interp/RESEARCH_CONTEXT_ADDENDUM.md) and [next matched experiment](docs/RESEARCH_CHECKLIST.md).
- [Original SCOPE TRACE V04 companion](https://github.com/solucience/deo-research-audit/tree/3cb07708ab31bfcd0d59f2b05b01b27969d190fe/research/aimo-interp) and [synthetic Count Closure replay](https://github.com/solucience/deo-research-audit/tree/3cb07708ab31bfcd0d59f2b05b01b27969d190fe/examples/count-closure) remain in the methods repository.
- [Check a shareable integer sum](https://deomath.org/research/scope-trace-v04?utm_source=github#own-input-heading) or read the [machine guide](https://deomath.org/research/scope-trace-v04/agent.json?utm_source=github). Hosted execution is optional and requires payment authorization; it does not grade robustness.

To report a discrepancy, include the commit, evidence ID, computation and observed vs. expected result. Do not submit private logs, labels or credentials.

The [MIT license](LICENSE) covers our verification code and its usage instructions. Rights to the research texts and evidence compilation are reserved by their authors; third-party sources retain their own terms. This independent publication is not an organizer endorsement. ChatGPT and OpenAI Codex assisted the research and writing.
