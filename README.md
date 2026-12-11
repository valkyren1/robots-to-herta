# robots-to-herta

<!-- The author writes the prose. Headings and a verified facts sheet only. -->

## Overview

## ALPHA
### 8110 actuator (v7)
### Housing v1
### Concept history

## FOC driver PCBs
### v13 (Ø54)
### v14
### v15b (48 V)
### v16_hc (X-EX01 main + encoder)

## X-EX01
### Leg v1
### Sizing

## Next: HERTA

## Key numbers (facts sheet)
상태 표기: 확정 / 실측 / 목표 / 계산값 / 미측정.

| 항목 | 값 | 상태 | 출처 |
|---|---|---|---|
| 8110 스테이터 실측 | 외경 80.24, 내경 약 58, 코어 높이 10 mm | 실측 (2026-10-18) | alpha/docs/8110_checklist.md |
| 8110 스테이터 도면 | OD 81, bore 58.5, 36 slots (판매자 도면) | 판매자 도면 | alpha/docs/ALPHA_CONFIRMED_2026-10-07.md |
| 8110 자석 | 42 poles, N52 10x5x2 mm | 확정 | alpha/docs/ALPHA_CONFIRMED_2026-10-07.md |
| 백아이언 링 | ID86 / OD91 / H11, 에어갭 0.88 mm | 확정 | alpha/docs/8110_checklist.md |
| 유성기어 | m1, 썬 12T / 행성 42T B10 x3 / 링 96T, 1:9 | 확정 | alpha/docs/8110_checklist.md, alpha/docs/ALPHA_CONFIRMED_2026-10-07.md |
| 축 / 베어링 | JLCMC BACA Ø6 L58, 686ZZ x2, 행성 688ZZ x2/개 | 확정 | alpha/docs/8110_checklist.md |
| 하우징 v1 | 외경 Ø107 / 아래 통 내경 Ø99, 벽 4.0, 링기어 96T m1 치폭 12 | CAD | alpha/housing_v1/README.md |
| 8110 액추에이터 외형 | 96 dia x 62.75 thick (v7 bbox) | CAD | alpha/dragon_blockout_v2.md (repo에 미포함, 박스 원본) |
| 8110 KV | 초기 목표 약 100 KV, 6족 단계 목표 60~70 KV | 목표 / 미측정 | alpha/docs/ALPHA_CONFIRMED_2026-10-07.md, alpha/docs/8110_checklist.md |
| 권선 (초기안) | 8110 와이, 9 turns/tooth, 3 strands 0.49 mm | 초기안 / KV 측정 후 조정 | alpha/docs/ALPHA_CONFIRMED_2026-10-07.md |
| X-EX01 목표 | 키 약 1.7 m, 무게 40 kg 이하, 48V 13S, 무기 없음 | 목표 (2026-11-26) | alpha/docs/8110_checklist.md |
| X-EX01 고관절 토크 (KV60, 1:9) | 연속 약 63 Nm / 피크 약 67 Nm | 계산값 / 미측정 | alpha/docs/8110_checklist.md |
| X-EX01 무릎 토크 (KV30) | 연속 약 126 Nm / 피크 약 134 Nm | 계산값 / 미측정 | alpha/docs/8110_checklist.md |
| X-EX01 다리 v1 질량 | 한쪽 계산 20.35 kg (예산 8.0 kg) | 계산값 | x-ex01/leg_v1/README_leg_v1.md |
| X-EX01 액추에이터 모듈 | 전체 Ø120 x 약 104 mm, 약 2.63 kg (10050) | 계산값 (개념 CAD) | x-ex01/leg_v1/README_leg_v1.md |
| FOC v13 | Ø54 mm, 4층, 외층 2 oz, 36 V 목표 | 설계 | pcb/foc_v13_blueprint/ |
| FOC v13 입력 전류 용량 (B·C 상) | 약 9–11 A | 추정 / 미측정 (보드 미검증) | pcb/foc_v13_blueprint/docs/v13_design_notes.md |
| FOC v15b | 48 V, 66 x 75.5 mm, 4L 2/1/1/2 oz, 최약 경로 18 A | 설계 | pcb/foc_v15b_48v/NOTES.md |
| FOC v16_hc 목표 | 40 A RMS 연속 / 60 A 피크, 48 V 공칭 (최대 58 V) | 목표 / 미측정 | pcb/foc_v16_hc_xex01/NOTES.md |
| FOC v16_hc 메인 | 100 x 70 mm, 4층 전 층 2 oz, DRC 위반 0 / 미연결 0 | 설계 | pcb/foc_v16_hc_xex01/NOTES.md |
| FOC v16_hc 비용 | 메인 $25.38 + 엔코더 $4.26 (부품), 5세트 약 $81.5 | 추정 (2026-11-26) | pcb/foc_v16_hc_xex01/NOTES.md |
| 초기 4족 예산 | 고정자 12개 W202,284; 전체 약 W1,296,000 / lean 약 W1,007,000 | 2026-10-04 기준 (현재 설계와 다름) | docs/budget/alpha_budget_2026-10-04.md |

## Budget

## How I used Grok / AI bots

## Roadmap

## Repository layout

## License
- Hardware (CAD, KiCad, gerbers, drawings): CERN-OHL-P v2 — see `LICENSE-HARDWARE`
- Code (Python scripts): MIT — see `LICENSE-CODE`

## Credits / references
