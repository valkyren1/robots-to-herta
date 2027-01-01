# X-EX01 FOC v16 rev2 — main and encoder boards (2026-12-13 KST)

![FOC v16 rev2 mainboard](main/foc_v16_main_3d_iso.png)

**Status: design only. These boards have not been electrically tested.** Dimensions, coordinates, and circuit settings are design values. Current values are calculated estimates.

- Contents: `main/` (mainboard rev2), `enc/` (encoder board rev2), and [consolidated parts list](v16_rev2_parts_list.md). Each board folder contains KiCad files, Gerbers, BOM/CPL, STEP, schematic PDF, renders, and a DRC report.
- Previous revision: [FOC v16 rev1](../foc_v16/NOTES.md). Firmware notes are unchanged from rev1 and summarized in section 5.
- In the housing v3 bare configuration, the main driver boards mount separately from the actuator drum, on the robot body and thighs.
- Current estimates use IPC-2221 with ΔT = 20 K, 2 oz copper on all layers, and a minimum-cut calculation ([detailed output](main/foc_v16_main_mincut.txt)).

## 1. DRC and netlist

| Check | Main rev2 | Encoder rev2 |
|---|---|---|
| Copper clearance, shorts, board edge, holes | 0 | 0 |
| Unconnected | 0 | 0 |
| Parts-to-PCB netlist mismatches | 0 | 0 |
| Accepted exceptions | 7 `courtyards_overlap` (adjacent capacitors C40–C47 only) | None |

- C40–C47 exception: adding H5 reduced the pitch of the eight polymer capacitors to 10.47 mm. Their courtyards (±5.5 mm) overlap by 0.53 mm, but approximately 0.47 mm remains between the Ø10.0 mm capacitor bodies.
- `kicad-cli --schematic-parity` reports the same number of `net_conflict` warnings as rev1 (199 main, 60 encoder), caused by the generated label-based schematics. Netlists were checked against the parts definitions, with zero mismatches.

## 2. Mainboard rev2 changes

Coordinates are in mm, with the origin at the top-left corner of the board (0,0).

### 2.1 Mounting holes

| Hole | Position |
|---|---|
| H1 | (4.3, 4.3) |
| H2 | (3.6, 38.8) |
| H3 | (65.6, 65.6) |
| H4 | (95.5, 64.6) |
| **H5 (new)** | **(95.5, 5.0)**, M3 |

- Clearance from the H5 screw head (Ø5.5 mm): 1.36 mm to C44 (Ø10.3 mm maximum body), 1.75 mm to the right edge, and 2.25 mm to the top edge.
- Clearance from the H1 screw head to the C45 body: 1.56 mm.
- Polymer capacitor x positions: C45 13.25 / C46 23.72 / C47 34.19 / C40 44.66 / C41 55.13 / C42 65.60 / C43 76.07 / C44 86.54. All remain at y = 7.35.

### 2.2 Wire pads J5–J11 changed to F.Cu-only SMD pads

All seven pads use only F.Cu and F.Mask. The bottom side has neither pads nor solder-mask openings below J5–J11, leaving no solder protrusion or exposed copper there.

Each pad connects to its inner-layer and bottom-layer plane through 0.3 mm drill / 0.6 mm diameter vias, tented on both sides according to the board settings. The in-pad vias absorb some solder, so use sufficient solder when soldering the wires.

| Pad | Net | Center | Size (W×H, mm) | (50,35) to pad edge (mm) | Clearance outside R15 (mm) | Via count |
|---|---|---|---|---|---|---|
| J5 | VBUS (10 AWG) | (35.0, 17.8) | 8.0×6.0 | 18.21 | 3.21 | 35 |
| J6 | GND (10 AWG) | (85.5, 65.5) | 8.0×6.0 | 42.06 | 27.06 | 32 |
| J7 | PH_A (12 AWG) | (63.85, 51.7) | 3.9×6.6 | 18.08 | 3.08 | 11 |
| J8 | PH_B (12 AWG) | (74.5, 35.8) | 5.0×5.6 | 22.00 | 7.00 | 16 |
| J9 | PH_C (12 AWG) | (93.0, 35.8) | 5.0×5.6 | 40.50 | 25.50 | 16 |
| J10 | BR+ / VBUS (12 AWG) | (30.6, 25.0) | 5.0×7.0 | 18.26 | 3.26 | 24 |
| J11 | BR− / BRK_SW (12 AWG) | (24.3, 30.3) | 6.5×5.0 | 22.61 | 7.61 | 16 |

- The 5.6 mm height of J8/J9 fits between the TOLL FET courtyards above and below. The 3.9 mm width of J7 fits between the phase-A leg and the phase-B gate resistors (R7/R33).
- **Battery connections changed:** VBUS (J5) remains at the upper left; GND (J6) moved to the lower right (85.5, 65.5). Twist the two wires together to reduce loop area.

### 2.3 Partial rearrangement of the power stage

- **J7 (PH_A):** moved into the gap between the phase-A leg and the phase-B driver (x 61.9–65.8, y 48.4–55.0).
  - PH_A copper expansion: In1 (new PH_A zone under the phase-A leg and across the gap), In2 (strip at x 61.0–63.6 and under the pad), B (x 61.0–68.5, y 28.9–55.15), and F (bridge between the phase-A zone and the pad).
  - Phase-B signals HIN_B / LIN_B / NTC_B now transition from F through vias above the pad at (64.38, 47.65) / (65.45, 47.7) / (66.35, 47.75), pass under the pad on **In1**, and join the existing lower vias.
- **D1 (SMCJ58A TVS):** moved from (31.6, 27.6) to (38.6, 27.6), the former J6 location. Its 2.3 mm height fits within the 5.39 mm clearance below the encoder board.
- **J5 / J10 / J11:** rearranged within the upper-left input and brake-chopper area (coordinates above).

### 2.4 B.Mask thermal openings

Seven openings for a 1.0 mm gap pad are retained from rev1.

| Opening | Position (x0,y0)–(x1,y1) |
|---|---|
| Q1 | (51.0, 19.2)–(61.0, 26.7) |
| Q2 | (51.0, 39.2)–(61.0, 46.7) |
| Q3 | (69.5, 19.2)–(79.5, 26.7) |
| Q4 | (69.5, 39.2)–(79.5, 46.7) |
| Q5 | (88.0, 19.2)–(98.0, 26.7) |
| Q6 | (88.0, 39.2)–(98.0, 46.7) |
| Q9 | (10.7, 18.4)–(18.2, 28.4) |

- None of J5–J11 overlaps these openings.
- The expanded PH_A copper on the bottom side (x 61–68.5) is covered by solder mask. If the heatsink extends over this area, electrical isolation depends on the gap pad, as at the existing FET openings. Use an electrically insulating gap pad.

### 2.5 Estimated current capacity (minimum cut, A)

| Path | rev2 | rev1 | Target |
|---|---|---|---|
| VBUS J5→Q1 / Q3 / Q5 | 57.0 / 57.0 / 57.0 | 55.9 | ≥45 |
| VBUS J5→J10 | 89.5 | 66.1 | – |
| GND J6→RS1 / RS2 | 91.2 / 120.9 | 98.1 / 106.8 | ≥45 |
| GND J6→Q6 | 59.5 | 59.5 | ≥45 |
| GND J6→Q9 source | 88.1 | 88.1 | – |
| SH_A RS1→Q2 / SH_B RS2→Q4 | 187.1 / 187.9 | 187.1 / 187.9 | ≥45 |
| **PH_A J7→Q1 / Q2** | **46.4 / 46.4 (lowest)** | 73.8 / 86.3 | ≥45 |
| PH_B J8→Q3 / Q4 | 131.2 / 146.0 | 75.0 / 87.7 | ≥45 |
| PH_C J9→Q5 / Q6 | 131.1 / 146.0 | 74.9 / 87.7 | ≥45 |
| BRK_SW J11→Q9 / J11→D4 | 44.6 / 45.0 | 41.9 / 42.2 | ≥30 |

- PH_A meets its target with only 1.4 A of calculated margin. Its value is the geometric mean of 42.1 A (4-connected) and 51.2 A (8-connected). Moving the pad into the gap created a bottleneck at its left edge (x≈61.8, y 48–52).
- The increase for PH_B/PH_C results from the larger source area of the SMD pads compared with the previous through-hole pads.

### 2.6 Schematic

`foc_v16_main.kicad_sch` was regenerated to add H5 and change J5–J11 to `foc_v16:WirePad_SMD_*` footprints. Parts and PCB have zero mismatches. The main assembly CSV files contain 39 BOM lines and 112 CPL placements; there are 7 DNP components. Wire pads and mounting holes are excluded from the BOM.

## 3. Encoder rev2

Coordinates are in mm, with the origin at the board center (0,0) and +Y toward J1.

- **J1 (SM08B-GHS-TB):** rotation changed from 180° to **0°**, position **(0, +10.2)**. The cable entry faces outward in +Y.
  - Signal pads: y = 8.35, pin 1 toward −X. Mounting pads: (±6.225, 11.55). Connector body: y 8.55–12.70, x ±6.675.
  - Radial clearance to the R7.0 magnet holder increased from 0.53 mm to **1.55 mm**.
  - Outer body corner radius: 14.35 mm, 0.65 mm inside the R15 board edge. Maximum copper radius: 14.46 mm, leaving 0.54 mm to the edge.
  - The connector could not move farther out to y = 11.0–11.5 mm because its mounting pads are on the outer side at 0°. At y = 10.5 mm the clearance would be 0.27 mm; at y = 11.0 mm copper would extend beyond the board.
- Pin numbering is unchanged, so the same 1:1 GH 8-pin cable applies.
- H1 (0, −11.5), H2 (−9.96, 5.75), H3 (+9.96, 5.75), and the Ø30 mm outline are unchanged.
- The board was fully rerouted and GND stitching vias were added. The J1.2 GND via at (−3.125, 8.95) partially overlaps the edge of its pad; this is acceptable with the default via tenting.

## 4. Planned prototype checks

1. Check temperature around PH_A (J7), the path with the lowest estimated current capacity.
2. Verify wire routing for J6 (GND), now at the lower-right corner of the mainboard.
3. Verify Y1 crystal oscillation; OSC_OUT uses a 0.15 mm trace (carried over from rev1).

## 5. Proposed firmware settings (unchanged from rev1, not tested)

- **PWM polarity:** EG3112 LIN is active-high.
- **Dead time:** initial TIM1 BDTR setting 300–400 ns, to be adjusted after measurement. EG3112 adds approximately 100 ns of internal dead time and interlocking.
- **Current sensing:** rev1 design values are 19.2 mV/A with an offset of 1.654 V. Calibrate the offset at startup with PWM disabled. Two shunts measure phases A and B; phase C = −(A+B).
- **Encoder link:** RS-422 SSI; 24-bit MT6701 frame consisting of 14 angle bits, 4 status bits, and 6 CRC bits (X⁶+X+1). Start at 2–4 MHz and discard samples with status or CRC errors.
- **VBUS measurement:** 100 kΩ / 5.1 kΩ divider.
- **Proposed voltage thresholds:** flux braking at 55 V; brake chopper on at 56 V and off at 55 V; latched overvoltage fault at 57 V, restart allowed below 54 V; undervoltage at 36 V.
- The board has no reverse-polarity protection. Continuous operation at the 40 A RMS design condition requires a heatsink.

## 6. Tools

KiCad 9.0.2 and freerouting 2.1.0.
