# X-EX01 v16_hc — main board + MT6701 encoder board (2026-11-26 KST)

- Package: `main/` (main), `enc/` (encoder)
- Contents of each folder: KiCad pcb/pro/sch, gerber zip, JLC BOM/CPL, DNP list, STEP, schematic PDF, 3D renders, DRC report, parts files
- All current, loss, temperature, and cost numbers in this document are **estimates**.

## 1. Board summary
| | Main (Option A power stage) | Encoder |
|---|---|---|
| Size | 100×70 mm, 4 layers, 2 oz on all layers | Ø30 mm, 2 layers 1 oz |
| Key parts | CH32V203C8T6, EG3112×3, IPT015N10N5×6 (TOLL), 1 mΩ 3920 shunt×2, SMCJ58A, CAN SN65HVD230, 74HC4051+NTC, 12 V/3.3 V rails, SWD | MT6701 (SSI), SP3490×2, HT7533-1, PSM712×3, GH 8-pin |
| High-current pads | VBUS/GND 10 AWG, phase 12 AWG, brake resistor 12 AWG | – |
| DRC (kicad-cli, packaged boards) | 0 violations, 0 unconnected, 0 netlist mismatches | 0 violations, 0 unconnected |
| JLC files | BOM 39 lines, CPL 112, DNP 7 | BOM 10 lines, CPL 17 |

### 1.1 Routing changes
- **MCU pin swap, 1 item:** BRK_IN was moved from U1.25 (PB12) to **U1.42 (PB6 = TIM4_CH1)**. U1.25 is unused.
  - The consumer is the DNP chopper driver U9 input. It is not used as TIM1_BKIN, so any GPIO/PWM pin is acceptable.
- **Y1 (8 MHz)** rotated 180° (OSC_IN pad toward pin 5).
  - OSC_OUT passes between the crystal pads at 0.15 mm trace width.
  - This net alone uses the `foc_v16_main.kicad_dru` rule: width ≥0.12, clearance ≥0.15 (within the JLC 4-layer process).
- **C30** rotated 270° (OPA_B_P / ISN_B filter cap).

### 1.2 mincut (routed board m13, IPC-2221 ΔT20 K, 2 oz on all layers, PTH holes counted as vias) — `work/main/m13_mincut.json`
| Path | Estimated A | | Path | Estimated A |
|---|---|---|---|---|
| VBUS J5→Q1/Q3/Q5 | **55.9 (weakest)** | | PH_A J7→Q1 / Q2 | 73.8 / 86.3 |
| GND J6→RS1 / RS2 | 98.1 / 106.8 | | PH_B J8→Q3 / Q4 | 75.0 / 87.7 |
| GND J6→Q6 | 59.5 | | PH_C J9→Q5 / Q6 | 74.9 / 87.7 |
| SH_A RS1→Q2 / SH_B RS2→Q4 | 187.1 / 187.9 | | BRK_SW J11→Q9 / J11→D4 | 41.9 / 42.2 (target ≥30) |
| GND J6→Q9 source | 88.1 | | VBUS J5→J10 | 66.1 |
- All high-current paths are ≥45 A (weakest VBUS 55.9 A). The brake path is ≥30 A.

## 2. Firmware notes
- **PWM polarity:** EG3112 LIN is active-high (EG2133 is active-low). Set TIM1 CH1N–CH3N output polarity opposite to v15b.
- **Dead time:** start with TIM1 BDTR 300–400 ns and adjust after measurement. EG3112 adds about 100 ns of internal dead time and interlocking.
- **Current scale:**
  - 1 mΩ × gain 19.7 = **19.2 mV/A**, offset 1.654 V
  - Range about +80.5 / −81 A, 12-bit ADC 1 LSB ≈ 42 mA
  - Calibrate the offset at boot with PWM off.
  - Two shunts (A/B); compute C = −(A+B).
- **Encoder link (RS-422 SSI):**
  - MT6701 SSI frame is 24 bits: 14 angle bits + 4 status bits + 6 CRC bits (polynomial X^6+X+1).
  - The CSN falling edge starts the frame, with Tclk ≥64 ns. Because there is a cable, start SPI at 2–4 MHz.
  - If status bits (field weak/strong, overspeed) or CRC are wrong, discard that sample; treat consecutive N failures as a fault.
  - Main: U11 SP3490 transmits CLK and receives DO; U12 transmits CS.
  - The encoder side uses the same SP3490×2 arrangement. Each receiver has 120 Ω termination and a PSM712 TVS.
- **VBUS measurement:** 100k/5.1k divider, ratio 0.04853 → ADC 3.3 V is 68.0 V.
- **Voltage thresholds (proposed):**

  | Item | Voltage | ADC counts |
  |---|---|---|
  | Flux braking start | 55 V | – |
  | Chopper ON | 56 V | 3372 |
  | Chopper OFF (hysteresis) | 55 V | 3312 |
  | OV fault (PWM stop, latch) | 57 V | 3433 |
  | Restart allowed after OV clear | below 54 V | 3252 |
  | UV | 36 V | – |

  - Flux braking follows the moteus `servo.flux_brake_margin_voltage` method: from max 58 V − 3 V margin, dump regenerative energy in the motor with d-axis current.
  - When the chopper is DNP, flux braking is the only means of handling regenerative energy. If the chopper is populated, use both methods together.
  - SMCJ58A: VBR 64.4 V min, clamp 93.6 V.
- **Chopper (if populated):**
  - PB6 TIM4_CH1 PWM, 10–20 kHz
  - With an external winding resistor of about 2 Ω, current at 57 V is 28.5 A.
  - Limit duty and duration to the resistor watt rating.

## 3. Taken from moteus / ODrive (based on files in work/ref/)
| Item | Source file | Applied |
|---|---|---|
| Net-tie Kelvin shunt (NetTie across the shunt) | moteus r4.11 `h_bridge.kicad_sch` (NetTie_2 l.153/172, 0.5mOhm shunt) | 3920 1 mΩ shunt + net-tie Kelvin footprint (`kelvin.py`) |
| Bootstrap diode BAT41 | moteus `h_bridge.kicad_sch` l.467 (BAT41KFILM) | BAT41ZFILM (D8–D10) |
| Gate resistor 3.3 Ω | moteus `h_bridge.kicad_sch` l.1968 | HO/LO 3.3 Ω, chopper R23 3.3 Ω |
| Distributed MLCC bulk per leg | moteus `bulk_capacitance.kicad_sch` (10uF 50V ×12, l.849…) | 100 V 10 µF 1210 ×12, 4 per leg next to the HS drain |
| Current-sense input RC | moteus `current_sense.kicad_sch` (22 Ω / 1000 pF, l.645/731), ODrive v3.5 | 1k/1nF RC (about 160 kHz) |
| Input TVS | moteus `power_input.kicad_sch` (SMBJ33D, SM6T39A l.439) | raised to SMCJ58A 1.5 kW |
| Brake-resistor half-bridge/chopper | ODrive v3.5 `odrive_v35_sch.txt` (AuxHalfH, AUX_H/AUX_L/AUX_TEMP, l.130–255) | low-side chopper Q9 + freewheel D4 + J10/J11 pads (DNP) |
| 0.5 mΩ-class low-resistance shunt + amplification | ODrive v3.5 `odrive_v35_sch.txt` l.744–747, 1094 (500uOhm) | 1 mΩ + internal OPA gain 19.7 |
| Flux braking | moteus `moteus_ref.md` l.49–50 (servo.flux_brake_margin_voltage) | firmware notes section 2 |
| Bottom-side thermal contact | ODrive S1 thermal structure (`build_main.py` l.174 comment) | B.Mask open under TOLL FETs + gap pad |

## 4. Thermal assumptions
- Loss: 40 A RMS continuous, 20 kHz, 22.3 W at 48 V, 24.5 W at 58 V.
- Thermal path per FET about 8.3 K/W (RthJC 0.4 + vias + 1 mm gap pad).
- Heatsink Rth_sa ≤1.36 K/W, ambient 40 °C, heatsink 70 °C.
- The gap pad **must be insulating**: HS drain = VBUS, LS drain = PH.
- Do not place parts in the B-side FET area.

## 5. DNP list (main)
- Brake chopper kit, about 30 A rating, parts +$1.99 per board:
  - Q9 IPT015N10N5
  - D4 SS510C
  - U9 UCC27517
  - R23 3.3 Ω, R24 10k, R25 10k
  - C31 1 µF
- J10/J11 (12 AWG pads) are copper pads and are not in the BOM.
- The encoder board has no DNP parts.

## 6. Cost (set = 1 main + 1 encoder + cable) — `work/cost_set.out`
- Parts cost: JLC prices at the 10-piece tier, queried 2026-11-26.
- **PCB and PCBA figures are estimates before a quote.**
  - PCB at 5 boards: main 100×70 4L 2 oz all layers about $140, encoder about $4.
  - PCBA: setup $8 + stencil $1.5 + extended parts $3 per type + $0.0017 per joint.

| Quantity | Main (parts + PCB + PCBA) | Encoder | Cable | **Per set** |
|---|---|---|---|---|
| 5 sets | $25.38 + $28.00 + $17.49 = $70.87 | $4.26 + $0.80 + $4.40 = $9.46 | $1.20 | **about $81.5** |
| 10 sets | $25.38 + $19.00 + $9.04 = $53.42 | $4.26 + $0.60 + $2.25 = $7.11 | $1.20 | **about $61.7** |

- Extended part types: main 25, encoder 4.
- Not included: heatsink, gap pad ($3–5), shipping and duty, hand soldering of wire pads, DNP chopper kit (+$1.99).

## 7. Risks
1. **Cooling:** 40 A continuous without a heatsink is not possible. If the gap pad insulation fails, the result is an immediate short.
2. **Crystal:** the OSC_OUT 0.15 mm neck is a DRC exception rule. It is within the JLC process, but confirm oscillation start on the prototype.
3. **TOLL di/dt:** measure VS negative voltage spikes and ringing. Adjust Rg and the snubber if needed.
4. **CH32 internal OPA:** offset and bandwidth specs are not published, so measurement is required.
5. **Polymer cap ripple:** at high speed and high continuous current the rating is approached (max 26 A RMS). Measure temperature.
6. **No reverse-polarity protection:** connector polarity control is required. An anti-spark connector is recommended.
7. **Cost:** PCB and PCBA figures are estimates, not actual quotes.
