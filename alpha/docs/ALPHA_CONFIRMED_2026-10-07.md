# ALPHA confirmed decisions (2026-10-07)

## Motors / stators
- 8110 bare stator x4: OD 81, bore 58.5, height ~10 mm (measure), 36 slots, tooth tip 5.02, slot opening 2.00 (seller drawing).
- 6010 bare stator x8 (cart 1005009081915022, ~11,791 KRW): 61.5 x 36 x 10 mm, listed "24P". Slot count UNCONFIRMED (18 or 24). Asked seller.
- Rotor kits (SteadyWin WK etc.) rejected: all 16-24 KV. Wind ourselves to ~100 KV.

## Rotor (DIY hybrid)
- Hub: PA6-CF (dry filament, main nozzle on Bambu X2D, hardened steel nozzle).
- Back-iron: seamless carbon-steel CNC ring only (NOT stainless). Cup/lid PA6-CF.
  - 8110 ring ID (v1, 2026-10-10): Ø86 (0.5 mm gap) ~ Ø86.5 (0.75 mm gap) with 2 mm magnets. Older 87–89 mm discarded. Final after caliper stator OD.
  - 6010 ring ID: ~67.5 mm (2 mm) / ~69.5 mm (3 mm), based on OD 61.5 (still provisional).
- Magnets 8110: 42 poles, N52 10x5x2 mm (buy ~50), bonded with thin epoxy directly to steel (no plastic between).
- Magnets 6010: 28 if 24-slot, 24 if 18-slot (pending).
- Air gap v1: 0.5–0.75 mm (not ~1.0 mm).

## Winding
- Wire: QZY-2/180 enamelled, 0.49 mm, 500 g x 2 rolls. https://ko.aliexpress.com/item/1005008971961230.html (~23,200 KRW + 7,402 shipping)
- 8110: wye, 9 turns/tooth, 3 strands 0.49 mm (~40 m / ~70 g per motor). Measure KV, final turns = 9 x KV/100.
- 6010: 24-slot -> 18 turns, 2x0.49; 18-slot -> 26 turns, 1x0.49 (pending slot count).
- Slot liner required (Nomex/Kapton).
- Pattern calculator: Emetor / bavaria-direct (36N42P).

## Planetary 1:9 (m1: sun 12T / planets 42T / ring 96T)
- Sun: CNC, integrated with shaft (12T root ~9.5 mm; bored stock gear too weak). Material S45C.
- Planets x3: JLCMC steel S45C 42T m1, bore 16 mm, 688 bearings (8x16x5) x2 each.
- Pins: 8 mm hardened dowel pins (m6).
- Ring 96T: PA6-CF print.
- Carrier: 2 plates + 3 posts; ASA first test, PA6-CF if it deforms. Grease.

## Printing
- Bambu X2D: PA6-CF / PPA-CF / PPS-CF supported on hardened nozzles.
- Walls 5-6 lines, min section ~5 mm. Topology optimization for frames.
- Impact parts (feet/bumpers): TPU or plain PA.

## Tools
- Digital caliper: stainless 150 mm, Naver ~15,900 + 3,000 KRW.

## Pending
- 6010 slot count (seller email; Gmail alert for [seller address removed] until 10/21).
- 8110 stator real height, tooth body width (measure).
- Sun gear CNC quote. Carbon-steel tube source.

- Magnet purchase link (10×5×2 N52, 200-piece option about 25,000 KRW, default listing is 20 pcs): https://ko.aliexpress.com/item/1005013031522968.html

- Planet gear part number (JLCMC S45C black finish, module 1, 42T, width 10, A type, bore 16 mm): CCLD-C2E1-CF-1.0-42-B10-A-P16 / buy 10 ( $2.12 each, shipping about $10.10)

- 6010: 24 teeth confirmed from the listing photos (physical recheck still needed) → assume 24 slots, 28 magnets, 18 turns 2×0.49 mm, wye connection, back-iron ring ID about 67.5 mm. 2 per leg, buy 2~3.
- Knee: 6010 + belt 1:1 + ball screw 1210 + pushrod (knee_v1_concept.png)

## Motor/actuator structure confirmed (2026-10-08)
- Outrunner: stator fixed to the housing center post; cup rotor (carbon-steel CNC ring + magnets + PA6-CF hub) rotates outside
- One CNC (S45C) part integrating sun gear + short shaft + flange; flange fastened to the rotor lid with 3~4 M3 bolts (bolt circle diameter 20 mm or more, brass inserts, centering boss)
- Planetary gears sit immediately in front of the rotor lid (the shaft does not pass through the stator)
- 96T ring gear is fixed to the housing (can be printed integral with the housing); pins of the 3 planets turn the output carrier; the carrier rotates on a large bearing. Reduction 1 + 96/12 = 9
- Material: PA6-CF by default. After thermal testing, quote only problem parts from JLC (PA12-CF / aluminum CNC, etc.)
- Thermal management: NTC 10k on the winding, reduce current at 70 degrees, cut off at 80 degrees. Fan air passes board → stator → rotor vents in that order
- Knee: 6010 + belt 1:1 + ball screw 1210 + pushrod
- Supports: PA6-CF body + ASA interface (dual nozzle); print from an external spool

## Shaft/bearings confirmed (2026-10-09)
- The sun-gear integral shaft is supported by 2 × 688 bearings inside the center post (spaced apart to limit cup-rotor tilt). Magnet-stator gap about 0.5 mm.
- Axial retention is required because of magnet attraction: C-clip or shoulder.
- No 8110 placeholder STEP was generated. CAD is done directly in Fusion; if stuck, use screenshots as a click guide.
- Section concept drawing: `actuator_section_concept.png` (saved in the local work folder).

## Rotor v1 confirmed (2026-10-10)
- Back-iron: seamless carbon-steel CNC ring only (thickness 2–3 mm). Cup and lid printed in PA6-CF.
- Magnets: 42, 2 mm thick × 10 mm tall, bonded directly to the inside of the ring with thin epoxy (plastic must not sit between magnet and steel).
- Air gap v1: 0.5–0.75 mm → ring ID ≈ Ø86 (gap 0.5) ~ Ø86.5 (gap 0.75). Older 87–89 mm discarded.
- JLC quote: finalize after measuring stator OD with calipers. Until then CAD proceeds with a placeholder (Ø81).

## Shaft C-ring CAD dims (2026-10-11)
- See `shaft_c_ring_8mm.md`: EQDA C nom.8 → groove d2 **7.6** (0/-0.06), width m **0.9**, land n≥**0.6**, ring t **0.8**, d3 **7.4**. Source JLCMC EQDA / JIS B 2804-2001.
