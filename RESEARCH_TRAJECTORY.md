# From more observations to better decisions | DEO 연구 궤적

[English retrospective](research/aimo-interp/postmortem/README.md) · [한국어 회고](research/aimo-interp/postmortem/README_KR.md) · [Source IDs](research/aimo-interp/postmortem/evidence.json)

This is a retrospective reconstruction of how the question changed, not a preregistration. Each row names the comparison that made the previous question insufficient.

| Stage | What we observed | What we ask next |
| --- | --- | --- |
| Oct 21–22: observation | V19.1 and V20 obtained 14/14 forward observations each under shadow policies. A separate 96-response replay estimated completion, not robustness. E01–E03 | Can the signal discriminate robust from fragile solutions on unseen families? |
| Oct 28–30: selection | Two readers together stayed at 33/43 despite a correction and a loss. Some working checkers were absent from the submitted path. E04, E16 | Which observations actually reach a decision, and what does each override cost? |
| Oct 31: availability | V33 SMALL returned 14 CPU predictions. Eleven inputs were unsupported and three probe attempts stopped before a forward pass. E05, E10 | Was a signal absent, unreadable or simply never measured? |
| Nov 1: downstream use | V04 verified 24 local claims but linked none explicitly to later use. No predictions changed. E06 | Can a reader separate incomplete evidence from an observed contradiction? |
| Late runs: intervention | V04.1 and V06 each completed one contrast despite a 27,366-token difference. MaxDrop changed seven decisions, correcting two and damaging five under fixed labels. E07–E09, E11–E12, E17 | Do matched interventions preserve good answers as well as recover bad ones? |
| December: transfer | The exposed baseline reproduced 43/43. A fresh CPU fit predicted true on every evaluation row (11/18; balanced accuracy 0.5). E13, E15 | Does evidence add value beyond a same-split predictor on independent data? |

## A test that would change our interpretation

The stored prefix ended with `77`. One more token completed `777`, which appeared in a later expression. The final answer was not observed (E14). A reader that calls the prefix a settled arithmetic error fails this control. A reader that calls the whole solution correct fails it too.

Compare the same classifier with and without evidence features on paired, held-out problem families. Count corrections and damage separately, including fallback cases. If the paired net gain is nonpositive, do not claim better classification on that set. If fewer cases receive decisions, report the coverage change rather than treating abstentions as successes. See the [experiment checklist](docs/RESEARCH_CHECKLIST.md).

[Follow-up 01: the correction-damage paradox](experiments/01-correction-damage-paradox/README.md) asks a narrower question first: can one threshold separate corrections from damage? The paired development counts and synthetic controls are not the held-out study proposed above.

[Follow-up 02: evidence deletion](experiments/02-evidence-deletion/README.md) asks what a new signal must distinguish. A reviewer may find evidence when present yet cite a restatement when it disappears. The synthetic controls hold the number constant while changing which input produces it. They do not establish a gain in model accuracy.

[Follow-up 03: correction propagation](experiments/03-correction-propagation/README.md) asks whether the corrected value reached the report. The archived Fibonacci explanation contains conflicting counts, but the final factorization used the right one. Separate synthetic traces isolate stale reads at three stages without changing the answer.

## 연구 질문이 바뀐 과정

처음에는 모델 내부를 더 많이 관측하면 판단이 나아지는지 물었습니다. 그러나 관측만 기록하는 정책에서는 결과가 달라질 수 없었습니다. 개발 자료에서 33/43이 유지된 경우에도 정답 하나를 되찾고 다른 하나를 잃었습니다. 같은 점수가 같은 경로를 뜻하지 않았습니다.

V33의 특정 실행은 신호를 얻지 못했고, V04는 국소 검산에 성공했지만 후속 사용을 확인하지 못했습니다. 다른 실행에서는 실제 GPU 관측을 해도 완결된 비교가 한 건에 그쳤습니다. 관측 실패, 연결 미검출, 판정 유지의 원인을 하나로 묶지 않기로 했습니다.

저장된 응답의 마지막 숫자 `77`은 다음 토큰에서 `777`로 완성되어 뒤 계산에 사용됐습니다. 관측이 끊긴 위치에서는 오답 확정을 보류해야 하지만, 이어진 식을 확인했다고 전체 정답까지 확정할 수도 없습니다. 다음 실험은 같은 입력과 예산에서 근거를 추가했을 때 교정이 손상을 넘어서는지, 그 과정에서 판단을 내린 비율은 유지되는지 비교합니다. 아직 실측 결과는 없습니다.

[후속 연구 01: 교정과 손상의 역설](experiments/01-correction-damage-paradox/README_KR.md)에서는 먼저 단일 문턱으로 교정과 손상을 구별할 수 있는지 물었습니다. 기존 개발 자료의 집계와 합성 대조이며 위에서 제안한 독립 검증 실험과 구분합니다.

[후속 연구 02: 근거 삭제 후에도 유지되는 승인](experiments/02-evidence-deletion/README_KR.md)에서는 어떤 신호가 더 필요한지 물었습니다. 근거를 찾던 검토자가 삭제 후에는 재진술을 지목한 관측에서 출발해, 같은 숫자를 다른 항목에서 가져오는 합성 대조를 만들었습니다. 모델 정확도 향상을 확인한 것은 아닙니다.

[후속 연구 03: 수정값의 후속 사용](experiments/03-correction-propagation/README_KR.md)에서는 수정한 값이 최종 계산까지 전달됐는지 물었습니다. 기존 피보나치 설명에는 상충하는 개수가 남았지만 최종 인수분해에는 올바른 값이 쓰였습니다. 별도 합성 경로로 답은 그대로인 채 서로 다른 세 단계에서 이전 값이 들어오는 경우를 구별했습니다.
