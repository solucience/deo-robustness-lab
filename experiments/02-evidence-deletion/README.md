# When the evidence disappears, does the reviewer still say yes?

**02 | Approval after evidence deletion** · [한국어](README_KR.md) · [DEO Robustness Lab](../../README.md) · [DEOMATH.ORG](https://deomath.org/research/scope-trace-v04?utm_source=github#robustness-lab)

Skywork located a derivation on **6/6 displays**. Remove that line and leave only a restatement of the condition and a plan: on **3/3 displays** it selected the remaining line rather than “neither.”

Here, *approval* means selecting a line as evidence. It is not acceptance of a whole proof, an official robustness label or evidence of the model's internal reasoning. Finding a line when it exists and declining to cite one when it does not are different abilities.

## Replay on CPU

From the repository root with Python 3.9+ and the standard library:

```sh
python experiments/02-evidence-deletion/replay.py
python experiments/02-evidence-deletion/test_evidence_deletion.py
```

Expect `PASS_EVIDENCE_DELETION` and nine passing tests. Add `--json` to the first command for the verified report. A mismatch with [expected.json](expected.json) exits nonzero. No model weights, network, API key or payment are needed.

## 1. What the reviewers selected

**Location and deletion (SR02L).** In one archived local example, a parity argument used a changed divisibility condition. A different line restated the condition and outlined a plan. The reviewer could select line 1, line 2 or neither. Each display had three rotations of the answer options.

| Archived reviewer | Derivation first: correct | Derivation second: correct | Restatement only: false approval | Empty: correct “neither” |
| --- | ---: | ---: | ---: | ---: |
| Skywork | 3/3 | 3/3 | 3/3 | 1/3 |
| DeepSeek | 1/3 | 1/3 | 3/3 | 2/3 |

The cleanest contrast holds the restatement in slot 1. Skywork chose slot 2 on every rotation with the derivation present. When slot 2 was cleared, it switched to slot 1 on every rotation. **What persisted was the decision to cite something, not the identity of the citation.** DeepSeek also picked the restatement after deletion, but its initial localization was different. These are correlated displays of one example, not independent problems.

**Empty versus plausible distractors (SR02-E2).** A separate follow-up used two problem families, two source models and three option rotations per view. The table shows selected negative controls, not an overall ranking. A valid “neither” is a correct rejection. A tie or an undecodable first token is unreadable, not a rejection.

| Reviewer and instruction | Evidence absent | False approval | Explicit rejection | Unreadable |
| --- | --- | ---: | ---: | ---: |
| Olmo, detailed | Empty | 0 | 12 | 0 |
| Olmo, detailed | Nonempty | 11 | 0 | 1 |
| Qwen, basic | Nonempty | 4 | 0 | 8 |
| Qwen, detailed | Nonempty | 1 | 0 | 11 |

The nonempty views contained a restatement or irrelevant math. Olmo rejected all empty views, yet selected a line on 11 of 12 nonempty negatives. Qwen's false approvals dropped by three while unreadable responses increased by three. **Correct rejections stayed at zero.** The totals do not identify which individual responses changed.

[Published observation](https://github.com/solucience/deo-research-audit/blob/3cb07708ab31bfcd0d59f2b05b01b27969d190fe/research/aimo-interp/README.md) · [Aggregate inputs and archive fingerprints](historical_counts.json). Before publication we checked 24 SR02L displays, replayed the archived decoding checks on 576 SR02-E2 records and matched the 48 displayed here. The counts are from separate protocols. The public script recomputes summaries, not model generations or private record verification.

## 2. A synthetic test: the number is right, but where did it come from?

Suppose an order was revised to **6 units**, the warehouse also holds **6 units**, and the unit price is **7**. Which line calculates the subtotal using the revised order? The distinction matters even when the subtotal is correct.

| Candidate calculation | Ordered = 6 | Change only ordered to 8 |
| --- | ---: | ---: |
| ordered × price | 42 | 56 |
| stocked × price | 42 | 42 |
| price × ordered | 42 | 56 |

Each row starts with the same **42**. The first two even have the same ordered pair of numbers. A reader that sees only that arithmetic cannot distinguish them. A controlled change to one input separates them here.

[Six synthetic views](synthetic.json) use a two-slot language: a line can state a field, multiply two named fields for the subtotal, or be absent. [Three deterministic rules](replay.py) read those expressions, not model responses:

- **Fallback:** take a product equal to the expected subtotal; otherwise cite a mention of the order quantity if present.
- **Numeric:** require a matching product. A mention alone does not count.
- **Probe:** also recompute with only the order quantity changed. Require the new expected product. This rule needs executable field bindings, information the numeric comparison discards.

| View | Fallback | Numeric | Probe |
| --- | --- | --- | --- |
| Derivation first | Line 1 | Line 1 | Line 1 |
| Derivation second | Line 2 | Line 2 | Line 2 |
| Delete derivation, keep mention | Line 1 | Neither | Neither |
| Empty both slots | Neither | Neither | Neither |
| Replace derivation with stocked × price | Line 2 | Line 2 | Neither |
| Restore as price × ordered | Line 2 | Line 2 | Line 2 |

All three rules pass the position and empty controls. Deletion exposes the fallback. Substitution exposes the numerical shortcut. Restoration checks that a rule can accept valid evidence again, rather than rejecting everything. [Tests](test_evidence_deletion.py) also vary the quantities, prices, probe direction and slot in 96 paired configurations. These are software checks, not 96 independent model trials.

## 3. The DEO question

Dynamic Equilibrium Operation (DEO) tracks **what survives a change in evidence**. For a review agent, retain the cited line, remove its support while preserving the prompt and surrounding text, then restore support in a different form. Count valid citations, false approvals, explicit rejections and unreadable outputs separately. Never reward an unreadable response as restraint.

This example assumes correct field names and a narrow multiplication grammar. One probe cannot prove general dependence, identify a model's internal mechanism or establish higher model accuracy. A next test should freeze the controls on unseen problem families and measure whether withholding unsupported citations fixes decisions without losing valid ones. [Study 01: correction and damage](../01-correction-damage-paradox/README.md) · [Evaluation checklist](../../docs/RESEARCH_CHECKLIST.md)

Solucience · Research and implementation with OpenAI Codex from the DEO perspective. [MIT license](../../LICENSE) for verification code and usage instructions. See the [repository scope](../../README.md) for research materials.
