# Paired evaluation checklist

- [x] Separate public validation results from the organizers' hidden rankings.
- [x] Record historical execution paths, including unsupported inputs and CPU returns.
- [x] Check the four-model pilot's CPU validation record and mark mock calls separately.
- [ ] Freeze fresh problem families, independent labels, the split, models, budgets and fallback rules before evaluation. Check for development overlap.
- [ ] Compare a same-split text predictor, hidden-state and length readouts, then add the evidence features to the same predictor. Keep diagnostic probes distinct from trained readouts.
- [ ] Run matched GPU cases. Record coverage, unreadable signals, inference time, token cost, abstentions and actual final decisions.
- [ ] Publish paired corrections and damage, accuracy and balanced accuracy, including CPU fallbacks. Report missing pairs. Do not infer generalization from development replay.
- [ ] Record negative results and scope changes in the [trajectory](../RESEARCH_TRAJECTORY.md). Recheck provenance, redistribution rights and file hashes before any new release.
