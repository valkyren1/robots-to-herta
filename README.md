# robots-to-herta

## Overview

This is a custom-designed robot actuator and FOC driver board.

I designed them myself because off-the-shelf actuators and drivers are too expensive to afford as a high school student.

## How I used Grok / AI bots

I specified the stator dimensions, gear reduction ratio, board requirements, and mechanical dimensions myself, and split Grok Bot into separate roles (CAD, programming, PCB, etc.) to assist with the design. During PCB auto-routing, I mainly fixed spots where it got stuck or routed things wrong and fed those corrections back. As those fixes accumulated in the bot's memory and context, it became much faster to iterate on new board revisions. It was also especially useful for sourcing and selecting components.

## Current status & next steps

The project is still in the design phase. The mechanical parts have arrived, and I am currently saving up for PCB fabrication, so I have not done electrical or drive testing (such as voltage, current, or KV measurements) yet. While saving up, I am studying local LLMs on a Jetson Xavier NX to prepare the onboard AI I plan to mount on the robot later.

## 8110 actuator

![8110 actuator half-section](media/alpha_actuator_halfsection_v2.png)

![Housing v1 cutaway](media/alpha_housing_v1_cutaway.png)

## FOC driver PCB (v16)

![FOC v16 mainboard 3D render](media/foc_v16_main_3d_iso.png)

## Key numbers (facts sheet)
상태 표기: 확정 / 실측 / 목표 / 계산값 / 추정 / 미측정.

### Actuator
| 항목 | 값 | 상태 | 출처 |
|---|---|---|---|
| 8110 스테이터 실측 | 외경 80.24, 내경 약 58, 코어 높이 10 mm | 실측 (2026-10-18) | alpha/docs/8110_checklist.md |
| 8110 스테이터 도면 | OD 81, bore 58.5, 36 slots (판매자 도면) | 판매자 도면 | alpha/docs/ALPHA_CONFIRMED_2026-10-07.md |
| 8110 자석 | 42 poles, N52 10x5x2 mm | 확정 | alpha/docs/ALPHA_CONFIRMED_2026-10-07.md |
| 백아이언 링 | ID86 / OD91 / H11, 에어갭 0.88 mm | 확정 | alpha/docs/8110_checklist.md |
| 유성기어 | m1, 썬 12T / 행성 42T B10 x3 / 링 96T, 1:9 | 확정 | alpha/docs/8110_checklist.md, alpha/docs/ALPHA_CONFIRMED_2026-10-07.md |
| 축 / 베어링 | JLCMC BACA Ø6 L58, 686ZZ x2, 행성 688ZZ x2/개 | 확정 | alpha/docs/8110_checklist.md |
| 하우징 v1 | 외경 Ø107 / 아래 통 내경 Ø99, 벽 4.0, 링기어 96T m1 치폭 12 | CAD | alpha/housing_v1/README.md |
| 8110 KV | 초기 목표 약 100 KV | 목표 / 미측정 | alpha/docs/ALPHA_CONFIRMED_2026-10-07.md |
| 권선 (초기안) | 8110 와이, 9 turns/tooth, 3 strands 0.49 mm | 초기안 / KV 측정 후 조정 | alpha/docs/ALPHA_CONFIRMED_2026-10-07.md |

### FOC v16
| 항목 | 값 | 상태 | 출처 |
|---|---|---|---|
| 메인 보드 | 100×70 mm, 4층, 전 층 2 oz | 설계 | pcb/foc_v16/NOTES.md |
| 엔코더 보드 | Ø30 mm, 2층 1 oz, MT6701 (SSI) + SP3490×2 (RS-422) | 설계 | pcb/foc_v16/NOTES.md |
| 메인 주요 부품 | CH32V203C8T6, EG3112×3, IPT015N10N5×6 (TOLL), 1 mΩ 3920 션트×2, SMCJ58A, CAN SN65HVD230 | 설계 | pcb/foc_v16/NOTES.md |
| DRC (kicad-cli) | 메인 위반 0 / 미연결 0, 엔코더 위반 0 / 미연결 0 | 검사 | pcb/foc_v16/main/foc_v16_main_drc.rpt, pcb/foc_v16/enc/foc_v16_enc_drc.rpt |
| 설계 전류 | 40 A RMS 연속 기준 손실 계산; 60 A 피크 | 목표 / 미측정 | pcb/foc_v16/NOTES.md (40 A RMS); alpha/docs/8110_checklist.md (40A RMS 연속 / 60A 피크) |
| 전원 | 48 V에서 손실 계산, 58 V 조건도 계산 | 설계 조건 | pcb/foc_v16/NOTES.md |
| 대전류 경로 | 최약 VBUS 55.9 A | 추정 (mincut, IPC-2221) | pcb/foc_v16/NOTES.md |
| 비용 (세트 = 메인 1 + 엔코더 1 + 케이블) | 부품 메인 $25.38 + 엔코더 $4.26; 5세트 약 $81.5, 10세트 약 $61.7 | 추정 (2026-11-26) | pcb/foc_v16/NOTES.md |

## Repository layout

- `alpha/actuator_8110_v7/` — 8110 actuator CAD (v7)
- `alpha/housing_v1/` — housing CAD (v1)
- `alpha/docs/` — confirmed specs and checklist
- `pcb/foc_v16/main/` — FOC v16 4-layer mainboard (KiCad, gerbers, BOM/CPL, STEP, schematic PDF, DRC)
- `pcb/foc_v16/enc/` — Ø30 MT6701 + RS-422 encoder board
- `pcb/foc_v16/NOTES.md` — board notes and firmware cautions
- `media/` — renders and cutaway views

## License
- Hardware (CAD, KiCad, gerbers, drawings): CERN-OHL-P v2 — see `LICENSE-HARDWARE`
- Code (Python scripts): MIT — see `LICENSE-CODE`
