# 8110 housing v1 Fusion dimension table (2026-10-14)

SSOT: `8110_checklist.md` (v7). This file is a summary for starting in Fusion. Values not measured with calipers stay as placeholders; only confirmed numbers need to be entered.

## Items that can be CAD'd now (confirmed)
- Material: two PA6-CF drums (lower drum + upper drum)
- Lower drum: fastened to the mount, internal ID ≥ 93 (steel ring OD91 + clearance). Mount v7 outline is about Ø70 (R35), so the lower drum must be larger than that
- Mount ↔ housing: M3 ×4 direct fastening + centering ledge (torque goes through this face)
- Stator-wire kidney slot: also needed in the housing floor at the same location as the mount (R31.5, width 4, 24°)
- Upper drum: integrated 96T m1 ring gear (print tooth-space clearance 0.1~0.15). Housing OD target ~110 (spec)
- Carrier output bearing: 61812-2RS (60×78×10). Housing lid U-groove + M3 clamp ring. Seat wall 5 mm + ribs. Print seat test rings Ø77.8 / 78.0 / 78.2 first
- Carrier: lower plate + upper plate + pins + 3 posts. Upper-plate Ø60 boss → 61812. v1 uses one 61812; only a lower 61812 location is left empty in the housing
- Planet pin PCD: center distance 27 mm (12T+42T)/2 × m1
- PCB: fastened directly with standoffs to the existing M3 inserts on the underside of the mount (PCD40 45°×4) (not to the housing). MT6701 air gap 0.5~2.0 (recommended 1.0). SOP-8 board Ø72, M3 PCD40 45°×4 → brass M3×20 or 19+0.5 washer
- Concentricity: encoder/mount within 0.3 mm. Gap adjusted with shims
- Grease: NLGI 2, fill 1/3 of the gear chamber. Partition + labyrinth seal 0.3 mm. Joint O-ring/RTV. Gear-chamber walls 4 loops, 100% infill
- Vents: closed in v1. After thermal testing, mesh/louvers only in the board compartment (exclude gear chamber and 61812 area)

## Leave as placeholders and fit later
- Stator OD / height (calipers). Affects only the axial stack and rotor hub height. ID≥93, mount fastening, ring gear, and 61812 can proceed now
- 42T planet face width/OD, confirm physical ring-gear module m1
- Set-screw wrench access (before installing the carrier)
- Physical fit of Ø32 flange ↔ rotor lid

## Recommended Fusion order
1. New Component `housing_lower`: cylinder ID93+, mount M3×4 + centering ledge + kidney slot in the floor
2. New Component `housing_upper`: 96T internal ring gear + 61812 seat (one of the three test-ring tolerances)
3. Insert mount v7 STEP → Joint only the fastening faces and check interference
4. Rough carrier lower and upper plates (box/disk) → only the 61812 boss needs to be exact
5. Put STEP + section screenshots in the 8110 work folder

## Do not
- Recut the rotor/shaft based on a guessed stator height
- Cut a C-ring groove yourself (forbidden by the checklist)
- Touch software/firmware PRs (hardware first)
