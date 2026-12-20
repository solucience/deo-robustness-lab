# DEO Robustness Lab

[English](README.md) · [대회 종료 회고](research/aimo-interp/postmortem/README_KR.md) · [연구 궤적](RESEARCH_TRAJECTORY.md) · [DEOMATH.ORG](https://deomath.org/research/scope-trace-v04#korean)

**근거가 추가되면 언제 판단이 바뀌며, 언제 바뀌어야 하는가?**

Solucience는 동적균형연산(Dynamic Equilibrium Operation, DEO) 관점에서 AI 추론의 강건성과 수정한 근거의 후속 사용을 연구합니다.

SCOPE TRACE V04는 공개 MAIN 검증에서 14/21을 기록했습니다. 수식 수준에서 24건을 검산했지만 판독기가 찾은 명시적 후속 연결은 0건, CPU 기준과 비교한 판정 변경도 0/21건이었습니다. 실제 사용이 없었다고 단정하지 않습니다. 주최 측의 비공개 최종 순위와도 구분합니다.

## 공개 수치 검산

저장소 루트에서 Python 3.9 이상으로 실행합니다. 별도 패키지, GPU, 네트워크, 결제가 필요 없습니다.

```sh
python research/aimo-interp/postmortem/verify_evidence.py
```

기대 결과는 `PASS_AGGREGATE_CONSISTENCY`입니다. 출처 17개 그룹의 28개 항목을 읽습니다. 공개본에는 비공개 원자료가 없어 원본 대조 건수가 0으로 나옵니다. 집계의 산술 일관성 검사이며 과거 모델 실행이나 성능을 재현하지 않습니다.

- [근거 장부](research/aimo-interp/postmortem/evidence.json) · [검증 기록과 파일 해시](PUBLIC_MANIFEST_SHA256.json)
- [연구환경 변화](research/aimo-interp/RESEARCH_CONTEXT_ADDENDUM.md) · [V33 4모델 준비 현황](experiments/v33-four-model/README.md) · [다음 대조시험](docs/RESEARCH_CHECKLIST.md)
- [기존 연구 보고서](https://github.com/solucience/deo-research-audit/blob/3cb07708ab31bfcd0d59f2b05b01b27969d190fe/research/aimo-interp/README_KR.md) · [합성 Count Closure 예제](https://github.com/solucience/deo-research-audit/tree/3cb07708ab31bfcd0d59f2b05b01b27969d190fe/examples/count-closure)
- [내 자료로 정수 합계 검사](https://deomath.org/research/scope-trace-v04#own-input-heading): 선택 사항인 호스팅 검산은 별도 결제 승인이 필요하며 모델의 강건성 판정이 아닙니다.

이견은 커밋, 근거 ID, 계산 과정과 기대값·관측값으로 알려주세요. 비공개 자료나 개인 인증 정보는 보내지 마세요.

자체 검증 코드와 사용 설명에는 [MIT 라이선스](LICENSE)가 적용됩니다. 연구 본문과 장부 편집물의 권리는 저자에게 있으며 외부 자료의 권리는 원출처를 따릅니다. 주최 측의 공식 간행물이 아닙니다. 연구와 작성에 ChatGPT 및 OpenAI Codex를 활용했습니다.
