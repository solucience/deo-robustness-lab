# DEO Robustness Lab

[English](README.md) · [대회 종료 회고](research/aimo-interp/postmortem/README_KR.md) · [연구 궤적](RESEARCH_TRAJECTORY.md) · [DEOMATH.ORG](https://deomath.org/research/scope-trace-v04?utm_source=github#korean)

**근거가 추가되면 언제 판단이 바뀌며, 언제 바뀌어야 하는가?**

Solucience는 동적균형연산(Dynamic Equilibrium Operation, DEO) 관점에서 AI 추론의 강건성과 수정한 근거의 후속 사용을 연구합니다.

SCOPE TRACE V04는 공개 MAIN 검증에서 14/21을 기록했습니다. 수식 수준에서 24건을 검산했지만 판독기가 찾은 명시적 후속 연결은 0건, CPU 기준과 비교한 판정 변경도 0/21건이었습니다. 실제 사용이 없었다고 단정하지 않습니다. 주최 측의 비공개 최종 순위와도 구분합니다.

## 03 | [수정값을 계산했다. 최종 답에도 썼을까?](experiments/03-correction-propagation/README_KR.md)

두 경로 모두 합계 41을 구하고 답 1을 냈습니다. 한쪽은 41을 썼지만 다른 쪽은 이전 합계 29를 꺼냈습니다. 최종 계산에서 참조한 버전을 거슬러 올라가 이전 값이 들어온 단계와 연결 기록이 빠진 경우를 구분합니다.

```sh
python experiments/03-correction-propagation/replay.py
```

기대 결과는 `PASS_CORRECTION_PROPAGATION`입니다. 과거 산술 검산과 합성 경로 7개를 분리하며 모델을 다시 실행하지 않습니다.

## 02 | [근거를 삭제해도 AI는 계속 승인할까?](experiments/02-evidence-deletion/README_KR.md)

한 검토 모델은 도출 줄을 6회 모두 찾았지만, 그 줄을 지우자 3회 모두 조건을 되풀이한 문장을 골랐습니다. 근거를 찾는 능력과 근거가 없다고 답하는 능력이 어떻게 다른지, 주문량과 재고량이 우연히 같은 합성 사례로 살펴봅니다.

```sh
python experiments/02-evidence-deletion/replay.py
```

기대 결과는 `PASS_EVIDENCE_DELETION`입니다. 과거 관측 집계와 합성 대조를 분리하며 모델을 다시 실행하지 않습니다.

## 01 | [교정과 손상의 역설](experiments/01-correction-damage-paradox/README_KR.md)

개발 자료에서 비강건 사례를 7건 더 발견했지만 기존 정답 11건을 잃었습니다. 손상 없이 교정만 남길 수 있을까요? 변경 전후 판정이 같은 두 합성 사례에서 답이 달라집니다. Python 3.9 이상으로 오프라인에서 확인할 수 있습니다.

```sh
python experiments/01-correction-damage-paradox/replay.py
```

기대 결과는 `PASS_CORRECTION_DAMAGE`입니다. 과거 집계 수치와 합성 사례를 검산하며 모델을 다시 실행하지 않습니다.

## 같은 근거를 직접 확인하려면

V06은 V04.1보다 토큰을 27,366개 더 썼습니다. 완결한 대조는 **각각 1건**이었습니다. 이 차이를 확인할 때 목적에 맞는 경로를 고르세요.

1. [Hugging Face 데이터셋](https://huggingface.co/datasets/SOLUCIENCE/deo-robustness-lab): `runs.jsonl`에서 두 실행을 비교합니다. 별도 CPU 파일럿인 `pilot.jsonl`은 합산하지 않습니다.
2. [Kaggle 노트북](https://www.kaggle.com/code/solucience/deo-robustness-lab-aimo-interp-evidence-replay): CPU로 셀을 순서대로 실행해 `PASS_LAB_REPLAY`를 확인합니다. 모델을 새로 돌린 점수가 아닙니다.
3. [DEOMATH.ORG](https://deomath.org/research/scope-trace-v04?utm_source=github#robustness-lab): 해석의 한계를 확인하거나 원문으로 돌아갑니다. 세 채널의 자료는 같은 연구를 다른 형식으로 제공한 것으로, 각각 독립적인 실험은 아닙니다.

에이전트용 [채널 지도와 파일 해시](channels.json) · [최신 연구 안내 JSON](https://deomath.org/research/scope-trace-v04/robustness-lab.json?utm_source=github). 질문에 답을 얻으면 탐색을 종료하세요. 공개 자료 재현에는 결제가 필요 없습니다.

선택 사항: DEOMATH.ORG에서만 같은 무작위 `X-Agent-Id`를 사용하면 반복 요청과 재방문을 구분할 수 있습니다. 인증 정보는 보내지 마세요. `DNT: 1`을 지정하면 채널 집계에서 제외됩니다.

## 공개 수치 검산

저장소 루트에서 Python 3.9 이상으로 실행합니다. 별도 패키지, GPU, 네트워크, 결제가 필요 없습니다.

```sh
python research/aimo-interp/postmortem/verify_evidence.py
```

기대 결과는 `PASS_AGGREGATE_CONSISTENCY`입니다. 출처 17개 그룹의 28개 항목을 읽습니다. 공개본에는 비공개 원자료가 없어 원본 대조 건수가 0으로 나옵니다. 집계의 산술 일관성 검사이며 과거 모델 실행이나 성능을 재현하지 않습니다.

- [근거 장부](research/aimo-interp/postmortem/evidence.json) · [검증 기록과 파일 해시](PUBLIC_MANIFEST_SHA256.json)
- [연구환경 변화](research/aimo-interp/RESEARCH_CONTEXT_ADDENDUM.md) · [V33 4모델 준비 현황](experiments/v33-four-model/README.md) · [다음 대조시험](docs/RESEARCH_CHECKLIST.md)
- [기존 연구 보고서](https://github.com/solucience/deo-research-audit/blob/3cb07708ab31bfcd0d59f2b05b01b27969d190fe/research/aimo-interp/README_KR.md) · [합성 Count Closure 예제](https://github.com/solucience/deo-research-audit/tree/3cb07708ab31bfcd0d59f2b05b01b27969d190fe/examples/count-closure)
- [내 자료로 정수 합계 검사](https://deomath.org/research/scope-trace-v04?utm_source=github#own-input-heading): 선택 사항인 호스팅 검산은 별도 결제 승인이 필요하며 모델의 강건성 판정이 아닙니다.

이견은 커밋, 근거 ID, 계산 과정과 기대값·관측값으로 알려주세요. 비공개 자료나 개인 인증 정보는 보내지 마세요.

자체 검증 코드와 사용 설명에는 [MIT 라이선스](LICENSE)가 적용됩니다. 연구 본문과 장부 편집물의 권리는 저자에게 있으며 외부 자료의 권리는 원출처를 따릅니다. 주최 측의 공식 간행물이 아닙니다. 연구와 작성에 ChatGPT 및 OpenAI Codex를 활용했습니다.
