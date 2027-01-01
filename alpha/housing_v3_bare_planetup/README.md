# 8110 actuator housing v3 bare — raised planets (2026-12-29)

![Housing assembly and sections](planetup_assembly.png)

Cylindrical housing for the 8110 motor and a single-stage 1:9 planetary gearbox, with a rear encoder and a coaxial 7010 fan. The FOC v16 rev2 main driver board is mounted separately on the robot body or thigh. This housing uses the separate encoder board and the **mount_v8** stator mount.

**Status: CAD verified only. This revision has not been printed or assembled, and the v16 system has not been electrically tested.** All dimensions below are design values in mm unless stated otherwise.

## Specifications

| Item | Value | Status |
|---|---|---|
| Planetary gearing | Module 1; sun 12T, three planets 42T (10 mm face width), ring 96T; 1:9 | Design |
| Materials | Body and ring gear PA6-CF; sun and planets steel | Design |
| Envelope | Ø116.0; drum length 73.6; length with 7010 fan 93.9 | CAD |
| Mass of nine supplied housing and carrier parts | 380.6 g, excluding mount_v8 and magnet holder | Estimated print mass |
| Cooling | Eight open lower side vents, 14.0 × 18.0; total opening area 1,232.0 mm² | Design |
| Wire exit | Rear slot at 270°, 18 × 8, for motor leads and encoder cable | Design |
| Stator mount | mount_v8, boss Ø58.40, flange Ø62.40 | Design |
| Housing joint | 8 × M3×40 socket head cap screws (ISO 4762) | Design |

## Changes from the original housing v3 bare

![Before and after sections](planetup_before_after_section.png)

In the original version, the M4 set screws on the sun gear overlapped the planets axially by 4.0 mm and interfered with them. The planets, their bearings and dowels, and the carrier were raised by 4.6 mm. The purchased coupling, sleeve, and sun gear retain their original positions and geometry.

| Feature | Original v3 bare | This revision |
|---|---|---|
| Planet position | z 32.2–42.2 | z 36.8–46.8 |
| Set-screw zone | z 32.3–36.3 | z 32.3–36.3 |
| Axial separation between set-screw zone and planets | 4.0 overlap | 0.5 gap |
| Sun–planet mesh length | 10.0 | 9.5 |
| Ring–planet mesh length | 10.0 | 10.0 |
| Lower carrier plate | z 29.1–31.8 | z 33.7–36.4 |

The lower carrier plate retains the original 2.0 mm dowel engagement. The initial revision raised the planets without raising this plate, which left the dowels supported only by a boss with a 0.8 mm wall; moving the entire plate corrected this.

The eight joint-bolt counterbores were deepened from 3.4 to 6.8 mm (Ø6.2) so that M3×40 screws engage the inserts by 5.0 mm, leaving 1.0 mm to the bottom of the blind holes. The remaining wall around each counterbore is at least 1.4 mm, except at the existing outer front chamfer, where 0.6 mm remains at the front face.

The earlier internal ledge in the lower housing was removed before this revision. The partition, with its Ø101.0 outer flange, is clamped between the upper and lower housings.

## CAD verification

- Interference: 102 checked pairs involving changed, moved, or new components had no unintended overlap. The two sun set screws each overlap the sun by 8.665 mm³ because the modeled screw outer diameter replaces unmodeled threads.
- Gear meshing: no sun–planet or ring–planet overlap at the assembled position or at sampled carrier rotations of 1.0° and 2.5°. Rotation was checked at sampled positions, not continuously.
- Insertion clearances:
  - Rotor Ø96.0 through lower housing Ø99.0.
  - Coupling Ø32.0 and sun Ø14.0 through partition bore Ø34.0.
  - Sun Ø14.0 through lower carrier bore Ø20.0.
- Reports: [assembly and gear checks](verification/verify_planetup_fast.json), [joint-bolt checks](verification/verify_counterbore.json). The assembly report also contains a diagnostic that rotates the sun by 15° while holding the carrier fixed; that diagnostic reports planet–ring overlap, whereas the carrier-rotation samples above model the full planetary motion.

## Assembly notes and known limitations

- Tighten the sun set screws before installing the lower carrier and upper housing; a 2 mm hex key can only approach them directly before those parts are installed. Check rotation by hand after assembly because the set-screw clearance is 0.5 mm.
- **The current model has no fastener between the coupling flange and the rotor hub cap.** A bolted connection is proposed but not included. The gap above the coupling flange increased from 0.8 to 5.4 mm, providing room for standard M3 bolt heads.
- Carrier dowel holes are still modeled at Ø8.00. Ø8.00 holes in an earlier test housing printed too small and prevented dowel insertion; that test housing was revised separately to Ø8.10. Check the printed fit before using this design.
- The assembly models a Ø6 × 2.5 mm encoder magnet. A Ø10 mm encoder magnet was later selected; compatibility with that magnet is not confirmed for this revision.
- This is the 1:9 single-stage design. It is not a model of a future higher-ratio gearbox.

## Files

- [Complete assembly STEP](housing_v3_bare_planetup_assembly.step) — assembled positions of the housing, mount_v8, motor, transmission, encoder, and fan.

- parts/ — nine printed housing and carrier parts, STEP.
  - carrier_v3_lower, carrier_v3_upper_boss, carrier_v3_output_flange
  - housing_v3_bare_lower, housing_v3_bare_upper, housing_v3_bare_partition
  - housing_v3_bare_clampring, housing_v3_bare_encpod, housing_v3_bare_fanshroud
- parts_stl/ — corresponding STL files.
- mount_v8/ — stator mount and encoder magnet holder, STEP and STL.

Compared with the original v3 bare, only the upper housing and lower carrier plate changed shape. The upper carrier boss, output flange, and clamp ring are identical in shape and are translated by 4.6 mm in the assembled positions defined by the design.
