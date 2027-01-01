# 8110 actuator decisions + checklist (2026-10-13, v7 basis)

## Confirmed parts
- Shaft: JLCMC BACA Ø6 S45C straight shaft **L58**, finish None (Hard Chrome X). Shaft end -11, top end 47
- Bearings: 686ZZ ×2 (6×13×5), mount pocket Ø13.1×5
- Shaft retention: FGDA-C2E1-B-D6-T6 collar (Ø12×6, M4×2) + PA6-CF shim 6.2×8×1. Flat + 243, push only slightly toward the bearing. Do not cut a C-ring groove yourself
- Upper spacer: 6.2/8, 2.3 mm
- Coupling: Ali 45# Ø32 flange, Ø16 hub H13, bore 8, M4 set ×2 + JLCMC AYHA sleeve d6 D8 **L12** (S45C black oxide). 1 slit (under one set screw), 1 Ø4 hole (other set screw)
- Sun gear: 12T m1 bore 6, **mounted inverted** so the set screw is 6 mm above the flange (planet B10 meshes only on the upper 10~12 mm). M4×4 DIN916 cup point + flat + 641/603 (638 X, Ø2 pin X)
- Magnet cap: bonded under the collar, magnet Ø6×2.5 pocket, shaft end to magnet bottom 2.15 mm (≥2), OD14, top Ø12.05×1 groove centers on the collar OD (applied in v7)
- Steel ring: JLC order of 1 ($50 coupon), ID86/OD91/H11
- Knee (6010): flexible beam coupling (rigid X)

## Housing (not designed)
- Two PA6-CF drums: lower drum (fastened to the mount, ID≥93) + upper drum (integrated 96T ring gear, 61812-2RS)
- Mount ↔ housing M3 ×4 direct fastening + centering ledge (torque path)
- PCB on housing-side standoffs; datum is the mount-housing contact face; encoder distance adjusted with shims; concentricity within 0.3 mm
- Grease: NLGI 2, fill 1/3 of the gear chamber, partition + labyrinth seal 0.3 mm, joint O-ring/RTV, gear-chamber walls 4 loops infill 100%

## Checklist of items that must not be missed
- [x] Stator-wire kidney slot (mount v7: R31.5, width 4, 24°) — same location also needed in the housing floor
- [ ] Physical check whether stator end turns interfere with the mount flange (to R35)
- [x] Magnet-cap centering groove applied in CAD
- [x] MT6701 air gap 0.5~2.0 (recommended 1.0), SOP-8 board Ø72, M3 PCD40 45° ×4 → brass M3×20 standoffs on existing inserts (gap 1.5~1.75) or 19+0.5 washer (1.0~1.25)
- [ ] Set-screw wrench access (before installing the carrier)
- [ ] Physical check that Ø32 flange ↔ rotor lid fit

## Numbers to measure directly
- Stator OD / height (calipers)
- 42T planet face width/OD, confirm ring-gear module m1
- Winding wire diameter, number of parallel strands

## Thermal test
- No fan in v1. Measure motor NTC 80°C together with MOSFET temperature (thermocouple/IR). If a fan is needed, only on the board-cover side, separated from the air gap and walls
- Housing vents: closed in v1; add mesh/louvers after thermal testing (exclude gear chamber and 61812 area; board compartment first)

## 2026-10-16 decisions
- Back-iron ring: JLCMC ADQC-C2E1-JN-D91-d86-T11-Vd (S45C black, hardness None, ID H7), $7.50/1, $3.59/10. Cart only; pay after stator measurement (reconfirm d86).
- Planet gears: JLCMC spur m1 42T, B (face width)=10, Round Hole, HRC40~45, A Type, P (bore)=16 (choose H7 if available). First actuator 3+1 spare = 4.
- Planet bearings: 688ZZ (8×16×5, SUJ2 P6, Double Side Dust Cover) 2 per gear, 8~10. Pins Ø8 steel, retained in carrier upper/lower plates.
- Carrier lower plate (2-plate structure): through-hole larger than the sun-gear hub and coupling, no contact with the shaft, avoid the set-screw height (6 mm above the flange) or provide a Ø3 wrench hole. Sun-gear hub OD unconfirmed.
- Board: J1 (CAN) overlaps the slot → mount the board rotated 90°. Place J5/J6/J7 (phase pads) near the slot. Waiting on STEP for part heights.

## 2026-10-18 stator measurement
- OD 80.24, ID about 58, core height 10 mm. Coil-end lower protrusion is absent before winding; measure after winding and check interference with the mount flange.
- Back-iron ring d86 confirmed: with 2 mm magnets the magnet inner face is Ø82, air gap (82-80.24)/2 = 0.88 mm. Magnet height 10, ring T11, so 0.5 mm clearance top and bottom.
- ~~6010 hip roll~~ **(discarded by the 2026-10-19 decision):** hip roll was changed to 8110+1:9. See the 2026-10-19 section below. Knee 6010 is a ball-screw pushrod and is excluded (unchanged).
- Knee range of motion: ALPHA v1 20~150° (Spot official 14~160°, based on dev.bostondynamics.com About Spot, inner margin).

## 2026-10-19 decision — hip roll also 8110
- Hip pitch x4 + hip roll x4 = **8110 x8** (hip roll: 6010+1:9 → **8110+single-stage planetary 1:9**). Sharing the 8110 actuator/planetary parts with hip pitch is the rule.
- Stator/winding quantity basis: **8110 x8 + 6010 x4** (6010 is knee-only).
- Knee: **6010 + belt 1:1 + 1210 ball-screw pushrod x4**, unchanged.
- [ ] **Unconfirmed:** do not state mass, current, or cost increases versus the old 6010 hip roll as numbers until the first 8110 winding + KV/thermal tests. Final order quantity beyond test units is confirmed after those tests.
- Form context (same day): western dragon arm form (long front arms = legs and light manipulation, short hind legs, detachable dorsal wing spars, only short rear-up reach).

## 2026-10-19 order prep (not an order — for checking before payment)
- **Planet face-width decision: keep B=10 confirmed.** Basis: ① this checklist 2026-10-16 planet item and ALPHA_CONFIRMED_2026-10-07 part number `CCLD-C2E1-CF-1.0-42-B10-A-P16` both agree on B10. ② The sun gear is 18 mm long (sun12t.py extrusion 18, v7 stack upper zone) but actual mesh is only the upper 10~12 mm that avoids the set screw (6 mm above the flange) (this checklist sun-gear item), so increasing to B12 does not increase the engaged zone. ③ Two 688ZZ (5 mm) per planet = 10 mm stack matches B10 gear width flush — with B12 the bearings would be buried 1 mm each or spacer/carrier-plate spacing would need to change. ④ ALPHA_SPEC_2026-09-25 "tooth width 16 mm" and the lathe quote (2026-10-12, superseded) "sun tooth face about 15 mm" are full-width/allowance records on the sun/ring side, not planet face width, and the spec itself left "confirm tooth width/planets" as a next item → do not use them as the basis for planet B. **Conclusion: JLCMC spur m1 42T B10 A type bore 16, first actuator 3+1 spare = 4. Do not order B12.**
- [ ] **Brass inserts (unconfirmed — decide before this order):** needed at ① rotor-lid sun-flange M3 bolts 3~4 (ALPHA_CONFIRMED_2026-10-08: bolt circle Ø20 or more, brass inserts, centering boss; old CAD rotor_v0 PCD26 hole Ø4×depth 7), ② existing M3 inserts on the underside of the mount for PCB/encoder PCD40 45°×4 (fastening point for brass M3×20 standoffs). Mount↔housing M3×4 is recorded as "direct fastening", so insert use is a separate decision. **No record confirms insert OD/length/printed hole diameter (heat-set spec).** To decide: insert OD and length, and PA6-CF printed hole diameter. Proposal (unverified, freeze after coupon test): M3 heat-set, length about 5 mm class, OD about Ø4.5~4.7 mm class, printed hole Ø4.2 mm coupon first — values chosen only for consistency with the existing Ø4 hole record, not a purchase-confirmed value. Quantity (first actuator): rotor lid 4 + mount PCB 4 = 8 installed; one 20-piece pack is enough including test/rework/loss spare (8 installed + 4 coupon/failure + 8 spare).
- Detailed combined purchase list: see `order_prep_2026-10-19.md`. This section is not an order; it is for checking before payment.

## 2026-10-20 decisions
- Hip pitch: add one belt reduction stage after the 8110 1:9 planetary (ratio to be decided after KV/torque tests). Reason: in the v2 concentrated hip layout the front-hip to front-foot horizontal distance is ~230 mm (temporary) -> 7~8× torque versus v1.
- Hip roll: ball screw possible (small range). Knee: keep ball screw.
- Old 56%-Spot dimensions discarded; redesign in progress based on dragon_blockout_v2.
- 2026-10-20 addition: front legs mount separately at the shoulders (front of the body) like wing roots, fully separate from the rear hips. Rear-thigh mount / coaxial through-frame plans were discarded because of hip roll. Next blockout proceeds with a shoulder-hip separated layout instead of the v2 concentrated hip layout.
- 2026-10-20 reduction confirmed: hip pitch 1:9, hip roll 1:9, knee ball screw removed -> 1:9 planetary + belt 2:1 = 1:18. The earlier hip-pitch belt addition / hip-roll ball-screw plans are replaced by this. Open issue: no 1:9 planetary design/parts for the knee motor (6010); hip pitch 1:9 alone needs a KV test to confirm front-arm torque margin.
- 2026-10-20 option: rear-leg two-foot waddle mode = tail-on-ground support triangle (needs a tail-root brace motor/lock). Switching the rear knee back to a ball screw is decided if KV tests show insufficient stand-up torque. Rear feet: planned as unpowered passive feet (wide sole, spring/rubber restoring ankle).

## 2026-10-31 ALPHA switched to a Cerberus-type hexapod
- 6 legs × 3 joints = 18 × 8110 + 18 FOC boards (fill23 copies). The one-leg verification plan stays
- 4 head arms are servos (2 precision, 2 lift); floor gripper on hold. No weapons
- Body: 6 leg stations, walk first with 4 then add the middle 2. Battery in a lower rear slot, cooling on the top face
- Shank: fixed length + unpowered pushrod shell (outer only extends) + toe spring. Powered extension is an experiment after walking is complete
- Actuators clustered at the leg roots; knee is belt/link
- KV 60~70 target, hip 1:9, knee 1:12 (keep 1:18 pulley space)
- Board current: "12A" is not a verified spec. First 1 oz board ≤5 A; on 2 oz, step-measure while watching RT1 (estimated continuous 7~8 A, 10~15 A with cooling, peak ~20 A)
- Cooling: aluminum 1.5~2 mm backing + insulating silicone pad on the 3 Bottom-side FET locations (within radius 7 mm), avoid 0603 parts, screw clamp. First pass is plate only + RT1 measurement; if insufficient, one body fan + air path. Fan power from a distribution board, not the FOC board
- Electrical: CAN left/right 2 lines, body main board, distribution board (fuse per leg, 6 V servos, 5 V), 36 V e-stop
- [x] Estimate full hexapod weight → recalculate knee torque (2026-11-07: HEXAPOD_MASS_2026-11-07.md + canvas 「ALPHA mass budget · knee torque calculator」. all-up ≈14–20 kg, old 6.5–7.5 kg target discarded. Bulk purchase of the remaining 15 axes after 1-axis measurement and 2 oz current measurement)
- [ ] Measure 2 oz board continuous/peak current
- [ ] Measure first 8110 KV (confirm 58~72 range)

## 2026-11-20~24 ALPHA switched to a Caliburn-type humanoid (replaces the hexapod plan above)
- 2026-11-20: Cerberus hexapod -> Gundam Caliburn-style humanoid. No weapons. Hip/knee = custom 8110 QDD + FOC, arms/head = off-the-shelf servos.
- 2026-11-24 (recommended plan, not officially confirmed): first height 0.9~1 m, mass cap 12~15 kg. Long-term ~1.5 m stepwise after 1 m measurements.
- 2026-11-24 idea: only high-load joints (knee, hip pitch) use a 10100-class (Ø100) stator, KV 60 fixed, increase stack height to reduce heating. Recommended stack 15~25 mm at the 1 m stage; 40~50 mm stack considered at the 1.5 m stage. Turns must decrease with stack height to keep the same KV. Unverified.
- Order: (1) torque/thermal test of 1 knee actuator (2) one leg (3) two-leg standing (4) upper body/arms (5) shell.
- Schedule: finals from 12/7; spec freeze and knee tests after finals.
- [ ] Confirm height/mass/joint count -> knee torque calculation -> back-calculate 8110/10100 quantity and stack height/turns
- [ ] Decide Blueprint submission (opinion: FOC v14 alone, confirmation needed)
- The 18-axis/mass budget in the hexapod section above is kept only as a discarded record.

## 2026-11-26 X-EX01 humanoid (replaces the 11-24 1 m / 12~15 kg plan above)
- Name ALPHA -> X-EX01. Target height about 1.7 m, mass 40 kg or less, no weapons. Bus 48 V 13S (cells/capacity/BMS undecided).
- Board: v15b 48 V (keyed connector, no reverse-polarity protection, brake chopper not populated). v16 target 40 A RMS continuous / 60 A peak in design. FET bottom copper = VBUS/phase nodes -> insulating gap pad required; copper-free zones around heatsink screws/standoffs (locations to be marked with STEP).
- Initial estimates (human body proportions, replace after CAD): one leg 6 DOF (hip yaw/roll/pitch, knee pitch, ankle pitch/roll; 2 ankle motors on the shin + links). Thigh/shin 0.42 m each, ankle-to-sole 0.07 m, foot 0.22x0.10 m, hip spacing 0.20 m. Mass: torso+battery+electronics 17, arms 6, head 1, one leg 8 kg.
- Torque estimate (calculated, before measurement): 10050 KV60 1:9 efficiency 0.9, Kt about 0.138 Nm/A -> continuous (40 A) about 63 Nm, peak (60 A) about 67 Nm, no-load about 33.5 rad/s. Insufficient for a deep squat / one-foot stand.
- Decision: change KV to 30 instead of the reduction ratio (keep 1:9, keep backdrivability). Estimated continuous about 126 Nm / peak about 134 Nm, loaded speed about 12.5 rad/s. Copper heating at the same torque is theoretically the same -> continuous torque is decided by measured motor heating; slot fill needs checking.
- Decision: knee = Figure 03-style linear actuator. Torque is screw lead × lever arm (angle curve being calculated). For backdriving, use a large-lead ball screw/roller screw; trapezoidal lead screws forbidden.
- After finals (12/7), LIPM/ZMP biped simulation. Required inputs: knee lever-arm curve, linear-actuator max force (continuous/peak), stroke, max speed, target walking speed.
- [ ] Confirm knee ball-screw lead / lever arm
- [ ] Wind 1 × KV30 -> measure Kt, saturation current, heating (after finals)
- [ ] Confirm target walking speed (initial 1~3 km/h recommended)
