# V33 four-model pilot | 4모델 비교 준비 현황

**GPU results pending.** [Machine-readable status](validation-summary.json) · [E15](../../research/aimo-interp/postmortem/evidence.json) · [Study plan](../../docs/RESEARCH_CHECKLIST.md)

Three records must not be pooled:

- Official V33 SMALL #1027707: 9/14 with CPU fallback for all rows. The optional forward path did not run.
- Other MAIN versions did obtain GPU observations. They are not executions of this pilot.
- December pilot: 64 reference, 25 calibration, 18 evaluation rows. Archived CPU tests passed 30/30, 98/98 baseline files were preserved and the harness made **zero real GPU calls**. Simulated receipts are not observations.

The refit predicted true on all 18 evaluation rows (11 correct). Balanced accuracy was 0.5. The frozen baseline was exposed to development data, so no independent gain is implied. The public verifier checks summary arithmetic only. No third-party probe weights, original inputs or GPU runner are distributed here.

후속 4모델 실험의 GPU 성능은 미확인입니다. CPU 검사 통과와 파일 보존은 모델 성능이 아닙니다. 실제 측정 전까지 다른 버전의 GPU 결과를 이 실험의 성과로 인용하지 않습니다.
