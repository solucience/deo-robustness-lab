# After AIMO INTERP — the DEO approach, findings, and strategic lessons

Solucience · DEO Math · December 20, 2026 · Post-challenge retrospective

[한국어](README_KR.md) · [Original SCOPE TRACE V04 research companion](https://github.com/solucience/deo-research-audit/blob/3cb07708ab31bfcd0d59f2b05b01b27969d190fe/research/aimo-interp/README.md) · [Evidence and sources](evidence.json) · [DEOMATH.ORG](https://deomath.org/?utm_source=github)

## 1. The challenge

The 2026 NeurIPS AIMO Interpretability Challenge asked entrants to classify a mathematical problem–model pair according to whether the model's solution was robust under perturbations preserving its deductive structure. MAIN covered five models and SMALL covered four models below 10B parameters. The organizers reported 154 participating teams, 1,858 submitted systems, and a final hidden evaluation of 89 problem–model pairs. Prediction runs had a 3,600-second budget and executed without internet access.

On September 19, the rule prohibiting extra labeled data was retired. This was an opportunity to reassess cheap model-specific supervised and label-free readouts alongside our original observation-driven research strategy. We have no causal evidence that the change determined our score. [Challenge rules and FAQ](https://aimo-interp.github.io/#faq) · [Official results](https://aimo-interp.github.io/winners.html)

## 2. What the final presentations showed

| Track | First | Second | Third |
|---|---|---|---|
| MAIN | 79.6% · hidden-state prediction of reasoning length | 75.0% · answer validity after interruption | 73.4% · internal-state divergence under a harmless edit |
| SMALL | 87.1% · probes around expressions of doubt | 85.5% · label-free length probes | 80.6% · internal perturbation and answer consistency |

Several different observations proved useful on the final evaluation. Reasoning length could even serve as a training target without robustness labels. Similar aggregate scores leave open whether methods recognize the same errors or complementary ones. Establishing that requires comparisons on individual matched cases. [Organizers' winners announcement, December 16, 2026](https://aimo-interp.github.io/winners.html)

Our archived official validation scores and the final hidden scores above belong to different evaluation sets. SCOPE TRACE V04 was neither a winning entry nor a selected presentation. This retrospective does not revise the standings or estimate our hidden score.

**Research context.** Work on mathematical reasoning was expanding from predicting failures to intervening on repetitive generation and checking newly generated proofs. We ask which corrections reach later computations and which previously correct decisions survive. [Timeline and sources](../RESEARCH_CONTEXT_ADDENDUM.md) · [Research trajectory](../../../RESEARCH_TRAJECTORY.md)

## 3. What we tried during the competition

| Date and experiment | Observation | Result and scope |
|---|---|---|
| Oct 21, V19.1/V20 | Selected-layer activations, forced answer-token likelihood, choice-order and no-problem controls | Both remote SMALL runs obtained 14/14 actual forward observations and scored 9/14. No final decisions changed; both used a SHADOW policy. [E01] |
| Oct 22, Prefix Progress V01 | Repetition and diversity in the first 256 generated tokens to estimate usable completion | Replay of 96 stored responses across four models, with family separation. Some allocation opportunities improved, while geometry retained a loss. This did not train a hidden-state length regressor or establish robustness classification. [E02] |
| Oct 22, Echo Probe | Layerwise response to small perturbations and output stability | Five hand-constructed systems, each with 12 perturbations. Controls demonstrated stable incorrect outputs and large irrelevant-coordinate responses. No LLM was run. [E03] |
| Oct 28, trajectory and independent-reader audit | Model-specific partition, multiple readers, disagreement and shared errors | A two-boundary combination on public development data remained at 33/43, with one correction and one damaged prediction. Independent selection advantage was unestablished. [E04] |
| Oct 31, V33 | The last input token at hidden-state index 31 with 40 externally supplied DeepSeek probes and mean margin | A single-forward GPU readout was integrated. Scope was DeepSeek/default, with training-profile equivalence unverified. Its official experimental execution failed to obtain a GPU observation, as detailed below. [E05, E10] |
| Nov 1, SCOPE TRACE V04 | Condition contrasts, response provenance, mathematical checks and a downstream-use ledger | MAIN 14/21, 24 local checks verified, no explicit use links recognized and zero changes from the CPU baseline. [E06] |

Some of these research directions overlap with later prize-winning methods, especially reasoning progress, probing, perturbation and trajectory analysis. Their implementations, data and measured performance differ. V33 reused externally supplied probes; it did not learn a model-specific reasoning-length predictor. The unfinished task was to turn these observations into calibrated robustness predictions and compare their contribution.

## 4. What the representative and late submissions actually returned

Our representative MAIN submission, #1024796 (SCOPE TRACE V04), returned 21 valid predictions, of which 14 were correct (66.67%). Its CPU-first pipeline routed five cases through reader consensus, five through source-only observation followed by CPU return, ten through lack of certified contrasts and one through an incomplete path. Six generation arms yielded zero natural EOS events. Verification of 24 local mathematical claims did not yield an explicit downstream-use link or a changed final decision. [E06]

| Official validation run | Correct | Observed execution | Change from the 14/21 baseline |
|---|---:|---|---|
| SCOPE TRACE V04 #1024796 | 14/21 | No explicit downstream-use links recognized | 0 decisions |
| CUDA Ready V04.1 #1027516 | 14/21 | 7 successful CUDA cases, 58,200 generated tokens, 1 complete contrast | 0 decisions |
| Ready Separate V05 #1027581 | 14/21 | 7 successful CUDA cases, 46,220 generated tokens, 1 complete contrast | 0 decisions |
| Completion 16K V06 #1027683 | 14/21 | 7 GPU cases, 85,566 generated tokens, 1 complete contrast | 0 decisions |
| Joint CPU V04 #1027616 | 12/21 | Active CPU classifier | 0 corrections, 2 damages |
| Supported Linear V05 #1027702 | 13/21 | Active DeepSeek-specific CPU overrides | 0 corrections, 1 damage |
| Residual MaxDrop #1027693 | 11/21 | Aggressive auxiliary prediction selection | 2 corrections, 5 damages |

V33 SMALL #1027707 scored 9/14 (64.29%). Eleven rows were outside the probe's scope. Three DeepSeek child processes started and stopped with `PROBE_CUDA_EXPLICITLY_DISABLED`. There were zero reported forward calls and zero accepted GPU receipts. All fourteen predictions came from the frozen CPU path. [E07–E12, E17]

Correction and damage totals for the CPU variants were inferred from the aggregate score difference and aligned changed IDs, conditional on the same fixed labels. We did not reconstruct individual hidden labels for training. Comparing V04.1 and V06, the longer run generated 27,366 additional tokens and took 1,574.7 seconds instead of 1,138.1. The number of complete contrasts remained one. Both runs started fresh generations; this was not an intervention on one identical token path. [E07, E08]

## 5. Our strategic mistakes

### 5.1 Combining the research auditor and the score-facing classifier

The competition called for an accurate Boolean prediction within a finite budget. We joined that goal to a more elaborate investigation of mathematical evidence and its subsequent use. A conservative policy requiring supported mathematical contrasts before overriding the baseline helped contain damage. It also meant that very little new information reached the final decision. V04 and the later GPU runs preserved the CPU vector.

We would now first validate a cheap model-specific predictor in a fixed active comparison. We would then measure whether adding the evidence auditor produces additional corrections, damage or useful abstentions.

### 5.2 Requiring too much evidence before measuring a predictive signal

Prefix Progress explored usable completion from a short prefix. We withheld it from active classification because its relation to robustness was unvalidated, a defensible research decision. Our mistake was failing to follow it promptly with a simple fixed completion or length predictor and a direct assessment of its robustness signal. The winning length approaches provide independent evidence that such signals can be useful.

### 5.3 Recovering GPU execution without redesigning the observation budget

V33's failure occurred in a visibility-environment check before PyTorch import. Its worker treated several values from two visibility variables as one explicit-disable condition. The precise value that triggered it is unavailable in the archived logs. Earlier V19.1/V20 and later V04.1/V06 did perform GPU work, so a competition-wide GPU failure is inconsistent with our own records.

A minimal device check, short forward-pass experiment, and model-specific evaluation would have been a more economical early sequence than repeatedly expanding long multi-response contrasts. Resource protection, explicit termination records and a validated CPU fallback still matter. [E01, E05, E07, E08, E10]

### 5.4 Overestimating transfer from exposed development records

The archived V33 CPU baseline was correct on all 43 deduplicated public development problem–model pairs. It had already been exposed to this material. A DeepSeek CPU classifier that appeared beneficial in one public family-excluded selection damaged one official validation prediction. More aggressive CPU overrides caused further damage. Transfer requires independent families and matched comparisons. [E09, E11, E12, E13]

### 5.5 Delayed integration of already developed tools

Our October 30 code audit found that exact mathematical checkers and proof-obligation ledgers worked in earlier CPU controls, but the then-current V03 SMALL submission contained no callable ETE checker code. We should have audited the path from each developed tool to the submitted runtime earlier. The score effect of including those tools was never measured. [E16]

### 5.6 Insufficient isolation of the report's marginal contribution

We had accumulated many tools and local cases, but did not demonstrate how much the V04 use ledger improved official classification. The 24 local verifications and zero changed decisions leave that contribution unmeasured. A claim that we would have matched or surpassed the winning scores requires new experiments. We can report the completed research and its limits on the official prediction task separately.

## 6. Research questions specific to DEO

The challenge left us three concrete questions about information moving through reasoning.

- **Observation boundary.** A stored 972-token prefix ended in `77`. Its next generated token completed `777`, and a later expression used that value. Full completion and the final answer were unobserved. A local error verdict depends on whether the observed expression has actually been completed and used.
- **Revision continuity.** A Fibonacci response correctly factorized a count of `2×10^99` and ended at `199`, while an earlier explanation retained an inconsistent count. Final-answer agreement and consistency of the complete explanation require separate checks.
- **Evidence role.** Skywork selected the genuine derivation in all six placement and choice-rotation controls. After the derivation was deleted, Skywork and DeepSeek each approved the remaining restatement in three of three trials. Follow-up contrasts distinguished correct selection, false approval, explicit rejection and unreadable output. These repeated comparisons are correlated within a small number of problems.

These observations do not identify internal model circuits or establish general error rates. They provide concrete cases for testing whether one mathematical object, condition or revision is preserved through later computation and decision-making. DEO treats that as a question of conditional reuse, evidence auditing and selective observation. The [original research companion](https://github.com/solucience/deo-research-audit/blob/3cb07708ab31bfcd0d59f2b05b01b27969d190fe/research/aimo-interp/README.md) documents the cases and linked CPU replay tools. [E06, E14]

## 7. The next experiment

In December 2026, we prepared a local four-model GPU harness for Qwen 3.5 4B, Skywork 7B, OLMo 3 7B and DeepSeek 8B. The planned comparison uses the same model–problem inputs and a fixed prefix budget across methods:

1. The frozen V33 CPU classifier and a same-split refit of its original text features.
2. New direct hidden-state readouts, including diagnostics of the original DeepSeek probe.
3. New length predictors trained on unlabeled reference completions and an observed within-budget completion control.

There are 107 planned model–problem runs: 64 reference, 25 calibration and 18 family-separated evaluation. A CPU-only execution verified 30 of 30 protocol tests and byte-identical preservation of all 98 archived baseline files. The development-exposed frozen baseline reproduced 43/43 correct classifications, so this cohort cannot demonstrate an improved score over it. The newly fit 11-feature DEO control produced 11/18 on the separated evaluation rows, predicting True for every row (balanced accuracy 0.5). [E15]

Actual GPU measurements were pending when this text was prepared. The four models correspond to SMALL; a MAIN evaluation must also include GPT-OSS-120B and independent labels. The length readout is a small winner-inspired pilot, with full-scale reproduction of the winning approach deferred.

The experiment will report actual observation coverage, accuracy on matched rows, correction, damage and completion costs, while keeping CPU-fallback results visible. The next phase will measure the marginal effect of adding DEO evidence observations.

## 8. Public research and reproduction

This retrospective includes aggregate results, source identifiers and the next evaluation design. The [research companion](https://github.com/solucience/deo-research-audit/blob/3cb07708ab31bfcd0d59f2b05b01b27969d190fe/research/aimo-interp/README.md) links executable controls and CPU arithmetic. Run `python verify_evidence.py` in this directory to check the numerical consistency of the postmortem. Full historical GPU reproduction requires the retained source data and environment, which are outside this public bundle.

Our ongoing research investigates prediction quality and the relationship between evidence, later calculations, and agents' actual decisions. The method and tools are available through [DEOMATH.ORG](https://deomath.org/research/scope-trace-v04?utm_source=github).

ChatGPT and OpenAI Codex assisted with design, implementation, analysis of archived evidence, and writing. This retrospective draws on our own research records and the organizers' public results. Historical source identifiers and aggregate measurements are provided in [evidence.json](evidence.json).
