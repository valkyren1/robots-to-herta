# ALPHA FOC v13 — rebuild notes (2026-11-12, KST) — input-copper fix revision

## Board
- Ø54 mm round, 4 layers, outer copper 2 oz (F.Cu/B.Cu). In1 = solid GND plane. In2 = VBUS ring + split window: window part at x < −5.5 is VBUS, the rest of the window is a GND fill (`In2_GNDWIN`).
- M2 mounting holes on Ø40. 65 LCSC placements (footprint positions unchanged from the previous revision).
- Tools: KiCad 9.0.2 (pcbnew python + kicad-cli), Freerouting 2.5.0 + custom router, scripted fixes (fix_input.py).

## Changes in this revision (input copper)
1. New F/B pours from J5 (VBUS) toward Q1/VB_A (`F_VIN`, `B_VIN`) and from J6 (GND) toward RS2 / RS1 (`F_GIN`, `B_GIN`, `F_RS1G`), priority 3, with stitching vias (0.6/0.3): 22 near J5, 8 near J6, 9 around RS1 pad 2 (fixes RS1 GND going through ~1 via before).
2. SH_A widened: J4.1 +3V3 feed rerouted on In2 (vias at (14.4,−2.55) and (22.95,−0.2)), F_SH_A / B_SH_A outlines bridged around x 17–22.
3. B_VB_C, B_SH_C, B_VB_B outlines extended into free B area (0.45 mm from other nets) + 34 stitching vias to In2/In1.
4. Mounting-hole keepouts on inner layers reduced (r2.4 → r1.6) to widen In1/In2 necks.

## DRC (kicad-cli, all severities, run without schematic parity)
- **0 errors, 0 unconnected pads, 0 footprint errors.**
- 4 warnings: `track_dangling` (pre-existing short stubs; harmless, can be trimmed in KiCad).

## Power-path cross-section (IPC-2221 ESTIMATE)
Method: raster min-cut (0.15 mm grid) over all 4 layers + vias between source and destination pads; widths = total narrowest cross-section per layer [4-conn conservative – 8-conn optimistic]. Current = IPC-2221, ΔT = 20 °C, external 2 oz (k=0.048), inner assumed 1 oz (k=0.024), via ≈1.2 A each, layers summed. Reported value = geometric mean of the two grids, roughly ±15 %.
**Rough estimates only — not measured, board untested.** (The previous revision's notes used a disk-erosion metric that under-reads perforated planes; before values below are re-measured with the new method.)

| Path | Before (A est.) | After (A est.) | Narrowest copper after |
|---|---|---|---|
| VBUS J5 → Q1 (bar A) | 8.5 | **47.7** | F 3.2–6.3 + In2 5.9–13.1 + B 6.5–8.1 mm |
| VBUS J5 → Q3 (bar B) | 5.8 | 8.8 | In2 6.0–9.75 mm (inner only) |
| VBUS J5 → Q5 (bar C) | 7.2 | 9.0 | In2 9.0–12.6 mm (inner only) |
| GND J6 → RS1 | 2.4 | **18.0** | 15 vias |
| GND J6 → RS2 | 6.0 | **28.9** | F 2.4–3.3 + B 2.4–3.45 mm + 5 vias |
| GND J6 → Q6 (bar C) | 7.9 | 10.9 | In1 9.3–11.7 mm (inner only) |
| SH_A RS1 → Q2 | 13.5 | **23.9** | F 2.25–3.45 + B 2.55–4.2 mm |
| SH_B RS2 → Q4 | 38.1 | 38.1 | F/B 4.5–7.35 mm each |
| PH_A/B/C pad → FETs | 44–48 | 44–48 | F/B 6.0–9.3 mm each |

## Known weak points / caveats
1. **Bars B and C (VBUS to Q3/Q5, GND to Q6) still ~9–11 A est.** In every gap between bars, VB sits next to the neighbouring bar's SH/GND, so those paths can only use the 1 oz inner planes, and IPC-2221's inner curve is conservative. To go higher: soldered bus wire J5→VB_B/VB_C and J6→bar C, 2 oz inner copper (check at order), or relocate input/bars in a next revision.
2. B-layer signals in the left part of the In2 window (x < −5.5) now reference a VBUS plane instead of GND.
3. Via current figures are rough; thermals not simulated.
4. Loss estimate from design notes (Rds 9.7 mΩ hot max): 15 A rms → ~6.6 W conduction total; 20 A rms → ~11.6 W. Estimates only.
5. Nothing fabricated or tested. Check JLC DFM before ordering; confirm inner copper thickness.

## Files
- foc_v13.kicad_pcb / .kicad_pro / .kicad_prl — board
- foc_v13.kicad_sch / foc_v13_sch.pdf — schematic
- foc_v13_drc.rpt / foc_v13_drc.json — DRC
- foc_v13_BOM_JLC.csv (31 lines) / foc_v13_CPL_JLC.csv (65 placements) / foc_v13_parts.csv
- foc_v13_gerber.zip — JLC gerbers + drill + job
- foc_v13_top.png / foc_v13_bottom.png (+ foc_v13_in1.png / foc_v13_in2.png) — renders
- foc_v13_widths.json — min-cut + legacy erosion measurements, before/after
