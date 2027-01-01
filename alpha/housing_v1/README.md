# ALPHA 8110 + 1:9 planetary shared-module housing v1 (2026-11-15)

The SSOT is `../8110_checklist.md`. Dimensions were measured directly from `actuator8110_v7_assembly.step` and `mount_v7.step`. Coordinates are Z-up, and Z values match the Y values of the v7 assembly. The stator wire slot faces +X.
`REDUCTION.md` (previous record, 2026-09-06, 1:40, 5010 basis) is an older record and was not applied. Only the 1:9 planetary is used; there is no cycloidal stage.

## Files
| File | Contents |
|---|---|
| `housing_v1.py` | Parametric model. Parameters are at the top; running it regenerates STEP and STL |
| `check_v1.py` | Interference and clearance checks, assembly STEP, mass, renders |
| `housing_lower_v1.step/.stl` | Lower drum. Floor + motor chamber + joint lugs. Print **with the floor on the bed**, no supports |
| `housing_upper_v1.step/.stl` | Upper drum. Integrated 96T ring gear + 61812 seat + bracket flange. Print **with the flange face on the bed**, no supports |
| `housing_partition_v1.*` | Partition plate. Separates the gear chamber from the motor chamber and acts as a labyrinth seal. Print as a flat plate |
| `housing_clampring_v1.*` | Ring that clamps the 61812 outer race |
| `housing_boardcover_v1.*` | PCB cover cup. Includes a cable-exit notch |
| `housing_v1_assembly.step` | Housing + v7 parts + PLACEHOLDER (carrier, pins, 42T planets, 61812, PCB outline, standoffs, knee pulley space). For checking only; do not print |
| `housing_v1_section.png` | Axial section (XZ) |
| `housing_v1_iso*.png`, `housing_*_v1_iso.png` | Exterior, 1/4 cutaway, and per-part views |
| `check_results.json`, `mass.json`, `check_log.txt` | Raw check results |

> Why the partition between the upper and lower drums is a separate plate: attaching the partition to either drum creates a Ø99 bridge that cannot be printed without supports. It was made a plate, and that plate also centers the two drums.

## Measured values (from the v7 STEP)
- **Rotor OD is Ø96** (rotor_v6b_hub_cap cup). The steel ring Ø91 sits inside it. Therefore the lower-drum ID was set to **Ø99**, not "≥93" (radial clearance 1.5).
- Rotor z −0.5~23, coupling flange top z28.3 (r16), sun z28.3~46.3 (tip Ø13.98), set screw z34.3
- Mount v7: puck Ø57.9, thickness z1~13. Flange Ø70, z1~3. Bottom boss Ø22, z −4~1. PCB holes Ø4, PCD40, 45°. Slot R31.5 / width 4 / 24°
- Stator r29.25~40.5, z3~13

## Key dimensions
| Item | Value |
|---|---|
| Drum OD / lower drum ID | Ø107 / Ø99 (wall 4.0) |
| Ring gear | 96T m1 20°, face width 12 (z35.2~47.2, 1 mm above and below planet B10). Tip Ø94.4 (+0.2), root Ø98.9 (+0.2), tooth space +0.25 (`RING_BACKLASH`). Minimum wall around the ring 4.05 |
| Planets / PCD | 42T B10, z36.2~46.2 (assumed). Center distance 27 |
| 61812 seat | Ø78.0 × 10 (z57.9~67.9), support ledge Ø73. Seat wall 6. Print test rings 77.8/78.0/78.2 first |
| Clamp ring | Ø75.2/Ø90 × 3, M3 × 6, PCD84 (inserts in the upper drum) |
| Mount centering | Floor center hole Ø22.2 captures the mount boss Ø22 (radius 0.1 → concentricity within 0.3) |
| Mount ↔ housing | **M3 × 4, PCD46, 0/90/180/270°**. Fastened from below the floor with counterbore Ø6.5×3 (assumed; see below) |
| Floor | z −4.5~1 (r≤35.5, thickness 5.5). Outside r35.5 the floor drops to z −1.5 (thickness 3, axial 1.0 under the rotor) |
| Slot | R31.5 / width 4 / 24°, +X (same location as mount v7) |
| PCB standoff holes | Ø7.5, PCD40, 45° (existing brass standoffs on the mount side pass through the floor) |
| Drum joint | z31.8. M3 × 8, PCD117, 22.5°+45°n (upper flange Ø3.4 through → lower lug inserts) |
| **Standard bracket flange** | Upper-drum flange Ø126 × 4. **M4 × 8, PCD117, 0°+45°n**, Ø4.5 through + nuts (hands reach between the lugs under the flange). Can be rotated in 45° steps, so hip pitch, hip roll, and knee share it |
| Hard stops | 4 bolt-on stop-block locations (45°+90°n). Pad top z60, 2 M3 inserts each |
| Partition | Ø102.8 × 3 (z29.8~32.8). Radial 0.29~0.31 to the sun tip (labyrinth seal 0.3). Top groove r11.7~13.3 depth 1 (secondary labyrinth for the carrier lip) |
| Vent locations | Lower drum 90°/270°, z3~20 flats (wall 3.0). Closed in v1. Excludes the gear chamber and 61812 area |
| Board cover | Ø80 × 25 (z −29.6~−4.5). Fastened with M3×6 to 7 mm M-F standoffs under the PCB. Cable notch 14×8, 180° |
| Overall length | z −29.6~67.9 = 97.5 (about 104 including the carrier output face) |
| Insert holes | M3 Ø4.2×5.5 (**unverified, coupon first**), M4 Ø5.6 (currently unused) |

### Print-side standards (the carrier is out of scope this time; space is reserved)
- Carrier boss Ø60 → 61812 inner race. Output flange Ø70, z68.4~74.4 (clears the outer race)
- Proposed output face: M4 × 8, PCD56 + center pilot + Ø16 through-hole (for wiring)
- Knee role: Ø50×20 pulley space reserved above the output face (up to HTD 2:1, total 1:18). The tensioner uses the bracket-flange M4 pattern. A 1:12 single-stage design was not made

## Interference check results (minimum distance, mm)
| Pair | Value |
|---|---|
| Rotor ↔ lower drum | **1.0** (floor, axial). Radial 1.5 |
| Rotor ↔ partition | 4.5 |
| Coupling ↔ partition | 1.5 |
| Sun ↔ partition (labyrinth) | **0.29** |
| Stator ↔ lower drum | 4.5 (excluding end turns) |
| Mount ↔ lower drum | 0.1 (spigot radius), overlap 0 |
| Carrier placeholder ↔ upper drum ring | **4.0** |
| Carrier ↔ partition | 0.3 (lip labyrinth) |
| Planets ↔ carrier plates | 0.5 |
| Planets ↔ ring (phased) | overlap 0. Backlash 0.26 mm (pitch circle, planet rotation 0.7°) |
| PCB outline ↔ board cover | **1.0** |
| PCB outline ↔ lower drum | 12.9 |
| PCB outline ↔ magnet cap | 2.6 |
| Standoffs ↔ floor holes | 0.58 |
| Overlap between parts | all 0 |

## Estimated print mass (PA6-CF 1.2 g/cm³)
Walls are around 4 mm, so 4 wall loops are essentially solid. Mass was therefore calculated as nearly solid regardless of infill setting.
| Part | g |
|---|---|
| Lower drum | ~88 |
| Upper drum (gear chamber 100%) | ~98 |
| Partition (100%) | ~29 |
| Clamp ring | ~7 |
| Board cover | ~28 |
| **Total** | **~250 g** (excluding carrier) |

The HEXAPOD_MASS budget for housing+carrier is 80~150 g, so this **exceeds the budget**. Places to reduce in v2: lugs instead of a full-ring flange, thin the partition to 2.5 mm, board cover to 1.6 mm, rib pockets in the 61812 seat.

## Assumptions (exposed as parameters)
1. **Mount ↔ housing bolt pattern M3×4 PCD46 (0/90/180/270):** no confirmed value is in the records. Mount v7 does not have these holes, so **4 insert holes must be added on the underside of the mount (mount v8)**. PCB holes (PCD40 45°) and the slot were avoided.
2. The housing floor sits directly under the mount, and the PCB is below that. This matches the checklist item "slot also in the housing floor". Standoffs still pass from the mount inserts through the floor, so the MT6701 gap is unchanged.
3. Planet position z36.2~46.2: avoids the top of the sun set-screw hole z35.95, up to the sun top z46.3.
4. Ring tooth space +0.25, tip/root +0.2: estimated print tolerances. Confirm with coupons.
5. PCB part height: bottom ≤6, top ≤1.6 (waiting on STEP).
6. Joint sealing is an RTV land (no room for an O-ring groove at OD107, deferred to v2).
7. Assembly order: mount+rotor → partition → carrier and planets onto the sun → lower the upper drum to mesh → 61812 → clamp ring. Planets must enter from below (they do not fit through the upper Ø78 hole).
8. Wiring pass-through: the sun and shaft occupy the axis, so a housing through-hole is not possible. Use the carrier Ø16 through-hole and an external cable clip instead.

## Items to measure / open
1. **Confirm the mount bolt pattern** (whether to use PCD46 M3×4). Once decided, add insert holes to mount v8.
2. **How far stator end turns drop below z3 after winding:** clearance under the mount flange (r≤35) is 0; outside that it is 4.5 mm.
3. **Actual 42T planet face width, OD, and planet height:** only 0.25 mm from the set screw, so confirmation is needed. Also print ring-gear tolerance coupons.
4. M3 insert specification (OD and length) → `M3_INSERT_D`
5. Whether to accept the mass-budget overrun (~250 g) or reduce it in v2
