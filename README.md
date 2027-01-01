# ALPHA quadruped actuator and FOC PCBs

## Overview

This is a custom-designed robot actuator and FOC driver board.

I designed them myself because off-the-shelf actuators and drivers are too expensive to afford as a high school student.

## How the design was done

I specified the stator dimensions, gear reduction ratio, board requirements, and mechanical dimensions myself, and used design-assist tools split into separate roles (CAD, programming, PCB, etc.) to assist with the design. During PCB auto-routing, I mainly fixed spots where routing got stuck or was routed wrong and fed those corrections back. As those fixes accumulated in the tool memory and context, it became much faster to iterate on new board revisions. The tools were also especially useful for sourcing and selecting components.

## Current status & next steps

The project is still in the design phase. The mechanical parts have arrived, and I am currently saving up for PCB fabrication, so I have not done electrical or drive testing (such as voltage, current, or KV measurements) yet. While saving up, I am studying local LLMs on a Jetson Xavier NX to prepare the onboard AI I plan to mount on the robot later.

## 8110 actuator

![8110 actuator half-section](media/alpha_actuator_halfsection_v2.png)

![Housing v1 cutaway](media/alpha_housing_v1_cutaway.png)

![Housing v3 bare planetup assembly](alpha/housing_v3_bare_planetup/planetup_assembly.png)

## FOC driver PCB (v16)

![FOC v16 mainboard 3D render](media/foc_v16_main_3d_iso.png)

![FOC v16 rev2 mainboard 3D render](pcb/foc_v16_rev2/main/foc_v16_main_3d_iso.png)

![FOC v16 rev2b mainboard 3D render](pcb/foc_v16_rev2b/main/foc_v16_main_3d_iso.png)

## Key numbers (facts sheet)
Status labels: confirmed / measured / target / calculated / estimated / not measured.

### Actuator
| Item | Value | Status | Source |
|---|---|---|---|
| 8110 stator, measured | OD 80.24, ID about 58, core height 10 mm | measured (2026-10-18) | alpha/docs/8110_checklist.md |
| 8110 stator drawing | OD 81, bore 58.5, 36 slots (seller drawing) | seller drawing | alpha/docs/ALPHA_CONFIRMED_2026-10-07.md |
| 8110 magnets | 42 poles, N52 10x5x2 mm | confirmed | alpha/docs/ALPHA_CONFIRMED_2026-10-07.md |
| Back-iron ring | ID86 / OD91 / H11, air gap 0.88 mm | confirmed | alpha/docs/8110_checklist.md |
| Planetary gears | m1, sun 12T / planets 42T B10 x3 / ring 96T, 1:9 | confirmed | alpha/docs/8110_checklist.md, alpha/docs/ALPHA_CONFIRMED_2026-10-07.md |
| Shaft / bearings | JLCMC BACA Ø6 L58, 686ZZ x2, planet 688ZZ x2 per gear | confirmed | alpha/docs/8110_checklist.md |
| Housing v1 | OD Ø107 / lower drum ID Ø99, wall 4.0, ring gear 96T m1 face width 12 | CAD | alpha/housing_v1/README.md |
| 8110 KV | initial target about 100 KV | target / not measured | alpha/docs/ALPHA_CONFIRMED_2026-10-07.md |
| Winding (initial plan) | 8110 wye, 9 turns/tooth, 3 strands 0.49 mm | initial plan / adjust after KV measurement | alpha/docs/ALPHA_CONFIRMED_2026-10-07.md |

### FOC v16
| Item | Value | Status | Source |
|---|---|---|---|
| Main board | 100×70 mm, 4 layers, 2 oz on all layers | design | pcb/foc_v16/NOTES.md |
| Encoder board | Ø30 mm, 2 layers 1 oz, MT6701 (SSI) + SP3490×2 (RS-422) | design | pcb/foc_v16/NOTES.md |
| Main key parts | CH32V203C8T6, EG3112×3, IPT015N10N5×6 (TOLL), 1 mΩ 3920 shunt×2, SMCJ58A, CAN SN65HVD230 | design | pcb/foc_v16/NOTES.md |
| DRC (kicad-cli) | Main violations 0 / unconnected 0, encoder violations 0 / unconnected 0 | check | pcb/foc_v16/main/foc_v16_main_drc.rpt, pcb/foc_v16/enc/foc_v16_enc_drc.rpt |
| Design current | Loss calculated at 40 A RMS continuous; 60 A peak | target / not measured | pcb/foc_v16/NOTES.md (40 A RMS); alpha/docs/8110_checklist.md (40A RMS continuous / 60A peak) |
| Supply | Loss calculated at 48 V; 58 V condition also calculated | design condition | pcb/foc_v16/NOTES.md |
| High-current paths | Weakest VBUS 55.9 A | estimated (mincut, IPC-2221) | pcb/foc_v16/NOTES.md |
| Cost (set = 1 main + 1 encoder + cable) | Parts main $25.38 + encoder $4.26; 5 sets about $81.5, 10 sets about $61.7 | estimated (2026-11-26) | pcb/foc_v16/NOTES.md |

### FOC v16 rev2

All values below are design data, calculations, or CAD checks; the FOC v16 rev2 boards and this housing revision have not been electrically tested.

| Item | Value | Status | Source |
|---|---|---|---|
| Main board changes | Added M3 mounting hole H5 at (95.5, 5.0) mm; J5–J11 changed to F.Cu-only SMD wire pads; GND moved to (85.5, 65.5) mm | Design | pcb/foc_v16_rev2/NOTES.md |
| Encoder board changes | J1 rotated from 180° to 0°, at (0, +10.2) mm; radial clearance to magnet holder 1.55 mm | Design | pcb/foc_v16_rev2/NOTES.md |
| DRC (kicad-cli) | Main: 7 courtyard overlaps between adjacent capacitors C40–C47 (accepted exception), 0 unconnected; encoder: 0 violations, 0 unconnected | Design check | pcb/foc_v16_rev2/main/foc_v16_main_drc.rpt, pcb/foc_v16_rev2/enc/foc_v16_enc_drc.rpt |
| Lowest current-capacity path | PH_A 46.4 A (target ≥45 A); VBUS 57.0 A. **Superseded:** this PH_A figure used an all-layer injection assumption. F.Cu-only recalculation is about 18.2 A; fixed in rev2b | Estimated (mincut, IPC-2221) / not measured | pcb/foc_v16_rev2/NOTES.md, pcb/foc_v16_rev2b/NOTES.md |
| Design conditions | 48 V supply; original design current 40 A RMS continuous | Design condition / not measured | pcb/foc_v16_rev2/NOTES.md, pcb/foc_v16/NOTES.md |

### FOC v16 rev2b

Re-running mincut with current injected only on F.Cu (rev2 J5–J11 pads are F.Cu-only SMD) showed that rev2 PH_A (J7→Q1/Q2) is about 18.2 A, not 46.4 A. The bottleneck is the 11 vias at the J7 pad. rev2b reroutes HIN_B/LIN_B/NTC_B on In1 and +12V on In2 to the right of J7 and raises the via count from 11 to 40 (0.6/0.3 mm, tented both sides). All current values below are IPC-2221 estimates and not measured. rev2 is kept as history.

| Item | Value | Status | Source |
|---|---|---|---|
| PH_A J7→Q1/Q2 | 53.0 A | Estimated (mincut, IPC-2221) / not measured | pcb/foc_v16_rev2b/NOTES.md |
| VBUS | 57.0 A | Estimated (mincut, IPC-2221) / not measured | pcb/foc_v16_rev2b/NOTES.md |
| GND J6→Q6 | 59.5 A | Estimated (mincut, IPC-2221) / not measured | pcb/foc_v16_rev2b/NOTES.md |
| GND→RS1/RS2 | 88.2 / 87.2 A | Estimated (mincut, IPC-2221) / not measured | pcb/foc_v16_rev2b/NOTES.md |
| SH_A/B | 126 / 120 A | Estimated (mincut, IPC-2221) / not measured | pcb/foc_v16_rev2b/NOTES.md |
| PH_B | 95.2 / 96.8 A | Estimated (mincut, IPC-2221) / not measured | pcb/foc_v16_rev2b/NOTES.md |
| PH_C | 95.1 / 96.8 A | Estimated (mincut, IPC-2221) / not measured | pcb/foc_v16_rev2b/NOTES.md |
| Brake (DNP) | 39.2 / 39.6 A | Estimated (mincut, IPC-2221) / not measured | pcb/foc_v16_rev2b/NOTES.md |
| DRC | Only the 7 accepted C40–C47 courtyard overlaps; 0 unconnected | Design check | pcb/foc_v16_rev2b/main/foc_v16_main_drc.rpt |
| Placement, H1–H5, B.Mask thermal windows | Unchanged from rev2 | Design | pcb/foc_v16_rev2b/NOTES.md |
| Stackup | 2 oz (0.07 mm); 2 oz must still be selected manually when ordering | Design | pcb/foc_v16_rev2b/NOTES.md |

### Housing v3 bare — raised planets

| Item | Value | Status | Source |
|---|---|---|---|
| Housing v3 bare planetup | Ø116.0 mm; drum length 73.6 mm; 93.9 mm with 7010 fan | CAD | alpha/housing_v3_bare_planetup/README.md |
| Planetary gearing | Module 1; sun 12T / three planets 42T / ring 96T; 1:9 | Design | alpha/housing_v3_bare_planetup/README.md |
| Sun set-screw clearance | Planets raised 4.6 mm; 0.5 mm axial gap; sun–planet mesh 9.5 mm | CAD | alpha/housing_v3_bare_planetup/README.md |
| Stator mount v8 | Boss Ø58.40 mm; flange Ø62.40 mm | Design | alpha/housing_v3_bare_planetup/README.md |
| Rotor insertion | Rotor Ø96.0 mm; lower housing passage Ø99.0 mm | CAD | alpha/housing_v3_bare_planetup/verification/verify_planetup_fast.json |
| Housing joint | 8 × M3×40 SHCS; counterbores Ø6.2 mm, depth 6.8 mm; insert engagement 5.0 mm | Design | alpha/housing_v3_bare_planetup/verification/verify_counterbore.json |
| Printed parts mass | 380.6 g for nine housing and carrier parts, excluding mount_v8 and magnet holder | Estimated | alpha/housing_v3_bare_planetup/README.md |

## Repository layout

- `alpha/actuator_8110_v7/` — 8110 actuator CAD (v7)
- `alpha/housing_v1/` — housing CAD (v1)
- `alpha/housing_v3_bare_planetup/` — 8110 actuator housing v3 bare with raised planets, carrier, mount_v8, and renders
- `alpha/docs/` — confirmed specs and checklist
- `alpha/ACTUATOR_DESIGN_SUMMARY.md` — planned hip/knee actuator layout, design and predicted performance
- `pcb/foc_v16/main/` — FOC v16 4-layer mainboard (KiCad, gerbers, BOM/CPL, STEP, schematic PDF, DRC)
- `pcb/foc_v16/enc/` — Ø30 MT6701 + RS-422 encoder board
- `pcb/foc_v16/NOTES.md` — board notes and firmware cautions
- `pcb/foc_v16_rev2/` — FOC v16 rev2 mainboard and encoder board (KiCad, gerbers, BOM/CPL, STEP, schematic PDFs, DRC)
- `pcb/foc_v16_rev2/NOTES.md` — rev2 design changes and firmware cautions
- `pcb/foc_v16_rev2/v16_rev2_parts_list.md` — consolidated rev2 parts list, including DNP and external components
- `pcb/foc_v16_rev2/DESIGN_SUMMARY.md` — FOC v16 rev2 design and predicted performance
- `pcb/foc_v16_rev2b/` — FOC v16 rev2b mainboard (PH_A via reinforcement) and the same encoder board as rev2
- `pcb/foc_v16_rev2b/NOTES.md` — rev2b PH_A current correction, 2 oz stackup, and mincut estimates
- `media/` — renders and cutaway views

## License
- Hardware (CAD, KiCad, gerbers, drawings): CERN-OHL-P v2 — see `LICENSE-HARDWARE`
- Code (Python scripts): MIT — see `LICENSE-CODE`
