# ALPHA order-prep list for today (2026-10-19, not an order)

> SSOT: `8110_checklist.md`. This file is for checking before payment. Nothing was ordered.
> Labels: **[record confirmed]** = existing records support the spec / **[decision needed]** = quantity, spec, or source must be decided directly.

## 1. Planet face-width conflict — resolved

| Record | Value | Nature |
|---|---|---|
| 8110_checklist 2026-10-16 + ALPHA_CONFIRMED part number CCLD-...-B10-A-P16 | Planet B=10 | Planet face width itself; two sources agree |
| 8110_checklist sun-gear item | Mesh only on the upper 10~12 mm | Zone that avoids the set screw (6 mm above the flange) |
| sun12t.py / v7 stack | Sun length 18 mm | Full sun length (not the mesh zone) |
| ALPHA_SPEC 2026-09-25 | Tooth width 16 mm | Full-width record on the sun/ring side. The spec also left "confirm tooth width" open |
| lathe_quote 2026-10-12 (superseded) | Sun tooth face about 15 mm (B10+5) | Allowance used for the discarded integral-sun quote |

**Decision: B=10.** Reasons: the mesh zone is limited to 10~12 mm so the extra width of B12 does not engage; two 688ZZ (10 mm) match B10 flush; B12 would change carrier-plate spacing/spacers. Part number `CCLD-C2E1-CF-1.0-42-B10-A-P16`, 3+1 spare=4 pieces.

## 2. Brass inserts — open item

- Required locations (records): rotor lid sun-flange M3×3~4 (PCD≥20; old CAD PCD26, hole Ø4×7), mount PCB M3 inserts PCD40×4.
- Not in the records: insert OD/length, printed hole diameter for heat-set. Mount↔housing M3×4 is recorded as "direct fastening", so whether inserts are used is undecided.
- Proposal (unverified — confirm with a coupon print): M3 heat-set, length ~5 mm class, OD Ø4.5~4.7 mm class, printed hole Ø4.2 mm to start.
- Quantity: install 4 (rotor)+4 (mount)=8 → coupon/failures 4 + spare 8 = one 20-piece pack.

## 3. Combined purchase list

### JLCMC
| Item | Spec/qty | Use | Status |
|---|---|---|---|
| Back-iron ring | ADQC-C2E1-JN-D91-d86-T11-Vd, S45C black, ID H7, ×1 (minimum) | Rotor back-iron, magnet bonding face | [record confirmed] spec. ×1 ($7.50) vs ×10 ($3.59 each) quantity is [decision needed] — records say the final quantity beyond test units is confirmed after KV/thermal tests |
| Straight shaft | BACA Ø6 S45C L58, finish None, ×2 | Sun/rotor shaft (1 installed + 1 spare) | [record confirmed] spec; ×2 is a cart plan |
| Bearings | 686ZZ (6×13×5) ×4 | Mount shaft support (2 installed + spare) | [record confirmed] |
| Bearings | 688ZZ (8×16×5, SUJ2 P6, double dust cover) ×8~10 | 2 per planet gear (8 for 4 gears + spare) | [record confirmed] |
| Planet gears | CCLD-C2E1-CF-1.0-42-B10-A-P16 (m1 42T, B10, A type, bore 16) ×4 | Planetary planets (3 installed + 1 spare) | [record confirmed] (the old 10-piece purchase plan is replaced by 4 in the checklist) |
| Shaft collar | FGDA-C2E1-B-D6-T6 (Ø12×6, M4×2) ×2 | Shaft retention (1 + spare) | [record confirmed] spec |
| Sleeve | AYHA d6 D8 L12 S45C black oxide ×2 | Ø6 shaft → coupling bore 8 adapter (1 + spare) | [record confirmed] spec |
| Output bearing | 61812-2RS (=6812DDU, 60×78×10) ×1 | Carrier output support | [record confirmed] (housing v1) |

### AliExpress
| Item | Spec/qty | Use | Status |
|---|---|---|---|
| Flange coupling | 45# Ø32 flange, Ø16 hub H13, bore 8, M4 set×2, ×2 | Shaft→sun connection (1 + spare) | [record confirmed] spec |
| Sun gear | 12T m1 bore 6 ×2 | Planetary sun, mounted inverted (1 + spare) | [record confirmed] spec |

### Other / consumables (only items supported by records)
| Item | Contents | Status |
|---|---|---|
| Brass inserts M3 | See section 2. One 20-piece pack plan | [decision needed] spec not confirmed; proposal unverified |
| Brass standoffs M3×20 ×4 | MT6701 board mounting (or 19+0.5 washer plan) | [record confirmed] (checklist) |
| M4 set screws | Sun: M4×4 DIN916 cup point; for coupling/collar, check whether each part includes them | [record confirmed] sun spec. Source/inclusion is [decision needed] |
| Loctite 243 / 641·603 | Collar 243, sun 641/603 (638 forbidden) | [record confirmed] type. Seller is [decision needed] |
| Grease NLGI 2 | Fill 1/3 of the gear chamber | [record confirmed] type only |
| Planet pins Ø8 steel ×3 | Carrier upper/lower plate retention (ALPHA_CONFIRMED: hardened dowel m6) | [record confirmed] diameter only. **Length after the carrier stack is confirmed** [decision needed] — do not put an arbitrary length on today's list |
| Magnets N52 10×5×2 | 42 per rotor; records say buy ~50 / 200-piece option link | [record confirmed] spec. Whether already purchased is [decision needed] — they were not in today's cart plan |

## 4. Items not added today because there is no record (do not add arbitrarily)
- M3 bolt lengths: mount↔housing ×4, rotor flange, and 61812 clamp ring all have **no length record** → decide after measuring the stack.
- JST/CAN connectors: board J1 (CAN) and J5/J6/J7 pads are mentioned, but **no connector part-number record** → not added.
- O-ring/RTV (joint sealing is recorded but no spec), epoxy (magnet bonding is recorded but no product name): after the spec is confirmed.
