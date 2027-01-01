# X-EX01 FOC v16 rev2b — main phase-A (PH_A) current reinforcement + 2 oz stackup (2027-01-01 KST)

- Baseline: `../foc_v16_rev2/` (rev2, not modified). This folder is a rev2 copy with only the main board changed. The encoder board is the same as rev2.
- Part locations, mounting holes H1–H5, and the 7 B.Mask thermal windows are identical to rev2 (0 changes in a comparison of 140 footprint positions/rotations; B.Mask, F.Mask, Edge, Paste, and Silk gerbers are identical except for date/revision headers).
- All current numbers are **estimates** (IPC-2221 ΔT 20 K, 2 oz on all layers, raster min-cut). Not measured.

## 1. What the problem was
1. `work_rev2/main/mincut.py` injected wire pads J5–J11 as sources on all 4 layers with `thick_src_all=s[0].startswith('J')`. On rev2, J5–J11 are F.Cu-only SMD pads, so current can enter only on F.Cu and can reach inner layers / the B side only through vias. Therefore the recorded rev2 value (PH_A 46.4 A) skipped the via bottleneck.
2. The gerber job file listed copper thickness as 0.035 mm (1 oz) on all 4 layers. The board file had no stackup definition, so the KiCad default (1 oz) was used.

## 2. What was fixed
### 2.1 mincut change (`main/mincut_src.py`)
- Source pads are now injected only on layers where that pad actually has copper. Inter-layer connections use only through vias (all F–B through, 0.3 mm drill) and plated holes.
- Destination (sink) pads keep F.Cu/B.Cu injection as on rev2. The requested scope was the source, and limiting sinks as well would change the existing comparison basis on F-only pads such as FET source pins. For reference, more conservative rev2 values that also limit sinks to actual layers are recorded at the end of the mincut file (PH_A is 18.2 A either way).

### 2.2 PH_A (J7) reinforcement
- Cause: there were only 11 PH_A vias (0.6/0.3 mm) inside the J7 pad (3.9×6.6 mm). Under the right half of the pad, In1 carried phase-B signals HIN_B/LIN_B/NTC_B and In2 carried +12V, so vias could not be added. In the corrected calculation the bottleneck was those 11 vias plus the F-side neck (0.75 mm); capacity of one via is about 1.2 A (estimate).
- Action:
  - HIN_B / LIN_B / NTC_B on In1 were routed to the right of J7 (x 67.1–68.3) to clear the area under the pad. Below, they return under the pad (y 55.3–57.6) and join the existing vias (62.03,55.72)/(62.82,55.78)/(63.62,55.82).
  - +12V on In2 also rises above J7 (y 46.95), then down on the right (x 67.0), and joins the existing via (64.43,55.97) under the pad (y 56.25).
  - The existing 11 PH_A vias inside the J7 pad were removed, and 40 vias of 0.6/0.3 mm (5 columns × 8 rows, x 0.8 mm / y 0.75 mm pitch) were placed inside the pad. Net increase +29; board via count 687 → 716.
  - The new vias are all tented front and back (B.Mask closed) and do not overlap the B.Mask thermal windows.
- Parts were not moved.

### 2.3 Copper 2 oz
- A stackup was added to `main/foc_v16_main.kicad_pcb`, and F.Cu / In1.Cu / In2.Cu / B.Cu copper were all set to 0.07 mm.
- The regenerated gerber job file (`foc_v16_main-job.gbrjob`) was checked: all 4 layers **0.07**.
- **When ordering, outer-layer 2 oz and inner-layer 2 oz must be selected manually on the JLC order screen.** The job-file values alone may not cause the manufacturer to build 2 oz.

## 3. mincut before/after (estimated A, IPC-2221 ΔT 20 K, 2 oz)
| Path | rev2 recorded (bug present) | rev2 corrected calculation | rev2b | Target |
|---|---|---|---|---|
| VBUS J5→Q1 / Q3 / Q5 | 57.0 / 57.0 / 57.0 | 57.0 / 57.0 / 57.0 | 57.0 / 57.0 / 57.0 | ≥45 |
| VBUS J5→J10 | 89.5 | 85.2 | 85.2 | – |
| GND J6→RS1 / RS2 | 91.2 / 120.9 | 88.2 / 87.2 | 88.2 / 87.2 | ≥45 |
| GND J6→Q6 | 59.5 | 59.5 | 59.5 | ≥45 |
| GND J6→Q9 source | 88.1 | 88.2 | 88.2 | ≥45 |
| SH_A RS1→Q2 / SH_B RS2→Q4 | 187.1 / 187.9 | 126.2 / 119.7 | 126.2 / 119.7 | ≥45 |
| **PH_A J7→Q1 / Q2** | **46.4 / 46.4** | **18.2 / 18.2** | **53.0 / 53.0** (4c 52.4 / 8c 53.6) | ≥45 |
| PH_B J8→Q3 / Q4 | 131.2 / 146.0 | 95.2 / 96.8 | 95.2 / 96.8 | ≥45 |
| PH_C J9→Q5 / Q6 | 131.1 / 146.0 | 95.1 / 96.8 | 95.1 / 96.8 | ≥45 |
| BRK_SW J11→Q9 / J11→D4 (DNP, auxiliary) | 44.6 / 45.0 | 39.2 / 39.6 | 39.2 / 39.6 | ≥30 |
- After the corrected calculation, the only main power path below 45 A was PH_A, and rev2b raised it to 53.0 A (estimate), above the target.
- SH_A/SH_B dropped because the RS1/RS2 shunt pads are also F.Cu-only, so the source injection layers were reduced to F. They are still 119 A or more.
- Detailed output: `main/foc_v16_main_mincut.txt`.

## 4. DRC / netlist
- DRC (`--severity-all`): 7 violations, all the C40–C47 `courtyards_overlap` accepted on rev2. 0 new errors, 0 unconnected.
- parts ↔ PCB netlist mismatches 0.
- BOM 39 lines / CPL 112 (all Top) / DNP 7; file contents identical to rev2.

## 5. Failure and fix record (for presentation)
| Step | Contents | Result |
|---|---|---|
| Found | rev2 mincut injected J5–J11 SMD pads as sources on 4 layers | PH_A overestimated as 46.4 A |
| Fix 1 | Inject sources only on the actual pad layer (F.Cu) | PH_A 18.2 A (below the 45 A target) |
| Cause | Only 11 vias in the J7 pad. No room to add vias because of 3 In1 signals + In2 +12V under the pad | Via bottleneck |
| Attempt | Route signals/+12V to the right of J7, 40 vias in the pad | First routing produced shorts/clearance violations (signals crossed each other; +12V interfered with HIN_C and NTC vias) |
| Fix 2 | Reroute with a corridor between GND vias above, and layer-separated heights under the pad below | 0 new DRC errors, PH_A 53.0 A |
| Fix 3 | Stackup copper 0.035 → 0.07 mm | job file 0.07 × 4 layers |

## 6. Prototype checks
1. On the first prototype, check temperature around J7 (PH_A). These are via-in-pad, so solder can wick into the vias; use plenty of solder.
2. When ordering from JLC, select outer/inner 2 oz.

## 7. Files
- `main/foc_v16_main_gerber.zip` (gerbers + drill + job), BOM/CPL, STEP, renders, DRC, mincut, `mincut_src.py`
- For the rev2 description, see `../foc_v16_rev2/NOTES.md` rather than a previous NOTES in this folder.
