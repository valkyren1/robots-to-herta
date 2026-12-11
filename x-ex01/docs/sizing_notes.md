# ALPHA 1.7m / 40kg 하체 관절 토크·전류 사이징 & FOC v15b 48V 적합성 검토 (2026-11-26)

> 모든 계산값은 **추정치(Estimate)** 이며, 실제 로봇 무게중심/링크 질량/기어 효율/모터 Kt는 실측 전까지 불확실성이 있다.

## 1. 설계 기준 & 인체공학 비율 (1.70 m, 40.0 kg)
- **목표 규격 (2026-11-26 확정):** 신장 $H = 1.70\text{ m}$, 총질량 $M = 40.0\text{ kg}$ (상한 설계 케이스, $BW = 392.4\text{ N}$).
- **분절 길이 (Drillis & Contini 1966 / Winter 2009):**
  - 출처: Winter (2009) Ch.4 / [Rider Height Methodology](https://riderheight.com/methodology), [PSU Open Design Lab](https://www.openlab.psu.edu/proportionality-constants/)
  - 허벅지(Thigh): $0.245 H = 0.4165\text{ m}$ (~417 mm)
  - 정강이(Shank): $0.246 H = 0.4182\text{ m}$ (~418 mm)
  - 몸통(Torso, shoulder–hip): $0.288 H = 0.4896\text{ m}$
- **분절 질량 & 무게중심 (Winter 1990/2009 Table 4.1):**
  - 출처: [UIUC ME481 Winter Table 4.1 PDF](https://courses.grainger.illinois.edu/me481/sp2021/Anthro-Winter.pdf), [Harvard BioNumbers BNID 109721](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=109721)
  - 발(Foot): $0.0145 M = 0.58\text{ kg}$ (한쪽)
  - 정강이(Shank): $0.0465 M = 1.86\text{ kg}$ (한쪽)
  - 허벅지(Thigh): $0.100 M = 4.00\text{ kg}$ (한쪽)
  - 한쪽 다리 전체(Leg): $0.161 M = 6.44\text{ kg}$ (양다리 12.88 kg)
  - 상체(HAT: 머리·팔·몸통): $0.678 M = 27.12\text{ kg}$, 무게중심은 고관절(greater trochanter) 위 약 $0.626 \times L_{\text{torso}} \approx 0.307\text{ m}$
  - 주의: 휴머노이드 로봇은 액추에이터(모터+감속기)가 관절에 집중되고 셸/프레임 구조에 따라 다리 질량 비율이 사람보다 클 수 있음(추정).

## 2. 동작별 필요 관절 토크 (추정치 + 문헌 비교)
### 문헌 기반 인체 관절 모멘트 (Nm/kg)
- **평지 보행 피크 (Level walking):**
  - 무릎 신전(KE): **0.41–0.61 Nm/kg** (Winter 0.61, Reiner 0.50, Nadeau 0.46, Kerrigan 0.41 — [Austin Pub Table 1](https://austinpublishinggroup.com/physical-medicine/fulltext/pmr-v2-id1057.php); [PMC10499118](https://pmc.ncbi.nlm.nih.gov/articles/PMC10499118/) 0.445; 체계적 문헌고찰 [PMC7160724](https://pmc.ncbi.nlm.nih.gov/articles/PMC7160724/) 11개 연구 범위 0.13–0.95 Nm/kg).
  - 고관절(HE/HF): **0.46–0.80 Nm/kg** (Winter 0.60, Reiner 0.80, Nadeau 0.68 — [Austin Pub](https://austinpublishinggroup.com/physical-medicine/fulltext/pmr-v2-id1057.php)).
  - 참고: 휴머노이드는 사람처럼 무릎을 완전히 펴고 뒤꿈치 충격을 흡수하는 대신 약간 굽힌(bent-knee) 보행을 하는 경우가 많아 무릎 연속/피크 토크가 사람보다 약 20–50% 커질 수 있음(추정).
- **계단 오르기 / 스텝업 (Stair ascent / step-up):**
  - 무릎 신전(KE): **0.98–1.19 Nm/kg** (Reiner 1.14, Nadeau 1.00, Novak 1.02, Reeves 1.19 — [Austin Pub](https://austinpublishinggroup.com/physical-medicine/fulltext/pmr-v2-id1057.php); step-up 0.98 — [doi:10.3233/bme-151363](https://doi.org/10.3233/bme-151363); 계단 내려오기 최대 1.35 Nm/kg Reiner, [PMC7160724](https://pmc.ncbi.nlm.nih.gov/articles/PMC7160724/) 최대 1.62 Nm/kg).
  - 고관절(HE): **0.50–0.76 Nm/kg** ([Austin Pub](https://austinpublishinggroup.com/physical-medicine/fulltext/pmr-v2-id1057.php)).
- **스쿼트 / 앉았다 일어서기 (Sit-to-stand, 무릎 ~90°):**
  - 무릎 신전: **0.88–1.14 Nm/kg** (0.88 — [doi:10.3233/bme-151363](https://doi.org/10.3233/bme-151363), 0.898 — [PMC10499118](https://pmc.ncbi.nlm.nih.gov/articles/PMC10499118/), [PMC7160724](https://pmc.ncbi.nlm.nih.gov/articles/PMC7160724/) Table 11 다수 연구 0.90–1.14 Nm/kg, 최대 2.19).
  - 고관절 신전: **0.44–0.78 Nm/kg** ([doi:10.3233/bme-151363](https://doi.org/10.3233/bme-151363), [PMC10499118](https://pmc.ncbi.nlm.nih.gov/articles/PMC10499118/)).

### ALPHA (40 kg) 6개 케이스별 관절 토크 요약 (추정치)
1. **준정적 직립 (양발 지지):**
   - 무릎 5–15° 미세 굽힘: **3–9 Nm** (RL 기본 자세처럼 20–30° 굽히면 **12–19 Nm**), 고관절 피치(기울기 0–5°): **0–4 Nm**.
2. **한 발 지지 + 무릎 굽힘 (Single-leg bent):**
   - 무릎 위 하중 37.56 kg (368.5 N). 대칭 굽힘(30–45°, 레버암 0.108–0.159 m): 무릎 **40–59 Nm**. (정강이를 수직으로 세운 채 30–45° 굽히면 레버암 0.208–0.295 m로 **77–109 Nm**까지 증가). 고관절(스윙다리 들기 + 상체 기울기 5–15°): **13–33 Nm**.
3. **스쿼트 / 일어서기 (무릎 ~90°, 양발 균등 분배):**
   - 문헌(0.88–1.14 Nm/kg) 및 기하학(양발 분담 17.56 kg/다리, 발-무릎 모멘트암 0.18–0.28 m) 기준: 무릎 **35–46 Nm** (빠른 기립/깊은 자세 ~50+ Nm), 고관절 **18–31 Nm**.
4. **평지 보행 피크:**
   - 사람 기준(0.45–0.61 Nm/kg 무릎, 0.50–0.80 Nm/kg 고관절): 무릎 **18–24 Nm** (고부하/굽힌 무릎 보행 시 30–38 Nm), 고관절 **20–32 Nm**.
5. **계단 오르기 / 스텝업:**
   - 무릎 **39–48 Nm** (내려오기 ~54 Nm), 고관절 **20–30 Nm**.
6. **낙하 / 착지 충격 (개략치):**
   - 한쪽 다리에 2–3× BW(785–1177 N)가 30–45° 굽은 무릎(레버 0.108–0.159 m)으로 실릴 경우: 무릎 **85–187 Nm**.

### 동급 실존 휴머노이드 비교
- **Unitree H1** (1.80 m, ~47 kg): 무릎 **360 Nm**, 고관절 **220 Nm**, 발목 59 Nm ([Specs PDF](https://www.xboom.in/wp-content/uploads/2025/02/Robots.pdf), [LinuxGizmos](https://linuxgizmos.com/unitree-g1-and-h1-humanoid-robots-now-available-for-ordering/)).
- **Unitree G1 / G1 EDU** (1.32 m, ~35 kg): 무릎 **90 Nm** (Basic) / **120 Nm** (EDU) ([Dexora](https://dexorarobotics.com/blog/unitree-g1-vs-h1)).
- **Berkeley Humanoid** (0.85 m, 다리만 16 kg / 팔 포함 추정 22 kg, **9:1 유성기어 QDD**): 무릎(10413 액추에이터, Ø123×50 mm) 피크 **81.1 Nm** / 연속 **34.2 Nm**, 고관절(8518) 피크 **62.6 Nm** / 연속 **26.1 Nm** ([arXiv:2407.21781](https://arxiv.org/html/2407.21781v1)).
- **ARTEMIS** (1.40 m, 37 kg): 무릎 피크 **250 Nm** ([ARTEMIS PDF](https://artemis.romela.org/static/pdfs/artemis_final.pdf)).
- **Fourier GR-1** (1.65 m, ~55 kg): 관절 최대 **230 Nm** ([Livium](https://livium.com/compare/digit-v2-vs-gr-1)).

## 3. 모터 토크 및 상전류 환산 (1:9 유성기어, 효율 가정 $\eta = 0.90$)
- **전류 규약 주의 (매우 중요):** 정현파 FOC에서 $K_t = 8.27 / KV\ (\text{Nm/A})$는 **상전류 피크($I_{\text{peak}}$ / $I_q$ peak)** 기준이고, **상전류 실효값($I_{\text{rms}} = I_{\text{peak}}/\sqrt{2}$)** 기준으로는 $K_{t,\text{rms}} = 11.70 / KV$이다 ([EM Design Labs](https://emdesignlabs.com/learn/kv-kt-ke-motor-constants/)). 두 규약을 혼동하면 41% ($\sqrt{2}$배) 오차가 난다.
- **참고 상용 8110 모터 스펙:**
  - SunnySky V8110 KV100: $K_t = 0.0955\text{ Nm/A}$, $R = 0.098\ \Omega$, 정격 61.3 A (드론 프로펠러 공랭 기준, 337 g) ([ClassA Motor](https://classamotor.com/products/motor/sunnysky-v8110-kv100)).
  - SunnySky V8110 KV120: $K_t = 0.0796\text{ Nm/A}$, $R = 0.078\ \Omega$, 정격 78.9 A (336 g) ([ClassA Motor](https://classamotor.com/products/motor/sunnysky-v8110-kv120)).
  - T-Motor U8 II KV100: $R = 170 \pm 5\text{ m}\Omega$, 최대 29.3 A (180 s), 연속 370 W ([ChinaDrone](https://chinadrone.com/products/t-motor-u8-efficiency-multirotor-uav-motor-kv100/)).
  - Eaglepower UA8110: 36N42P, $\phi 81 \times 10\text{ mm}$, 305 g ([Eaglepower](http://www.rc-eaglepower.com/products/show_119.html)).

| 케이스 | 관절 토크 (Nm) | 모터 토크 @1:9, η=0.9 (Nm) | KV60 ($I_{\text{pk}}$ / $I_{\text{rms}}$) | KV100 ($I_{\text{pk}}$ / $I_{\text{rms}}$) | KV120 ($I_{\text{pk}}$ / $I_{\text{rms}}$) |
|---|---:|---:|---:|---:|---:|
| 1. 직립 (5–15° / 20–30° crouch) | 3.1–9.4 / 12.4–18.6 | 0.38–1.16 / 1.53–2.30 | 2.8–8.4 / 11.1–16.7 A pk (2.0–6.0 / 7.9–11.8 A rms) | 4.6–14.0 / 18.5–27.8 A pk (3.3–9.9 / 13.1–19.6 A rms) | 5.6–16.8 / 22.2–33.3 A pk (3.9–11.9 / 15.7–23.6 A rms) |
| 2. 한 발 굽힘 (30–45° 대칭) | 39.7–58.6 | 4.90–7.23 | 35.6–52.5 A pk (25.1–37.1 A rms) | 59.3–87.5 A pk (41.9–61.8 A rms) | 71.1–105.0 A pk (50.3–74.2 A rms) |
| 3. 스쿼트 / 기립 (~90°) | 35.2–45.6 | 4.35–5.63 | 31.5–40.8 A pk (22.3–28.9 A rms) | 52.5–68.1 A pk (37.1–48.1 A rms) | 63.1–81.7 A pk (44.6–57.7 A rms) |
| 4. 평지 보행 피크 (무릎 / 고관절) | 18.0–24.4 / 20.0–32.0 | 2.22–3.01 / 2.47–3.95 | 16.1–21.9 / 17.9–28.7 A pk (11.4–15.4 / 12.7–20.3 A rms) | 26.9–36.4 / 29.9–47.8 A pk (19.0–25.7 / 21.1–33.8 A rms) | 32.2–43.7 / 35.8–57.3 A pk (22.8–30.9 / 25.3–40.5 A rms) |
| 5. 계단 오르기 / 스텝업 (무릎) | 39.2–47.6 | 4.84–5.88 | 35.1–42.6 A pk (24.8–30.1 A rms) | 58.5–71.1 A pk (41.4–50.2 A rms) | 70.2–85.3 A pk (49.6–60.3 A rms) |
| 6. 착지 / 낙하 충격 (개략 2–3×BW) | 85–187 | 10.5–23.1 | 76–168 A pk (54–118 A rms) | 127–279 A pk (90–197 A rms) | 152–335 A pk (108–237 A rms) |

## 4. 속도 검증 (보행 필요 각속도 vs KV60 × 48V / 9)
- 사람 정상 보행 시 무릎 스윙 각속도 피크: **약 300–400°/s (5.2–7.0 rad/s)**, 빠른 보행에서도 **~400–500°/s (7.0–8.7 rad/s)** 수준 ([Musculoskeletal Key](https://musculoskeletalkey.com/biomechanics-2/), [PMC7977329](https://pmc.ncbi.nlm.nih.gov/articles/PMC7977329/)).
- KV60 @ 48 V, 1:9 감속: 무부하 모터 $60 \times 48 = 2880\text{ rpm} = 301.6\text{ rad/s}$ → 관절 무부하 **$33.5\text{ rad/s}$ ($1920^\circ/\text{s}$)**, 13S 방전 42.9 V에서도 $29.9\text{ rad/s}$, 부하 감안(~75%) 시 약 **25 rad/s**.
- 즉 **속도는 보행에 필요한 것보다 3.5~5배 남고, 토크/전류가 크게 모자람**. (참고: Berkeley Humanoid 최대 관절 속도 27.9–40.7 rad/s).

## 5. FOC v15b 48V 보드(추정 한계 18A) 판정 및 개선안
- **v15b 한계 요약 (`/workspace/foc_route/v15b_48v/release/NOTES.md`, `parts.py`):**
  - 이미 4층(외층 2oz, 내층 1oz) 기판이며, 최약 동박 경로는 `GND J6→RS1` **18.0 A** (IPC-2221 $\Delta T=20^\circ\text{C}$ 추정, 실측 아님; RS1 하부 비아 15개 병목). 그 외 `GND J6→Q6` 23.1 A, `SH_A` 23.9 A, `VBUS` 30 A, `PH_x` 44–49 A.
  - FET(`JMSL1006AG-13`): 15 A RMS / 20 kHz / 48 V 기준 상당 손실 추정 **~2.35 W** (전도 1.59 W + 스위칭 0.76 W; 24 V 기준 ~1.96 W). 35 A RMS에서는 전도만 $(35/15)^2 \times 1.59 \approx 8.65\text{ W/상}$(총 ~31 W)으로 과열 위험.
  - **추가 발견 (전류 센싱 포화 한계):** `parts.py` 기준 션트 $2\text{ m}\Omega$(3 W) + 내부 OPA 게인 21, 영점 오프셋 1.7325 V → 감도 **40.95 mV/A**. 따라서 **+38.3 A (실질 ~35–38 A)** 를 넘기면 `ISENSE_A/B`가 3.3 V ADC 레일에 포화되어 FOC 전류 제어 불가.
- **18 A 기준 낼 수 있는 최대 관절 토크 (1:9, $\eta=0.90$):**
  - **KV60:** 18 A RMS (=25.5 A pk) → **28.4 Nm** / 18 A pk → **20.1 Nm**.
  - **KV100:** 18 A RMS → **17.1 Nm** / 18 A pk → **12.1 Nm**.
  - **KV120:** 18 A RMS → **14.2 Nm** / 18 A pk → **10.0 Nm**.
- **판정:**
  - **KV100 / KV120 + 8110 + 1:9:** **불가 (Not enough)**. 서 있는 것조차 굽힌 자세면 간신히/부족하고, 평지 보행부터 18 A 초과. 8110 모터 자체도 밀폐/저풍량 로봇 관절에서는 10–15 A 연속이 열 한계.
  - **KV60 (10100 등) + 1:9:** **직립/느린 평지 보행만 간신히(Marginal), 한 발 지지·스쿼트·계단·착지는 부족(Not enough)**. 보드(18 A & ~38 A 센싱 포화)를 넘김.
- **대안 & 트레이드오프:**
  1. **기어비 상향 (가장 효과적):** 48 V + KV60은 속도가 33.5 rad/s로 과잉. 감속비를 **18:1 ~ 25:1** (2단 유성, 벨트+유성, 사이클로이드 등)으로 올리면 18 A RMS에서 **57–79 Nm** (무부하 속도 13.4–18.6 rad/s로 보행 충분). 단점: 백드라이버빌리티(역구동성) 저하, 반사 관성 $N^2$ 배 증가(9²=81 → 20²=400), 기구 부피/무게/가격 증가.
  2. **보드 고전류화 (v16급 재설계):** v15b는 이미 외층 2oz라 내층 2oz + RS1 비아 보강 + 션트 저항 $1\text{ m}\Omega$(또는 병렬) + FET 병렬(상당 2개) + 히트싱크가 필요. 다만 50–80 A가 되면 **배선/배터리/커넥터/10100 모터 자체 동손($I^2R$)** 도 같이 커져 감속비 상향보다 효율이 나쁨.
  3. **KV 추가 하향 (예: KV30–40):** 토크 상수는 커지지만 같은 구리 슬롯에 더 많은 턴수를 감아야 해서 상저항 $R \propto N^2$ 증가 → $K_m = K_t/\sqrt{R}$ 불변이므로 모터 발열은 안 줄고 보드 전류만 줄어듦. 단, 48 V에서 무부하 속도도 같이 감소 (KV35 @ 1:9 → 19.5 rad/s).
  4. **관절당 듀얼 모터 / 병렬 구동:** 토크 2배 + 열 분산 가능하나 무게·원가·기구 복잡도·보드 수 2배.
  5. **목표 스펙 재조정:** 1.7 m / 40 kg 대신 기존 1 m / 12–15 kg 단계부터 검증하면 토크 요구가 약 1/3~1/4로 줄어(예: 보행 6–9 Nm, 스쿼트 13–17 Nm) **10100 KV60 + 1:9 + v15b로도 실증 가능**(단, 착지 충격 여유는 여전히 작음).
