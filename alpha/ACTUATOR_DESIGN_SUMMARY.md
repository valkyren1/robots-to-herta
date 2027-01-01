# Actuator design and predicted performance

This is the next actuator layout for ALPHA. It is based on the hip and knee specifications recorded as the final specification on 2026-12-29 12:38 (Korea time). **This layout is still a recorded plan; there is no 3D design file made for this layout and no physical test record.**

This layout was chosen because it is later than the last single-stage design `housing_v3_bare_planetup`, which finished at 12:09 the same day, and there is no later record that changed the actuator layout. Two-stage reduction, 100 KV, a knee ball screw, and two 6010 motors at the knee were decided. Hip 1:25 and knee 1:30 are values entered in the table; there is no record that those numbers were separately confirmed. [1][2]

- **confirmed**: content confirmed from design files or records. This does not mean physical performance has been verified.
- **calculated**: estimates from existing design notes, or values calculated this time from recorded values.
- **uncertain**: material is missing or conflicting, or the item must be measured.
- Evidence numbers follow the source list at the bottom.

## 1. Changes from the previous design

The previous design is an actuator using a 60 KV 8110 motor and a 1:9 single-stage planetary. The purpose of the change was to carry a heavier load. [1][2][3][4]

| Item | Previous single-stage design | Recent layout | Reason and result | Tag |
|---|---|---|---|---|
| Hip motor | 8110, 60 KV | 8110, 100 KV (about 9 turns per tooth), 8 axes | Motor speed compensates for the speed lost by increasing the reduction ratio. The first demonstration motor is not to be rewound and is to be finished at 60 KV. [1][2] | confirmed |
| Hip reduction | Single-stage planetary 1:9, 12/42/96T | Two-stage planetary 1:25, both stages 18/27/72T | Intended to produce more force with less current. Using the same gear combination on both stages can reduce part types. [1][2][3] | confirmed |
| Knee | 8110 actuator beside the hip and a 4-bar pushrod | Two stacked 6010 motors of 6020 class, 100 KV, direct-drive ball screw + pushrod, 4 axes | Changed to a ball screw to increase knee force, and chose a smaller motor to keep the leg slim. Two 6010 motors were chosen because they are easier to obtain. [1][2][5] | confirmed |
| Current | Board basis RMS 40 A continuous, peak 60 A target | Default max 25 A, extra only when standing up, with a time limit | Reduces gear load. How many amperes for how many seconds when standing up is not decided. [1][6] | confirmed / extra current uncertain |
| Sensors | Magnetic angle sensor MT6701 on each motor | MT6701 on each motor, plus an angle sensor on the knee axis | Knee angle can be known at power-on. [1][6][7] | confirmed |
| Robot target | 12.5–14 kg, payload 3–5 kg | About 20 kg, payload 5–10 kg, typical 1.0–1.2 m/s | Kept: PA6-CF body and ring gear, metal sun and planet gears, cooling with air exiting the side, v16 rev2 board. [1][5] | confirmed |

There are also two other current designs. Both were made before the layout above.

- **`housing_v3_bare_planetup` (2026-12-29)**: the latest 1:9 design among those completed through 3D design. The sun-gear set screw overlapped the planets by 4.0 mm, so the planets were raised 4.6 mm to leave 0.5 mm. The earlier `housing_v3_bare_sunlow` was discarded because purchased coupling parts had to be machined. [3][5]
- **`housing_v2_fill23` (2026-12-20)**: the 60 KV, 1:9 first demonstration unit now being assembled. It uses 42T planets, Ø8×20 mm pins, 688ZZ bearings, and upper and lower carrier plates. [5][8]

## 2. Structure and main parts

| Item | Contents | Tag |
|---|---|---|
| Hip transmission | 8110 motor → first-stage planetary → second-stage planetary → output. Both stages are sun 18T, planets 27T, ring 72T. The calculation used a fixed ring gear and carrier output. [1][2] | confirmed |
| Hip gear-tooth conditions | Ring 72 = sun 18 + 2 × planet 27, so centers match. With 3 planets equally spaced, (18 + 72) ÷ 3 = 30, so the assembly condition also matches. The earlier draft had 3 planets per stage, but the last table has no count. [1][2][7] | calculated |
| Hip gear size | The last table has no gear module or face width. The earlier draft was stage-1 module 1 and face width 6–8 mm, stage-2 module 1.25 and face width 12–15 mm. Using those modules on 72T, ring pitch diameter is 1 × 72 = 72 mm and 1.25 × 72 = 90 mm. The 2026-12-22 record kept module 1 for the PA6-CF ring gear. [1][5][7] | calculated / final values uncertain |
| Knee motor | Two of the same 6010 from the same seller stacked to 20 mm stack length. Diameter is about 21 mm smaller than 8110 and stack length is 10 mm longer. The rear rotor iron must also cover the full 20 mm, and the knee-motor turn count is not decided. [1][2] | confirmed / winding uncertain |
| Knee transmission | Motor → ball screw 1:1 direct drive → pushrod → knee lever. Lead 10 mm, lever 48 mm, screw travel about 92 mm. Knee range is 14–160°, total 160 − 14 = 146°. The stated 100–120 was recorded as the 100–120° interval used while walking. [1][2][7] | confirmed |
| Knee support | Axial screw force must be taken by a dedicated bearing on the screw side, not by the motor bearings. The parts that hold this bearing block and nut are metal. Which bearing to use is undecided. [1][7] | confirmed / part number uncertain |
| Materials and cooling | Body and ring gear are PA6-CF; sun, planets, and screw support are metal. Air contacts the coils directly and exits through side holes. [1] | confirmed |
| Power and electronics | 48 V nominal, 13-cell series 5 Ah high-discharge battery, fuse, emergency stop. Control board is `foc_v16 rev2`; host computer is Jetson Xavier NX. [1] | confirmed |
| Robot size | About 70 × 40 × 47 cm, thigh and shank 25 cm each. Approximate values set without a layout drawing. [1][10] | calculated |
| Undecided dimensions | Housing OD, overall length, pins, bearings, and all insertion-hole diameters of the new layout do not exist yet. [1][3] | uncertain |

## 3. Predicted performance

All torques are at 25 A, and speeds are at 48 V no-load. Efficiencies used are hip 85% and knee 90%, assumed in existing design notes. They are not measured efficiencies. [1]

### Reduction ratio and speed

| Item | Prediction | Formula or basis | Tag |
|---|---|---|---|
| Hip reduction ratio | 1:25 | One stage = 1 + 72 ÷ 18 = 5. Two stages = 5 × 5 = 25. [1] | calculated |
| Knee reduction ratio | 1:30.16 at mid angle | 2π × lever 48 mm ÷ lead 10 mm = 30.16. [1][7] | calculated |
| Motor no-load speed | 4,800 rpm | 100 rpm/V × 48 V. [1] | calculated |
| Hip no-load speed | 192 rpm = 20.1 rad/s | 100 × 48 ÷ 25 = 192 rpm. 192 × 2π ÷ 60 = 20.11 rad/s. | calculated |
| Knee no-load speed | 16.7 rad/s at mid angle | 100 × 48 ÷ 30.16 × 2π ÷ 60 = 16.67 rad/s. Taking the ratio as 30 gives 16.8 rad/s. | calculated |
| Speed comparison with previous single stage | Previous 33.5 rad/s. New hip is 60% of previous | 60 × 48 ÷ 9 × 2π ÷ 60 = 33.51 rad/s. 20.11 ÷ 33.51 = 0.60. [2] | calculated |

### Torque

| Item | Prediction | Formula or basis | Tag |
|---|---|---|---|
| Torque constant of the 100 KV motor | 0.0827 Nm/A | 60 ÷ (2π × 100) × √3 ÷ 2 = 0.0827. Same as about 0.083 Nm/A in existing design notes; the calculations below used that recorded value 0.083. The actual value must be measured. [2] | calculated |
| Hip motor torque | 2.075 Nm at 25 A | 0.083 Nm/A × 25 A. | calculated |
| **Hip output torque** | **44.1 Nm including loss**, 51.9 Nm with no loss | 2.075 × 25 × 0.85 = 44.09 Nm. 2.075 × 25 = 51.88 Nm. [1] | calculated |
| **Knee output torque** | **56.3 Nm including loss at mid angle**, 62.6 Nm with no loss | 0.083 × 25 × 30.16 × 0.90 = 56.32 Nm. 0.083 × 25 × 30.16 = 62.58 Nm. Value assuming the same torque constant if the motor is also 100 KV. [1][2] | calculated |
| Axial force of the knee ball screw | About 1,173 N at 25 A | 2.075 Nm × 0.90 × 2π ÷ 0.010 m = 1,173 N. | calculated |
| Previous single-stage torque | 31.1 Nm at 25 A with no loss | 0.138 Nm/A × 25 A × 9 = 31.05 Nm. Previous 1:9 reduction is 1 + 96 ÷ 12 = 9. [2][3] | calculated |
| Continuous torque | Unknown | Holding torque and heating must be measured on the first motor. The values above do not mean they can be produced continuously. [1][2] | uncertain |

### Payload, mass, inertia, backlash

| Item | Prediction | Formula or basis | Tag |
|---|---|---|---|
| Static torque on the knee | No payload about 15 Nm (about 6.6 A), payload 5 kg about 18 Nm (about 8.2 A), payload 10 kg about 22 Nm (about 9.9 A) | Assumed two-leg support and 15 cm horizontal distance between knee and foot. With 5 kg payload, (20 + 5) kg × 9.81 m/s² ÷ 2 × 0.15 m ≈ 18.4 Nm. [9] | calculated |
| Mass | No mass record for the new layout. For reference, 12 actuators and boards in the existing structure are about 13–15 kg | Subtracting from robot 20 kg leaves 5–7 kg for battery, body, legs, and wiring. Adding two-stage gears and a ball screw may exceed 20 kg. The 9 output parts of existing single-stage `housing_v3_bare_planetup` are about 380.6 g. [3][10] | uncertain |
| Motor inertia felt at the output shaft | 625× the motor inertia itself (hip), about 910× (knee at mid angle) | Reflected inertia = motor inertia × reduction². Hip 25² = 625, knee 30.16² ≈ 910. Versus previous 1:9, the hip is (25 ÷ 9)² ≈ 7.7×. Absolute value could not be obtained because motor inertia is missing. Gear inertia is excluded. [2] | calculated / absolute value uncertain |
| Gear backlash | No decided value for the new 72T ring gear | Existing module 1, 96T ring gear turned smoothly at 0.30 mm and was too tight at 0.25 mm. Whether that can be reused on the new two-stage set must be checked with coupons. [5] | uncertain |
| Battery | Full charge 54.6 V, nominal energy 240 Wh | 13 × 4.2 V = 54.6 V. 48 V × 5 Ah = 240 Wh. [1][16] | calculated |

## 4. Cost

There is no full quote for the new layout. The figures below are reference values left in existing records.

| Item | Recorded amount | Formula or basis | Tag |
|---|---|---|---|
| Planned extra spend for the remaining 11 axes | Target about 1,000,000 KRW, realistic estimate 1,300,000–1,800,000 KRW | Based on the previous design on 2026-12-22. Plan is to order the rest together after the first axis runs correctly. [5] | confirmed |
| Steel gears of the new layout | May exceed the previous budget | If the hip has 3 planets per stage, 8 hip axes need sun gears 8 × 2 = 16 and planets 8 × 2 × 3 = 48. Previous single stage for the same 8 axes is sun gears 8 and planets 24. [1][7] | calculated |
| Control boards | Previous v16 basis, about $81.5 per set for a 5-set order, about $741 for 12 axes | Estimate of 2026-11-26. The 12-axis amount is 10-set unit price $61.73 × 12. Cooling, shipping, duty, and similar items are excluded. [6] | calculated |
| Existing test pins | 450 KRW each, 3 × 1,350 KRW + shipping 3,500 KRW = 4,850 KRW | Ø8×20 mm pins purchased 2026-12-23. Pins for the new layout are not decided. [5] | confirmed |
| 6010 stator, ball screw, new gears, battery | No record | No quote for this layout was found. [1][2] | uncertain |

Following the cost-first rule, parts should be bought only after the first demonstration actuator runs stably. [5]

## 5. Risks and checks

1. **Thigh space — confirmed.** Screw travel alone is about 92 mm, which is 92 ÷ 250 = 36.8% of the 250 mm thigh length. The stacked motor, nut, bearing block, and links also have to fit. It cannot be said to fit until it is laid out in 3D. [1][2]
2. **Force weakening at the knee ends — calculated.** A previous estimate said that if 146° is used symmetrically with a simple link, force at the ends drops to about 30% of mid-range. Applying that as-is gives 56.3 × 0.30 ≈ 16.9 Nm. Which end is the actual start angle for standing up can be known only with link coordinates. [1][7]
3. **PA6-CF ring-gear strength — uncertain.** There is no calculation of whether the 1:25 output stage can hold 44 Nm. Even in the earlier 1:18 plan, module 1 was judged possibly short of margin when moisture-absorbed PA6-CF and repeated load are considered. There was also an opinion to make the existing lower-carrier pin engagement of 2 mm deeper. [2][11]
4. **Stacked knee motor — uncertain.** Coating on the faces where the two stators meet can create a gap or misalign teeth. Heat in the middle may also be hard to extract, and actual speed constant and continuous torque are unknown. [2][12]
5. **Turn count — calculated / uncertain.** About 9 turns on the hip 8110 was converted from an estimate of 15 turns at 60 KV as 15 × 60 ÷ 100 = 9. The actual speed constant of the first motor must be measured and confirmed. The first motor had a cut winding; on 12-30 there was a plan to solder the end wires, but there is no solder result and no resistance record. [1][5][13]
6. **fill23 lower carrier plate lifting — phenomenon confirmed, cause uncertain.** On 2027-01-01, during assembly, the fill23 lower carrier plate was found to be lifted.
   - Pins are Ø8×20 mm. If they enter the upper carrier to the full 8 mm, they should protrude 20 − 8 = 12.0 mm below the upper boss. Of that, 10 mm is taken by two 688ZZ (5 + 5) and the gear, and 2 mm enters the lower blind hole. [5][8][14]
   - Two candidate causes: the upper hole is tight so the pin did not enter fully, or the lower blind hole sagged during printing and became shallower than 2 mm. Measurement values have not been received yet. [14]
   - First measure how far the pin protrudes from the top; if it is 12.0 mm, measure the lower-hole depth. If both are correct, check that the two bearing heights and the gear width are each 10.0 mm or less. The floor wall of the lower hole is only 1.1 mm, so it must not be drilled through. [5][14]

### Insertion-hole check

A hole or passage must be larger than the outer diameter of the part being inserted. **The new 1:25 and ball-screw layout has no insertion dimensions, so it cannot be checked. The following violations were found in the existing single-stage designs.**

| Location | Hole or passage | Inserted part | Difference | Judgment | Tag |
|---|---:|---:|---:|---|---|
| Carrier pin hole of the original fill23 design | Ø8.00 mm | Pin Ø8 mm | 8.00 − 8 = 0 mm | **Violation.** Records say it is a press fit that is pushed in. [5][8] | confirmed |
| Carrier pin hole of the actually printed fill23 | 7.8 mm | Pin about 8 mm | 7.8 − 8 = −0.2 mm | **Violation.** The pin actually jammed midway. [5] | confirmed |
| fill23 revised carrier | Ø8.10 mm | Pin Ø8 mm | 8.10 − 8 = +0.10 mm | Design value passes. No further record of printed dimensions. [5] | confirmed / print uncertain |
| `housing_v3_bare_planetup` carrier pin hole | Ø8.00 mm | Pin Ø8 mm | 0 mm | **Violation.** The same problem remains in the last single-stage design before printing. [3][15] | confirmed |
| fill23 688 bearing | Measured 7.9 mm, remeasured 7.96 mm | Plus-tolerance pin Ø8 mm | 7.96 − 8 = −0.04 mm | **Violation.** The bearing did not go onto the pin. Pins were reordered with −0.01 mm tolerance. [5] | confirmed |
| fill23 lower-housing support ledge | Original Ø92.0 mm. Converted from the 12-27 record after machining, 96.0 mm | Rotor Ø96.0 mm | Original −4.0 mm, later 0 mm | **Violation.** Subtracting remaining ledge width 1.5 mm from inner-wall radius 49.5 mm gives 2 × (49.5 − 1.5) = 96.0 mm. Whether it was machined further is unconfirmed. [5] | confirmed / current state uncertain |
| 61812 bearing seat of fill23 and `housing_v3_bare_planetup` | Ø78.00 mm | Bearing Ø78 mm | 0 mm | **Violation under a strict criterion.** However, a coupon fitted by hand and turned smoothly, so this value was confirmed. [5][8][15] | confirmed |
| `housing_v3_bare_planetup` lower housing | Ø99.0 mm | Rotor Ø96.0 mm | +3.0 mm | Pass [3] | confirmed |
| `housing_v3_bare_planetup` partition | Ø34.0 mm | Coupling Ø32.0 mm, sun Ø14.0 mm | +2.0 / +20.0 mm | Pass [3] | confirmed |
| `housing_v3_bare_planetup` lower-carrier center | Ø20.0 mm | Sun Ø14.0 mm | +6.0 mm | Pass [3] | confirmed |
| 8110 stator and `mount_v8` | Stator ID Ø58.50 mm | Mount Ø58.40 mm | +0.10 mm | Pass [3][5] | confirmed |

There are also problems from existing designs that must not be carried into the new layout. `housing_v3_bare_planetup` has no bolts fastening the rotor lid to the coupling, so the force-transfer method remains only a proposal. On fill23, the sun-gear set screw and the planets overlap by 0.1 mm based on screw outer diameter. [3][5] The v16 rev2 board phase-A allowable current dropped to 46.4 A by calculation, and conservatively 42.1 A. That is still above 25 A, but it must be checked before raising current when standing up. Also, the difference between battery full-charge voltage 54.6 V and brake-start voltage 55 V is only 55 − 54.6 = 0.4 V. [6][16]

## Sources

1. design notes (2026-12-29), final specification table
2. design notes (2026-12-29), reduction ratio, speed constant, and knee-motor decisions for the v16 motor
3. `alpha/housing_v3_bare_planetup/README.md`, `alpha/housing_v3_bare_planetup/verification/verify_planetup_fast.json`
4. design notes (2026-12-28)
5. `alpha/docs/8110_checklist.md`
6. `pcb/foc_v16_rev2/DESIGN_SUMMARY.md`, `pcb/foc_v16_rev2/NOTES.md`
7. design notes (2026-12-29), first full draft and knee ball screw
8. design notes (housing_v2_fill23)
9. design notes (2026-12-29), walking current and payload
10. design notes (2026-12-29), overall size and mass
11. design notes (2026-12-29), PA6-CF ring-gear strength review of the 1:18 plan
12. design notes (2026-12-29), review of stacking two 6010 motors
13. design notes (2026-12-30), winding cleanup
14. design notes (2027-01-01), fill23 lower carrier plate lifting
15. design notes (housing_v3 CAD source)
16. design notes (2027-01-01), battery full-charge voltage in the v16 rev2 change review
