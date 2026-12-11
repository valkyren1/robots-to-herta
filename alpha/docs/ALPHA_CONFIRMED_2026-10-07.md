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

- 자석 구매 링크 (10×5×2 N52, 200개 옵션 약 25,000원, 기본 표시는 20pcs): https://ko.aliexpress.com/item/1005013031522968.html

- 행성기어 품번 (JLCMC S45C 흑착색, 모듈 1, 42T, 폭 10, A타입, 구멍 16 mm): CCLD-C2E1-CF-1.0-42-B10-A-P16 / 10개 구매 (개당 $2.12, 배송비 약 $10.10)

- 6010: 판매 페이지 사진에서 이빨 24개 확인(실물 재확인 필요) → 24슬롯 가정, 자석 28개, 18턴 2×0.49 mm, 와이 결선, 백아이언 링 ID 약 67.5 mm. 다리당 2개, 2~3개 구매.
- 무릎: 6010 + 벨트 1:1 + 볼스크류 1210 + 푸시로드 (knee_v1_concept.png)

## 모터/액추에이터 구조 확정 (2026-10-08)
- 아웃러너: 스테이터를 하우징 중심 기둥에 고정, 컵형 로터(탄소강 CNC 링 + 자석 + PA6-CF 허브)가 바깥에서 회전
- 썬기어+짧은 축+플랜지 일체형 CNC(S45C) 1개, 플랜지를 M3 볼트 3~4개(볼트 원 지름 20 mm 이상, 황동 인서트, 센터링 보스)로 로터 뚜껑에 고정
- 유성기어는 로터 뚜껑 쪽 바로 앞에 배치(축이 스테이터를 관통하지 않음)
- 링기어 96T는 하우징에 고정(하우징과 일체 출력 가능), 행성기어 3개의 핀이 출력 캐리어를 돌림, 캐리어는 큰 베어링 위에서 회전. 감속비 1 + 96/12 = 9
- 재료: 기본 PA6-CF. 열 테스트 후 문제가 생긴 부품만 JLC(PA12-CF/알루미늄 CNC 등)로 견적
- 열 관리: 권선에 NTC 10k, 70도에서 전류 감소, 80도에서 차단. 팬 바람은 보드 → 스테이터 → 로터 통풍구 순서로 통과
- 무릎: 6010 + 벨트 1:1 + 볼스크류 1210 + 푸시로드
- 서포트: PA6-CF 본체 + ASA 인터페이스(듀얼 노즐), 출력은 외부 스풀로

## 축/베어링 확정 (2026-10-09)
- 썬기어 일체 축은 중심 기둥 안 688 베어링 2개로 지지(간격 벌려 컵 로터 기울어짐 방지). 자석-스테이터 갭 약 0.5 mm.
- 자석 흡인력 때문에 축방향 고정 필수: C클립 또는 숄더.
- 봇이 8110 플레이스홀더 STEP을 만들지 않음. Fusion에서 직접 CAD, 막히면 스크린샷으로 클릭 가이드.
- 단면 개념도: `/workspace/alpha/actuator_section_concept.png` (로컬 작업 폴더에도 저장됨).

## Rotor v1 확정 (2026-10-10)
- 백아이언: 이음매 없는 탄소강 CNC 링만 (두께 2–3 mm). 컵·뚜껑은 PA6-CF 출력.
- 자석: 42개, 2 mm 두께 × 10 mm 높이, 링 안쪽에 얇은 에폭시로 직접 부착 (플라스틱이 자석·강 사이에 끼면 안 됨).
- 에어갭 v1: 0.5–0.75 mm → 링 ID ≈ Ø86 (갭 0.5) ~ Ø86.5 (갭 0.75). 예전 87–89 mm는 폐기.
- JLC 견적: 스테이터 OD를 캘리퍼로 잰 뒤에 확정. 그때까지 CAD는 플레이스홀더(Ø81)로 진행.

## Shaft C-ring CAD dims (2026-10-11)
- See `shaft_c_ring_8mm.md`: EQDA C nom.8 → groove d2 **7.6** (0/-0.06), width m **0.9**, land n≥**0.6**, ring t **0.8**, d3 **7.4**. Source JLCMC EQDA / JIS B 2804-2001.
