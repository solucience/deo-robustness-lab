# AIMO INTERP와 2026년 후반 연구 환경의 변화

[English report](postmortem/README.md) · [한국어 회고](postmortem/README_KR.md) · 2026-12-20

## 한국어

2026년 AIMO INTERP는 모델의 수학적 강건성을 관측하고 예측하는 방법을 폭넓게 비교할 기회였다. 대회 진행과 결과 발표 사이에는 AI의 수학 연구 역할도 빠르게 변화했다. 10월 26일 OpenAI는 난제 관련 새 원고와 Lean 형식화 결과를 공개했다. 11월 2일 MIT CSAIL 연구진은 Qwen3.5-0.8B의 반복 생성 문제에 대한 가중치 편집 사례를 발표했다. 이어 OpenAI는 11월 24일 원고 9편을 추가했고, AIMO INTERP 워크숍이 개최된 12월 12일에도 새 원고 12편을 공개했다. 12월 18일 Google Research는 여러 분야의 수학 문제에 대한 Cogentic 다중 에이전트 연구 결과를 소개했다. [공식 OpenAI 연구 원고 이력](https://github.com/openai/math/blob/main/history.md) · [MIT 연구](https://rikiyat.github.io/blog/weight-space-programming/) · [Google Research](https://research.google/blog/mathematical-proof-discovery-with-gemini/) · [AIMO INTERP 공식 일정](https://aimo-interp.github.io/#timeline)

이러한 시간적 근접성은 대회의 의의를 과도기의 탐색적 연구라는 관점에서도 평가할 근거를 제공한다. 대회의 비교 평가 자체는 의미가 있으며, 모델 내부의 신호, 추론 길이, 섭동 반응 및 출력의 안정성은 이후 연구에서도 중요한 관측 대상이다. 동시에 연구 질문은 모델의 실패를 예측하는 단계에서 특정 병목에 개입하거나 새로운 증명을 생성하고 그 결과를 검증하는 단계로 확장되고 있었다. 발표 시점이 서로 인접했다는 사실로 기관 간 조율이나 대회에 대한 관심 감소의 원인을 확인할 수는 없다.

DEO의 후속 연구는 이 변화 속에서도 유지되는 평가 문제에 집중한다. 모델이나 에이전트가 교정된 조건을 실제로 후속 단계에 전달했는지, 교정 전후 무엇이 달라졌는지, 기존에 유효했던 결과가 보존됐는지를 비교 가능한 실행 기록으로 남기는 일이다. 대회 중 수집한 사례와 도구는 이러한 관점의 개발 자료이며, 새로운 모델과 더 넓은 문제에 대한 유용성은 독립 대조시험으로 검증할 것이다.

## English

The 2026 AIMO INTERP challenge offered a broad comparison of ways to observe and predict mathematical reasoning robustness. Its competition and reporting period coincided with rapid changes in AI-assisted mathematics. On October 26, OpenAI released new research manuscripts and Lean formalizations. On November 2, MIT CSAIL researchers reported a weight-space intervention addressing repetitive generation in Qwen3.5-0.8B. OpenAI subsequently added nine manuscripts on November 24 and another twelve on December 12, the day of the AIMO INTERP workshop. On December 18, Google Research described mathematical research milestones from its Gemini-based Cogentic multi-agent system. [OpenAI release history](https://github.com/openai/math/blob/main/history.md) · [MIT study](https://rikiyat.github.io/blog/weight-space-programming/) · [Google Research](https://research.google/blog/mathematical-proof-discovery-with-gemini/) · [Challenge timeline](https://aimo-interp.github.io/#timeline)

These events suggest reading the competition as an exploratory comparison during a transition in the field. Its findings about model internals, reasoning progress, perturbations and output stability remain valuable. In parallel, research questions were expanding from predicting failures to intervening on model behavior, generating mathematical proofs and establishing the validity of the resulting claims. The chronology alone establishes neither institutional coordination nor a causal decline in interest in the challenge.

Our next DEO studies concentrate on questions that persist across these developments. Did a corrected condition reach the dependent calculation or action? What changed after an intervention? Which previously valid results remained intact? The cases and tools gathered during AIMO INTERP provide development evidence for these questions, while independent matched trials must establish whether the approach is useful for new models and problems.

## Source and scope notes

| Date | Public record | Interpretation limit |
|---|---|---|
| Oct 26, 2026 | OpenAI added two mathematical research manuscripts and Lean formalizations. | The release records mathematical claims and formalization work; this document does not independently assess their correctness. |
| Nov 1, 2026 (AoE) | AIMO INTERP Codabench submission deadline. | Report, review and workshop stages continued afterward. |
| Nov 2, 2026 | MIT authors reported an intervention changing 0.016% of Qwen3.5-0.8B's parameters, with MATH-500 increasing from 7.9% to 48.1% under their experimental conditions. | Published date is established; publication hour relative to the AoE submission deadline is unestablished. The authors also reported limited improvement in a different small model that did not exhibit the same looping behavior. |
| Nov 24, 2026 | OpenAI added nine research manuscripts across two result families. | Publicly released claims and selected formalizations; independent assessment is a separate question. |
| Dec 12, 2026 | AIMO INTERP workshop and OpenAI addition of twelve manuscripts. | Same calendar date, independent event records. |
| Dec 16, 2026 | [AIMO INTERP organizers published the winners](https://aimo-interp.github.io/winners.html) and indicated plans for additional benchmarks and reports. | The official publication does not measure the competition's relative public or institutional attention. |
| Dec 18, 2026 | Google Research published an overview of proof-discovery research with Gemini and Cogentic. | Results are attributed to that research announcement. |
