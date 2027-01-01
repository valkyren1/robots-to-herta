# v16 rev2 design and predicted performance

This is a summary of the control board that drives the ALPHA 8110 motor. The baseline is v16 rev2 as revised on 2026-12-13, and the 2026-12-30 package is the same board. **It is still in the design stage, so there is no record of electrical testing.**

**Correction:** the rev2 PH_A figures in this summary (46.4 A) used an all-layer current-injection assumption. Because the rev2 J5–J11 pads are F.Cu-only SMD, a recalculation with current injected only on F.Cu gives PH_A about 18.2 A. That bottleneck is fixed in rev2b; see `pcb/foc_v16_rev2b/NOTES.md`. rev2 is kept as history.

- **confirmed**: content confirmed from design files or records. This does not mean physical performance has been verified.
- **calculated**: estimates from existing documents, or values calculated this time from recorded values.
- **uncertain**: material is missing or conflicting, or the item must be measured.
- Evidence numbers follow the source list at the bottom.

## 1. Changes from previous v16 to rev2

| Item | Previous v16 | rev2 | Reason and result | Tag |
|---|---|---|---|---|
| Populated parts | Main 112, angle-sensor board 17 | Same | Assembly parts lists of the two versions were compared and are the same. Only placement and routing changed. [1][2][3][4] | confirmed |
| Mounting holes | 4 × M3 | H5 added at top-right (95.5, 5.0), 5 total | The existing cover mounting points were also matched to 5. Why H5 was added is not in the records. [1][7] | confirmed / reason uncertain |
| Large capacitors C40–C47 | Center pitch 11.0–12.1 mm | 10.47 mm | Packed together to make room for H5. Gap based on nominal diameter 10.0 mm is 10.47 − 10.0 = 0.47 mm. [1][5] | confirmed / calculated |
| Wire connections J5–J11 | Through-holes in the board | Surface pads soldered on the front only | No solder or copper remains on the back, so the face that contacts the heatsink can be made flat. Connection to back-side layers is through small plated holes. [1][4] | confirmed |
| Ground J6 | Previous location (38.6, 27.6) | (85.5, 65.5), lower right | The reason for the move is not in the records. It is opposite power wire J5, and the two wires are to be twisted together. [1] | confirmed / reason uncertain |
| Phase A J7 | Separate location | Between the phase-A power stage and the phase-B driver (63.85, 51.7) | Phase-A copper was widened on other layers, and the 3 phase-B signals that ran under that area were moved to inner layers. [1] | confirmed |
| Overvoltage protection D1 | (31.6, 27.6) | (38.6, 27.6) | Former J6 location. Height 2.3 mm, which fits in the 5.39 mm clearance under the angle-sensor board. [1] | confirmed |
| Angle-sensor board connector J1 | 180°, 0.53 mm to the magnet holder | 0°, (0, +10.2), clearance 1.55 mm | The cable exits toward the outside of the board, and clearance to the magnet holder increased. Pin numbers are the same, so the 8-pin cable is reused. The whole board was rerouted and ground stitching holes were added. [1] | confirmed |
| Thermal windows | 7 on the back | Unchanged | Insulating thermal-pad locations under Q1–Q6 and Q9 were kept. [1] | confirmed |

Current-estimate changes. Conditions are temperature rise 20 K and 2 oz copper on all layers. [1]

| Path | Previous v16 | rev2 | Target | Tag |
|---|---:|---:|---:|---|
| Input power J5 → Q1 / Q3 / Q5 | 55.9 A | 57.0 A | ≥45 A | calculated |
| Input power J5 → brake J10 | 66.1 A | 89.5 A | – | calculated |
| Ground J6 → RS1 / RS2 | 98.1 / 106.8 A | 91.2 / 120.9 A | ≥45 A | calculated |
| Ground J6 → Q6 | 59.5 A | 59.5 A | ≥45 A | calculated |
| **Phase A J7 → Q1 / Q2** | **73.8 / 86.3 A** | **46.4 / 46.4 A** | ≥45 A | calculated |
| Phase B J8 → Q3 / Q4 | 75.0 / 87.7 A | 131.2 / 146.0 A | ≥45 A | calculated |
| Phase C J9 → Q5 / Q6 | 74.9 / 87.7 A | 131.1 / 146.0 A | ≥45 A | calculated |
| Brake J11 → Q9 / D4 | 41.9 / 42.2 A | 44.6 / 45.0 A | ≥30 A | calculated |

The worst change is phase A. On the Q1 side, (73.8 − 46.4) ÷ 73.8 = **37.1%** lower, and it is now the weakest path on the board. The increase on phase B and phase C includes the calculated effect of the larger area of the new surface pads. [1]

## 2. Main design

| Item | Contents | Tag |
|---|---|---|
| Board | Main 100 × 70 mm, 4 layers, thickness 1.6 mm. Based on 2 oz copper on all layers. Angle-sensor board diameter 30 mm, 2 layers 1 oz, thickness 1.6 mm. [2][3] | confirmed |
| Control chip | CH32V203C8T6. The part definition lists 144 MHz and 2 internal op-amps. External crystal is 8 MHz; programming is through J4. [2][3] | confirmed |
| Gate drive | 3 × EG3112, +2 A / −2.5 A. Prevents high-side and low-side devices from turning on together; internal delay about 100 ns. Low-side devices turn on with a high signal. Gate resistor 3.3 Ω, pulldown 10 kΩ. [3][6] | confirmed |
| Power switching devices | 6 × IPT015N10N5, one high-side and one low-side per phase. 100 V, max 1.5 mΩ at 25 °C. [2][6] | confirmed |
| Current measurement | 1 mΩ, 5 W resistors RS1, RS2 on the low side of phases A and B. Phase C is obtained as C = −(A+B). The control-chip internal amplifier scales 19.7× to 19.2 mV/A, 1.654 V at 0 A. [1][3][6] | confirmed |
| Angle sensor | MT6701CT-STD-R magnetic sensor on a separate board. SP3490EN-L/TR, 2 on each board, send the signal as a two-wire voltage difference. The receive side has a 120 Ω termination resistor and ESD protection. [1][2][3] | confirmed |
| Power | Nominal 48 V. XL7005A makes 12 V (80 V, 0.4 A); AMS1117-3.3 makes 3.3 V. The angle-sensor board receives 12 V and steps it down to 3.3 V with HT7533-1. [2][3] | confirmed |
| Input capacitors and protection | 8 × 80 V 100 µF polymer + 12 × 100 V 10 µF ceramic. Transient overvoltage protection is SMCJ58A. **There is no reverse-polarity protection.** [1][2][3] | confirmed |
| Inter-device communication | SN65HVD230DR, 4-pin connectors J1 and J2. The 120 Ω termination can be connected or opened at solder jumper JP1; the default design of JP1 is open. [3] | confirmed |
| Temperature measurement | 4 × 10 kΩ temperature sensors on the board. 3 near the power devices of each phase, 1 near the current-sense resistors and capacitors. A separate motor-winding temperature sensor connects to J3, and the cooling fan is given 12 V. [2][3] | confirmed |
| Brake | A circuit for an external brake resistor exists, but 7 parts (Q9, D4, U9, R23, R24, R25, C31) are not populated. About 30 A class; the external resistor is assumed about 2 Ω. [1][2][3] | confirmed |
| Wires | Battery J5 and J6 are 10 AWG; motor and brake resistor are 12 AWG. [1] | confirmed |
| Mounting location | In the latest 12-axis layout, the main board is taken off the motor and mounted 4+4 on the left and right of the body and 1 each at 4 thigh locations. Only the angle-sensor board remains behind the motor. [1][7] | confirmed |

## 3. Predicted performance

Loss and thermal predictions are values calculated for previous v16. rev2 has the same parts, but there is no material that recalculated loss or temperature for the rev2 routing.

### Voltage and current

| Item | Prediction | Formula or basis | Tag |
|---|---|---|---|
| Design conditions | 48 V nominal, recorded max 58 V. Phase-current RMS 40 A continuous, peak 60 A target | [6] | confirmed |
| Peak current of a 40 A sine wave | 56.6 A | √2 × 40 A | calculated |
| Weakest copper path | Phase A 46.4 A. 1.4 A, about 3.1%, above the 45 A target | 46.4 = √(42.1 × 51.2). The more conservative of the two calculation methods is 42.1 A, below the target. [1] | calculated |
| Battery input current | Max about 42.4 A, input power then about 2,035 W | 0.75 × modulation index × 56.6 A × power factor. Theoretical value with modulation index and power factor set to 1; at modulation index 0.6 it is 25.5 A. Power is 48 V × 42.4 A. [8] | calculated |
| Voltage-protection settings | Motor internal braking starts at 55 V. Brake-resistor circuit turns on at 56 V and off at 55 V. Output stops at 57 V; restart allowed below 54 V. Below 36 V is undervoltage | Proposed values not yet tested. [1] | confirmed |
| Voltage measurement range | Max 68.0 V | 3.3 V × (100 kΩ + 5.1 kΩ) ÷ 5.1 kΩ = 68.01 V. [2][3] | calculated |
| With brake resistor fitted | 28.5 A at 57 V, peak about 1,625 W | 57 V ÷ 2 Ω = 28.5 A, 57² ÷ 2 = 1,624.5 W. This is a peak value, so on-time and duty must be limited. [4][6] | calculated |
| Motor output-shaft torque | 8110, 60 KV, 1:9, about 35–43 Nm at 40 A peak | Estimate from 2026-12-13. Not a board measurement; includes magnetic saturation. [7] | calculated |

### Loss and heating

Conditions: phase-current RMS 40 A, switching 20 kHz, drive voltage 12 V. [4][6][8]

| Item | Prediction | Formula or basis | Tag |
|---|---|---|---|
| Power-device conduction loss | 3-phase total 7.2 W at 25 °C, 10.58 W at about 110 °C | Hot resistance = 1.5 mΩ × 1.47 ≈ 2.205 mΩ. If one device per phase carries the current, 3 × 40² × 0.002205 Ω ≈ 10.58 W. Room temperature 3 × 40² × 0.0015 Ω = 7.2 W. [8] | calculated |
| Total power-device loss of one phase | 7.42 W per phase at 48 V, 8.16 W at 58 V | 48 V record: conduction 3.53 + switching 3.14 + reverse recovery 0.30 + output capacitance 0.10 + diode during transition delay 0.35 ≈ 7.42 W. [8] | calculated |
| 3-phase total power-device loss | **22.3 W at 48 V, 24.5 W at 58 V** | Per-phase loss × 3. 48 V is 22.27 W, 58 V is 24.49 W. Gate-drive loss about 0.24 W is separate. [4][8] | calculated |
| Current-sense resistor loss | 0.8 W each (low-side device 50%) to 1.6 W (low-side device 100%) | 40² × 0.001 Ω = 1.6 W; half of that at 50%. Peak 60 A is 60² × 0.001 = 3.6 W. [8] | calculated |
| Power devices + 2 current-sense resistors | About **23.9–25.5 W** at 48 V, max about **27.7 W** at 58 V | 22.27 + 2 × (0.8–1.6), 24.49 + 2 × 1.6. Gate drive, power circuits, copper traces, and motor loss are excluded. [8] | calculated |
| Holding with the motor stopped | At DC 56.6 A, conduction loss about 3.5 W per device (50% duty), about 7.1 W if all current is on one side. At 60 A peak, about 7.9 W on one phase | 56.6² × 0.002205 ≈ 7.06 W, 60² × 0.002205 ≈ 7.94 W. [8] | calculated |
| Device temperature | About 101 °C inside the device when the heatsink is 70 °C | Existing thermal path 8.3 K/W = device 0.4 + board about 4.6 + 1 mm pad about 3.3. 70 + (22.27 ÷ 6) × 8.3 ≈ 100.8 °C. Value when split evenly across 6 devices. [6][8] | calculated |
| Required heatsink performance | Existing document: 1.36 K/W or less. Using the loss above as-is gives 1.35 K/W at 48 V; including current-sense resistor loss at maximum gives about 1.18 K/W | (70 °C − ambient 40 °C) ÷ loss. The existing value divided by 22 W. [4][8] | calculated |
| Input capacitors | Polymer nominal 800 µF, ceramic nominal 120 µF. Ripple current max about 26 A RMS | 8 × 100 µF, 12 × 10 µF. Ripple rating of 8 polymers is 8 × 2.9 A = 23.2 A (100 kHz). There is an assumption that at 20–40 kHz this is 0.7–0.8× that value. How the remaining ripple is shared by ceramics and the battery is uncertain. [2][6][8] | calculated |

The existing design conclusion is that continuous 40 A without a heatsink is not possible. The 2026-12-23 record also said that a 2.5 mm flat plate without fins plus only a 4010 fan has thermal resistance about 6–10 K/W, so 40 A continuous is not possible. Mounting to the aluminum body was most recommended; if only a fan is used, 5–8 mm heatsink fins are needed. [4][7] **calculated**

### Control period and measurement resolution

| Item | Prediction | Formula or basis | Tag |
|---|---|---|---|
| Switching period | 20 kHz, 50 µs | 1 ÷ 20,000 = 50 µs. Value used in the loss calculation. [6][8] | calculated |
| High-side/low-side transition delay | Initial setting 300–400 ns | Time both devices are off so they do not turn on together. EG3112 internal about 100 ns is added. [1] | confirmed |
| Actual current, speed, and position control period | Unknown | Not found in the records. Programming is deferred until after assembly. | uncertain |
| Current measurement range | About +80.5 A / −81.0 A | Assumption of leaving 0.1 V at each end of the conversion range. (3.2 − 1.654) ÷ 0.0192 ≈ 80.5 A. This does not mean the board continuous allowable current is this value. [4][8] | calculated |
| Current resolution | About 42 mA | 3.3 V ÷ 4,096 ÷ 0.0192 V/A ≈ 0.042 A (12-bit). [4][8] | calculated |
| Current input filter | About 160 kHz | 1 ÷ (2 × π × 1 kΩ × 1 nF) ≈ 159 kHz. Calculated from resistor and capacitor values in existing documents. [3][4] | calculated |
| Angle resolution | 16,384 counts per revolution, motor angle **0.02197°** | 14-bit → 2¹⁴ = 16,384. 360° ÷ 16,384 ≈ 0.0220°. [1] | calculated |
| Angle converted to joint output | About **0.00244°** at 1:9 | 0.02197° ÷ 9. This only divides the motor-side sensor, so gear backlash and twist are not included. Actual accuracy also differs from this value. [1][9] | calculated |
| Angle-signal transfer | Start at 2–4 MHz, about 12–6 µs for one 24-bit packet | 24 bits = angle 14 + status 4 + error check 6. 24 ÷ 2 MHz = 12 µs, 24 ÷ 4 MHz = 6 µs. Time between packets is excluded. [1] | calculated |
| Inter-device communication speed | No setting record | [1][3] | uncertain |

### Cost

Values estimated on 2026-11-26 for previous v16. There is no actual quote for rev2. [4]

| Quantity | Estimated cost of 1 set | Tag |
|---|---|---|
| Order of 5 sets | about $81.5 | calculated |
| Order of 10 sets | about $61.7 | calculated |
| Full 12 axes | Using the 10-set unit price as-is, 12 × $61.73 ≈ $741 | calculated |

1 set is the main board, angle-sensor board, and cable. Heatsink and thermal pad ($3–5), shipping, duty, hand soldering of wires, and brake-circuit parts are excluded. Fitting the brake circuit is about +$1.99 per board. [4]

## 4. Checks before ordering or assembly

1. **Insufficient phase-A margin — calculated.** The left edge of phase-A pad J7 is the bottleneck. The average is 46.4 A, but the conservative calculation is 42.1 A. Also, the peak of 40 A RMS is 56.6 A, and the target peak current is 60 A. This current calculation is for a continuous 20 K temperature rise, so it cannot directly judge a short peak current. How many seconds 60 A can be applied is **uncertain**. Before ordering, it is good to review whether the phase-A bottleneck can be widened. [1][6]
2. **Copper-current calculation may have been optimistic about interlayer connections — uncertain.** When the calculation code starts from a pad whose name begins with J, it injects current directly into same-net copper around the pad on all 4 layers. That matches the through-hole pads of previous v16, but rev2 solders wires on the front only, so the limit of going through small plated holes may not have been fully reflected. [10]
   - Recorded plated holes are about 1.2 A each. J7 is 11 × 1.2 A = **13.2 A**, J8 and J9 are 16 × 1.2 = **19.2 A**, J5 is 35 × 1.2 = **42.0 A**. [1][8] **calculated**
   - Some current also flows in front-side copper, and there may be connection holes outside the pads, so these values are not the actual board limit. The previous design plan recommended 24 or more at each end of the phase outputs. Rechecking with current injected from the front only is recommended. [6]
3. **Copper thickness — confirmed; manufacturing effect uncertain.** When ordering, the main board must be specified directly as **2 oz on all 4 layers**. The manufacturing information files record all 4 layers as 0.035 mm (1 oz). Calculations are based on 2 oz. [1][3]
4. **Thin crystal traces — uncertain.** The crystal output trace is 0.15 mm wide, and a separate inspection rule has a minimum of 0.12 mm. The initial design plan, however, lists 0.16 mm as the minimum trace width and clearance for the 2 oz process. Existing release documents say it is within the manufacturing process, so the two records conflict. Confirm with the manufacturer before ordering, and check on the prototype whether oscillation starts. [1][4][6]
5. **Heatsink short — confirmed.** Copper in the back-side thermal windows is connected to power or a motor phase. An **electrically non-conductive** thermal pad must be used, and insulation between aluminum and power/ground must be checked before applying power. On 2026-12-23 a risk was found that through-bolts of a thin heatsink could pierce the pad, so the board side was changed to flat, rear-closed screws. [1][7]
6. **Pad-thickness record mismatch — uncertain.** Board documents list the thermal pad as 1.0 mm; previous housing records use a condition that compresses 1.0 mm to 0.80 mm. Actual compressed thickness and thermal resistance must be checked in the current separated layout. [1][7]
7. **Capacitor spacing — calculated / uncertain.** The 7 remaining warnings in the main-board design check are courtyard overlaps around C40–C47 and are accepted exceptions. Shorts and unconnected nets are 0 on both boards. At nominal diameter 0.47 mm remains, but if two neighboring capacitors are both assumed to be the recorded maximum diameter 10.3 mm, only 10.47 − 10.3 = **0.17 mm** remains. Confirm with the manufacturer whether assembly is possible at this spacing. Clearance between the H5 screw head and C44 is also 1.36 mm in the board documents and 1.06 mm in the previous housing design. [1][7][11]
8. **Wire retention — confirmed.** Plated holes in the pads wick solder, so enough solder must be used. Surface pads can pull off if the wire is tugged, so thick wires must be separately tied and secured. Also check the path of GND wire J6, which moved to the lower right. [1][12]
9. **Brake and reverse connection — confirmed.** The default assembly has no brake-resistor circuit, so regenerative energy depends on the motor internal braking function that starts at 55 V. Check whether voltage exceeds 57 V when the motor stops quickly. The recorded clamp voltage of protection device SMCJ58A is 93.6 V, higher than the ratings of the 80 V capacitors and the buck power chip. Whether those parts are safe at a large transient voltage is **uncertain**. There is no reverse-polarity protection, so battery polarity must be marked. [1][3][4]
10. **Firmware settings — confirmed.** Previous v15b settings must not be reused as-is. EG3112 turns the low-side device on with a high signal, and current conversion is 19.2 mV/A. At startup, calibrate current zero-offset with outputs off. The brake signal is PB6. [1][4]
11. **Wiring-record mismatch — uncertain.** By circuit definition the angle-sensor cable is 8-pin, but the 2026-12-23 checklist lists the angle-sensor connection as 4 wires. Use an 8-pin 1:1 cable as the basis for ordering and assembly. In the separated layout, high-current wires and angle-sensor wires are to be kept 2–3 cm or more apart, twisted, and shielded. [1][3][7]
12. **Mounting holes — uncertain.** The latest layout mounts the main board on the body and thighs. Checks that there was no interference in the previous housing do not verify the current body and thigh mounting structure. Confirm that H1–H5 locations match the current mounting structure. There is also a record of changing the angle-sensor magnet from the existing Ø6×2.5 mm to 10 mm diameter, so magnetic-field state and angle must be checked on the actual magnet. [7]

### Values that must be measured

- Temperatures of phase-A J7, power devices, current-sense resistors, capacitors, and the motor when raising 20 → 30 → 40 A. [1][7]
- Time for which 60 A peak current and holding current at standstill can be allowed.
- Voltage spikes and ringing when turning power devices on and off, and input-voltage rise when stopping the motor.
- Zero-offset and response speed of the internal current amplifier, and measurement accuracy at small current.
- Actual angle error of the angle sensor, communication errors versus cable length, and crystal oscillation.
- Actual voltages of the 12 V and 3.3 V supplies, and current draw including the fan and angle sensor.
- Motor winding resistance, actual speed constant, and actual torque. There is no confirmed winding record yet for the next motor that will use this board. [7]
- Current part prices and rev2 fabrication and assembly quotes.

Following the cost-first rule, as in the existing plan, the first motor should be run first at low current on the already ordered fill23 boards, and v16 rev2 should be used only after stable operation. [9]

## Sources

1. `pcb/foc_v16_rev2/NOTES.md`, `pcb/foc_v16_rev2/main/foc_v16_main_mincut.txt`
2. `pcb/foc_v16_rev2/v16_rev2_parts_list.md`
3. `pcb/foc_v16_rev2/main/parts.py`, `pcb/foc_v16_rev2/enc/parts_enc.py`, board design files and manufacturing files in the same package
4. Previous v16: `pcb/foc_v16/NOTES.md` and parts files
5. design notes / build log
6. design notes
7. `alpha/docs/8110_checklist.md`
8. calculation logs (`loss_v16.py`, `loss_v16.out`, `misc_calc.py`, `misc_calc.out`, `cu_calc.out`)
9. design notes (2026-12-28)
10. design notes (`mincut.py`; code was read and not executed)
11. `pcb/foc_v16_rev2/main/foc_v16_main_drc.rpt`, `pcb/foc_v16_rev2/enc/foc_v16_enc_drc.rpt`
12. design notes (housing v2)
