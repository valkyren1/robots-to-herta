# X-EX01 FOC v16 rev2 — parts list for one set, including external motor NTC

Design parts list. These boards have not been electrically tested. Every populated component and LCSC part number below matches the assembly BOM CSV files; the CSV files use different row counts (main 39, encoder 10).

## 1. Mainboard (`foc_v16_main`) — JLC SMT BOM (40 lines)
| Designator | Description / specification | Package | LCSC part number | Quantity |
|---|---|---|---|---|
| Q1–Q6 | IPT015N10N5 (100V 1.5mΩ FET) | PG-HSOF-8-1 | C108964 | 6 |
| U1 | CH32V203C8T6 (MCU) | LQFP-48 | C3001172 | 1 |
| U3 | SN65HVD230DR (CAN transceiver) | SOIC-8 | C12084 | 1 |
| U4 | XL7005A (buck regulator) | SOIC-8-EP | C50848 | 1 |
| U5 | AMS1117-3.3 (3.3V LDO) | SOT-223 | C6186 | 1 |
| U6, U7, U10 | EG3112 (gate driver) | SOIC-8 | C111908 | 3 |
| U8 | 74HC4051PW (analog multiplexer) | TSSOP-16 | C5645 | 1 |
| U11, U12 | SP3490EN-L/TR (RS-422 differential transceiver) | SOIC-8 | C26735 | 2 |
| Y1 | 8MHz 20pF crystal | 3225-4P | C2682774 | 1 |
| D1 | SMCJ58A (TVS, 58V) | SMC | C151899 | 1 |
| D2 | SS110 (Schottky) | SOD-123F | C2909969 | 1 |
| D5–D7 | PSM712 (ESD protection) | SOT-23 | C32677 | 3 |
| D8–D10 | BAT41ZFILM (Schottky) | SOD-123 | C222251 | 3 |
| L1 | 100uH 0.7A inductor | SWPA4030S | C2849478 | 1 |
| FB1 | 600R@100MHz ferrite bead | 0603 | C1002 | 1 |
| RS1, RS2 | 1mΩ 5W shunt resistor | 3920 Kelvin | C558628 | 2 |
| **RT1–RT4** | **NTC 10k B3380 (board temperature)** | **0603** | **C13564** | **4** |
| C40–C47 | 80V 100uF polymer capacitor | 10×12.5 | C53120969 | 8 |
| C60–C71 | 10uF 100V X7R | 1210 | C5156756 | 12 |
| C8 | 1uF 100V | 0805 | C5370002 | 1 |
| C15–C17 | 22uF 25V | 0805 | C45783 | 3 |
| C18–C20 | 2.2uF 25V | 0603 | C45336895 | 3 |
| C21–C23, C28 | 1uF 50V | 0603 | C90540 | 4 |
| C3–C7, C9, C24–C27 | 100nF | 0603 | C14663 | 10 |
| C29, C30 | 1nF | 0603 | C100040 | 2 |
| C1, C2 | 33pF | 0603 | C1663 | 2 |
| R1, R26 | 120Ω | 0603 | C22787 | 2 |
| R2, R20–R22, R30–R35 | 10kΩ | 0603 | C25804 | 10 |
| R3 | 1.2kΩ | 0603 | C22765 | 1 |
| R4–R9 | 3.3Ω (gate resistor) | 0603 | C22979 | 6 |
| R10, R13, R14, R17 | 1kΩ | 0603 | C21190 | 4 |
| R11, R15 | 38.3kΩ | 0603 | C23034 | 2 |
| R12, R16 | 18.7kΩ | 0603 | C22893 | 2 |
| R18 | 100kΩ | 0603 | C25803 | 1 |
| R19 | 5.1kΩ | 0603 | C23186 | 1 |
| J1, J2 | CAN GH1.25-4P | SM04B-GHS-TB | C2845399 | 2 |
| J3 | AUX FAN+/NTC GH1.25-4P | SM04B-GHS-TB | C2845399 | 1 |
| J4 | SWD GH1.25-4P | SM04B-GHS-TB | C2845399 | 1 |
| J12 | ENC GH1.25-8P | SM08B-GHS-TB | C2829257 | 1 |

## 2. Encoder board (`foc_v16_enc`) — JLC SMT BOM (11 lines)
| Designator | Description / specification | Package | LCSC part number | Quantity |
|---|---|---|---|---|
| U1 | MT6701CT-STD-R (magnetic encoder) | SOIC-8 | C3003196 | 1 |
| U2, U3 | SP3490EN-L/TR (RS-422 differential transceiver) | SOIC-8 | C26735 | 2 |
| U4 | HT7533-1 (3.3V LDO) | SOT-89-3 | C14289 | 1 |
| D1–D3 | PSM712 (ESD protection) | SOT-23 | C32677 | 3 |
| J1 | ENC GH1.25-8P | SM08B-GHS-TB | C2829257 | 1 |
| C1, C2 | 1uF 50V | 0603 | C90540 | 2 |
| C3 | 10uF | 0805 | C15850 | 1 |
| C4–C6 | 100nF | 0603 | C14663 | 3 |
| R1, R2 | 120Ω | 0603 | C22787 | 2 |
| R3 | 47Ω | 0805 | C17714 | 1 |

## 3. Separate and do-not-populate components (DNP and external NTC)
| Item | Description / specification | LCSC part number / notes | Quantity |
|---|---|---|---|
| **External motor-winding NTC** | **10kΩ ±1% leaded NTC (B3380 or B3950, temperature rating ≥130°C, epoxy/glass bead)** | **Connects to mainboard `J3` (GH1.25-4P); cable and GH1.25-4P plug required separately** | **1** |
| Q9 (DNP) | IPT015N10N5 (brake chopper FET) | C108964 | 1 |
| D4 (DNP) | SS510C (brake freewheel Schottky 100V 5A) | C19229 | 1 |
| U9 (DNP) | UCC27517DBVR (brake gate driver) | C99395 | 1 |
| R23 (DNP) | 3.3Ω (0603) | C22979 | 1 |
| R24, R25 (DNP) | 10kΩ (0603) | C25804 | 2 |
| C31 (DNP) | 1uF 50V (0603) | C90540 | 1 |
