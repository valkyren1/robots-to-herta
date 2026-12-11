# ALPHA hardware budget — 2026-10-04 (KRW)

FX: 1 USD ≈ 1,343 KRW (Oct 4 2026). AliExpress prices are what a logged-out KR visitor saw on 2026-10-04. Search-card prices show the **cheapest SKU** and sometimes a new-user bait price. Item pages hit reCAPTCHA, so most SKU-level prices and shipping are **unverified** (marked "card").
Labels: **C** = confirmed (URL). **E** = estimate (reasoning given). **U** = user-supplied fact.

## 0. Fixed line (U)
- 12 bare stators (4× 8110 + 8× 6010) from "Elf te 공식 스토어", **₩202,284 total in the user's cart**. Listing: https://ko.aliexpress.com/item/1005009081915022.html
  - I saw the 6010 SKU at ₩15,429 regular, free shipping. A ₩9,829 new-user price exists but is limited to 1 per customer.
- Remaining budget for everything else: **₩497,716**.

## 1. Per-motor comparison (one joint motor, without gearbox or driver)

| Option | 6010 | 8110 | Notes |
|---|---|---|---|
| A. Complete outrunner to rewind | **₩33,869** (C): ₩24,900 + ₩8,969 shipping, 6010 130KV DJI-MG1 type, 6 mm shaft, ~270 g. https://ko.aliexpress.com/item/1005012501349790.html (3 sold, 0 reviews; slot/pole not stated; weight from https://www.amazon.com/dp/B0C85G8NQ9) | **₩145,256** (C): SunnySky M8110 150/190KV ₩141,000 + ₩4,256 shipping, 36N42P. https://ko.aliexpress.com/item/1005011721761734.html. User reports complete 8110s cost >₩200k / ~₩140k bare, so **ruled out**. | Used 8110 ₩62,497 (card, 1005011673904946); refurbished ₩66,800 (card, 1005012924219399). |
| A'. Frameless kit (wound stator + magnetized steel rotor ring) | SteadyWin WK6010 **₩43,124** (C: ₩35,675 + ₩7,449). 28P, 156 g, KV16, Ø68×15.5. https://ko.aliexpress.com/item/1005004921307899.html, spec https://steadywin.cn/en/h-pd-28.html | SteadyWin WK8110 ₩47,814 card + shipping ~₩7.4k (E, same store) ≈ **₩55k**. 36N42P, 206 g, KV24. https://ko.aliexpress.com/item/1005005834622695.html, spec https://steadywin.cn/en/h-pd-62.html | Generic 6010 kit ₩31,391, free shipping (card, 1005008444977226). An "8110 robot joint" listing at ₩32,321 (1005011896239832) is probably stator only. |
| B. Bare stator + full CNC steel rotor (JLCCNC) | ≈ **₩110,800** (E). Rotor $56.94/pc at qty 8 = ₩76.5k (C, live JLCCNC instant quote, no login, 45# steel, OD72/ID66 cup) + DHL share + other parts | ≈ **₩141,700** (E). Rotor $74.33/pc at qty 2–4 = ₩99.8k (C, same quote, OD93/ID87) + shipping share + other parts | Quote: https://jlccnc.com/cnc-machining-quote. DHL $31.23 shown, destination not set. Order >$150 may also owe KR VAT. **Most expensive route, rejected.** |
| **C. Hybrid (PRIMARY)**: bare stator + cut steel-tube back-iron ring + printed PA-CF bell/hub with magnet pockets + N52 blocks + bearings + shaft, 1.0–1.2 mm gap | **₩35.8k standard / ₩31.1k lean** (breakdown below; cart-scaled stator) | **₩40.8k standard / ₩34.4k lean** | Every part is cheap except the stator. The stator is already a fixed cost. |

### C. Hybrid rotor breakdown per motor (6010 / 8110)

**Stator**
- ₩15,429 / ₩16,213 before cart scaling. Covered by the fixed ₩202,284.

**Steel back-iron ring, ₩4,000 / ₩6,000 (E)**
- Listing: carbon-steel precision tube OD66–90 mm, card ₩16,242, SKU length unknown. https://ko.aliexpress.com/item/1005007331261566.html. Assumed about 4–5 rings of ~16 mm cut per tube.
- 6010 sizing: stator OD 60 + 2×1.1 gap + 2×3 mm magnet means ring ID ≈ 68 mm, so a tube of about OD74/ID68 (C listing range).
- 8110 sizing: needs ring ID ≈ 89 and OD ≈ 95. That is **outside this listing's 66–90 range**. Use 2 mm magnets (ID ≈ 87) or a rolled 1.5–2 mm low-carbon strip.
- **Do NOT use 304 stainless.** It is non-magnetic and is what most "steel tube" listings actually are.

**Magnets: 28 pcs (6010, 24N28P) / 42 pcs (8110, 36N42P), N52 10×5×2–3**
- Standard estimate ₩5,000 / ₩7,000 (E).
- Lean estimate ₩2,500 / ₩3,500, based on a Korean 10×5×2 at **₩80/pc** (C, https://conyhub.kr/products/147013/; grade not stated).
- AliExpress 100 pcs N52 12×5×2 listing: https://ko.aliexpress.com/item/1005010660213660.html (pack price not verified). 10×5×3 listing: https://ko.aliexpress.com/item/1005009984824453.html (card ₩1,526 floor).
- Pole pitch is 7.0 mm (6010) and 6.2 mm (8110), so 5 mm-wide blocks fit.

**Bearings, ₩3,193 / ₩2,128 (C, card)**
- 6806ZZ: 4 for ₩7,620 (https://ko.aliexpress.com/item/1005004655110314.html).
- 61808: 3 for ₩2,520 (https://ko.aliexpress.com/item/795772099.html).
- 688: ₩1,288 (https://ko.aliexpress.com/item/33010923410.html).

**Other parts**
- Shaft: ₩2,000 (E). 8 mm chrome rod from ₩1,526 (https://ko.aliexpress.com/item/1005009649711463.html).
- Magnet wire: ₩2,500 / ₩3,000 (E). Listing from ₩1,526 (https://ko.aliexpress.com/item/1005010277105575.html).
- Filament for the bell: ~40 g.
  - Polymaker PA6-CF ₩34,042 per 0.5 kg ≈ ₩2,700 (card, https://ko.aliexpress.com/item/1005012131262736.html).
  - Generic PA6-CF ₩12,065/kg ≈ ₩500 (card, https://ko.aliexpress.com/item/1005007074692958.html).
- Epoxy: ₩1,000 (E).

### Maker references for printed rotors

**Caden Kraft, 2025:** https://cadenkraft.com/ironless-cycloidal-planetary-actuator/
- Fully printed PA6-GF rotor with **no steel**. Uses a Halbach array of 42× 12×5×3 N52 plus 42 Halbach magnets, **0.7 mm gap**, on a 10010 36-slot stator.
- Performance: 29.4 N·m at 50 A, coil surface 78 °C. About $40 per actuator plus an MKS XDrive Mini.
- His FEMM run: a normal array with no iron gives **72%** of the torque of an iron-backed array.

**JeongSeoJin (Korean student):** https://github.com/JeongSeoJin/quasi-direct-drive-actuator
- 8110 stator, 36N42P, 42 N52 magnets, **0.5 mm gap**, CNC aluminium rotor with **no back-iron**. 8.8 N·m.
- His post-mortem lists the missing back-iron (flux leakage) and the multi-part shaft causing an uneven gap as the main faults.

**SimpleFOC forum, Jorgefer88:** https://community.simplefoc.com/t/3d-printed-bldc-out-runner-motor/726
- AliExpress 8110 core rewound, printed rotor, **1.3 mm gap**, 1.1 N·m at 3.5 A.
- **The PLA parts failed when the coils reached 60–70 °C.** He moved to PA-CF/PC.

**User-supplied YouTube references (not re-verified by me):**
- GakFB8Tdd98: 36N42P, 10×5×3 N52, 1.23 mm gap, CNC 1045 rotor, ~$400 actuator.
- oNFNxutb0vo: 110 stator, stainless CNC bell, ~$400; burned a DIY controller and switched to an MKS XDrive.

**I did not find a documented build with a printed bell plus a press-fit steel tube ring. This exact combination is untested by others.**
- Forum guidance on the ring: low-carbon steel, thickness about the magnet thickness (≥ ~2 mm here). A paper clip sticking to the outside means the ring is too thin. https://endless-sphere.com/sphere/threads/backing-ring-for-motors-steel-spec.34788/
- Expect roughly −10–20% Kt at a 1.1 mm gap vs ~0.5 mm commercial gaps (E). 3 mm magnets offset some of this.

### Thermal limit vs walking (E)
Method:
- Motor constant from SteadyWin data (C): WK6010 Kt 0.61 / R_ll 10.28 Ω → Km ≈ 0.19 N·m/√W. WK8110 Kt 0.39 / R_ll 2.29 Ω → Km ≈ 0.26 N·m/√W.
- At 100 KV this gives R_ll ≈ 0.25 Ω (6010) and 0.14 Ω (8110). Hand-wound copper loss taken as ×1.5.
- Load case: 8 kg robot, 0.22 m legs.

| Case | Joint torque | Motor current | Copper loss |
|---|---|---|---|
| Standing, knee (ratio ≈ 19.6 via ball screw) | ~2.6 N·m | ~1.4 A | **~0.7 W** |
| Crouched, knee | ~3.5 N·m | 1.9 A | ~1.3 W |
| Trot stance peak, knee | ~10 N·m | 5.6 A | ~12 W peak, **~3 W average** |
| Trot, hip pitch 8110 with 1:9 | ~4 N·m | 5.2 A | ~5.6 W peak, ~1.4 W average |

What this means:
- Assume 5–10 K/W stator→ambient inside a printed housing in still air (E). Then 3 W gives +15–30 K, which is fine. A sustained 12 W (long hard push, stall against an obstacle, 15 A holds) gives +60–120 K, which is **not OK**.
- The binding limit is **N-grade magnets at 80 °C max** (SteadyWin also rates its motors −20…80 °C, 120 °C demag), plus epoxy and the printed stator mount. Enamel wire is not the limit.

Bell material:
- PA6-CF: HDT 186 °C. ASA: 100 °C. PC: 117 °C (0.45 MPa, Bambu TDS https://store.bblcdn.eu/s8/default/a64af9edb0f64095ad18bc4ad4faf1ec/Bambu_PA6-CF_Technical_Data_Sheet-v2.pdf).
- **PLA and PETG are unacceptable.** ASA is marginal. PA6-CF or PC is OK.

Design rules:
- Press-fits into nylon creep when warm, so add epoxy plus a lip or key.
- Print the stator hub with metal inserts or a heat path.
- Add an NTC per motor and an I²t limit (holding at 15 A continuously is not survivable).

## 2. Joint drivers per axis (36 V system)

**DIY board (CH32V203 + 3× EG2131 + 6× 80 V FET + TJA1051 + MT6701)**
- Parts total **$13.44/board** (LCSC unit prices, C). Main lines:
  - CH32V203C8T6: $0.729 (C3001172).
  - EG2131: $0.147 (C5240691).
  - BSC040N08NS5: $1.098 ×6 (C534333).
  - MT6701CT: $1.154 (C3003196).
  - TJA1051: $0.32 (C32100239).
  - LM5164: $1.78 (C477928).
  - 80 V 100 µF caps: $0.13 (C46550424).
  - Shunts, passives and connectors ≈ $2.0 (E).
- PCB fab: JLCPCB live quote for 5× 85×65 mm, 2-layer. **1 oz = $4.00; 2 oz = $39.00** (+$35) (C, https://cart.jlcpcb.com/quote). DHL DDP estimate shown: $31.23.
- JLCPCB PCBA fees: setup $8.18, stencil $1.53, panel $8.21, extended part $3.07 each, $0.0016/joint, hand solder $3.58 (C, https://jlcpcb.com/help/article/pcb-assembly-price).
- 12 boards as specced (2 oz, 5×6 FETs, per-board LM5164, separate MT6701 order): **≈ ₩406k → ₩33.8k/axis** (E, parts C).
- Lean version: 1 oz with wide pours; CRSS052N08N 85 V FETs at $0.385 (C410924, TO-263, larger footprint, needs layout check) instead of $1.098; one central 12 V buck instead of 12× LM5164; MT6701 on the main board.
  - **≈ ₩233k + ₩12,850 central buck → ₩20.5k/axis** (E).
  - Keeping the 5×6 FETs costs about +₩69k.

**Off-the-shelf drivers (card prices, shipping unknown)**

| Driver | Price / axis | Notes |
|---|---|---|
| MKS XDrive Mini (ODrive 3.6, AS5047P onboard) | **₩47,200** (2K+ sold) | https://ko.aliexpress.com/item/1005006480243178.html. 56 V variants ₩64–72k. |
| ODESC V4.2 single, 24–56 V 70 A, CAN | ₩46,585 | https://ko.aliexpress.com/item/1005007877625176.html. Other sellers ₩61–66k. |
| MKS XDrive dual 56 V | ₩111k regular / 2 = **₩55.5k** | ₩52,112 is a one-time new-user price. https://ko.aliexpress.com/item/1005008983763328.html |
| ODESC 3.6 dual 56 V | ₩144k regular / 2 = ₩72k | https://ko.aliexpress.com/item/1005007734783069.html |
| SimpleFOC Mini (DRV8313) | ₩5,470 | **8–30 V, ~2.5 A class. Useless for a 7.5 kg walker.** https://ko.aliexpress.com/item/1005005137437532.html |

**Verdict: the DIY board is the cheapest viable option per axis.** 12× XDrive Mini ≈ ₩566k, which alone exceeds the remaining budget.

## 3. Whole-robot BOM (12-DOF as specced, hybrid motors)

| Line | As specced | Lean 12-DOF | Basis |
|---|---|---|---|
| 12 stators | 202,284 | 202,284 | U (cart) |
| Rotor parts ×12 (ring, magnets, bearings, shaft, wire, filament, epoxy) | 261,656 | 198,456 | E/C (section 1) |
| 12 joint boards | 406,195 | 246,041 | E (parts and fees C) |
| 8 planetary sets (steel 12T m1 sun ₩1,526–2,720, 3 planet pins/bearings, 61808 output bearing; ring and planets printed) | 38,720 | 38,720 | E. Suns: https://ko.aliexpress.com/item/4000554831396.html (card). POM planets bought would add ~₩48k (E). |
| 4 ball screws SFU/SFS1210 ~200 mm + nut | 80,000 | 80,000 | E (cards from ₩8,569–18,706: https://ko.aliexpress.com/item/33042814898.html, https://ko.aliexpress.com/item/1005003332449687.html) |
| Master MCU | Teensy 4.1 **74,250** (C, devicemart incl. VAT, free shipping https://www.devicemart.co.kr/goods/view?no=14276922) | WeAct STM32G474 (3× FDCAN) **8,100** (card https://ko.aliexpress.com/item/1005006552207317.html) | |
| CAN transceiver modules ×2 (joint boards have TJA1051 onboard) | 2,436 | 2,436 | card https://ko.aliexpress.com/item/1005011827824625.html |
| 2nd Bosch GBA 18V 5Ah + dock adapter | 84,510 | 84,510 | C ₩79,510 incl. shipping https://price.enuri.com/catalog/11439053; adapter E ₩5k |
| 36 V → 19 V DC-DC for Jetson (TPS54560 5 A module) | 12,850 | 12,850 | card https://ko.aliexpress.com/item/1005007555736704.html |
| Filament (2 kg PA6-CF + ~1 kg PETG for jigs) | 40,000 | 40,000 | E (generic PA6-CF ₩12,065/kg card) |
| Carbon tubes | 32,000 | 32,000 | E (cards from ₩1,917, https://ko.aliexpress.com/item/1005012244873224.html) |
| Fasteners, M3 inserts (₩2,513/100, card https://ko.aliexpress.com/item/1005004629314742.html), 8 M5 rod ends (₩1,133, card https://ko.aliexpress.com/item/1005009320517479.html) | 26,577 | 26,577 | E/C |
| Wiring/connectors | 25,000 | 25,000 | E |
| E-stop, brake resistor (15 A fuse already owned) | 10,000 | 10,000 | E |
| **TOTAL** | **≈ ₩1,296,000** | **≈ ₩1,007,000** | vs 700,000: **+596k / +307k** |

Not included: depth camera, CNC knee bearing blocks and nut carrier (print them; JLCCNC list price is ~$14/part plus $31 shipping), KR VAT on the JLC order if not DDP, spares, tools.

### Top 3 cost drivers
1. Motors: stators ₩202k + rotor parts ₩198–262k = **₩400–464k**.
2. Joint electronics: **₩246–406k**.
3. Second battery **₩84.5k** and knee ball screws **~₩80k** (about tied). In the as-specced build the Teensy at ₩74k is close behind.

### Ways to fit 700k (all E, built from the lines above)

| Scenario | Total | vs 700k |
|---|---|---|
| Lean 12-DOF + single 18 V pack (rewind ~200 KV instead of 100 KV, accept ~2× current) + knees on 6010 with the same 1:9 planetary instead of ball screws | ₩861,824 | **+₩162k** (still over) |
| **8-DOF (drop hip roll) + lean boards + single pack + knee ball screws** | ₩716,736 | +₩17k |
| **8-DOF + lean boards + single pack + planetary knees** | **₩656,096** | **−₩44k (fits)** |
| 8-DOF + 2 packs + planetary knees | ₩740,606 | +₩41k |

Assumption for the 8-DOF rows: 8 stators ≈ ₩136k, scaled from the cart.

Notes:
- Using 6010 instead of 8110 at hip pitch saves only ~₩5k per joint (~₩20k total). It is **not worth it**: 6010 + 1:9 gives only ~12–13 N·m peak (fact-check), so a weaker hip for little money. A smaller stator saves even less.
- Other small levers:
  - Korean magnets.
  - Generic filament.
  - Dual-axis boards that share MCU/CAN/regulator: ~₩3–4k per axis (E).
  - JLC cheaper shipping (Global Standard instead of DHL): unverified.
  - The 6010 stator new-user price (₩9,829) is limited to 1 per customer.

## 4. Gaps / unverified
- Most AliExpress lines are search-card prices: cheapest SKU, shipping often unknown. Item pages hit captcha.
- Not verified: the 8110 stator SKU price, steel tube SKU length, magnet pack price, ball screw 200 mm SKU, and WK8110 shipping.
- JLCCNC: the list view showed $14.10/$17.03 for the default aluminium part while the spec dialog showed $46.53 for aluminium qty 1. I used the dialog (steel) prices.
- JLCPCB shipping $31.23 was shown with the default destination; KR not confirmed.
- Thermal numbers are first-order estimates. Measure R and KV per rewound motor.
- No order placed, nothing added to any cart.
