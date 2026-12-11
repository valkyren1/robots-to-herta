import math

H = 1.70  # m
M = 40.0  # kg
g = 9.81  # m/s^2
BW = M * g  # 392.4 N

# 1. Anthropometric ratios
# Lengths: Drillis & Contini (1966) via Winter (2009)
L_thigh = 0.245 * H   # 0.4165 m
L_shank = 0.246 * H   # 0.4182 m
L_torso = 0.288 * H   # 0.4896 m (shoulder to hip)
L_head  = 0.130 * H   # 0.2210 m

# Masses & COM: Winter (1990/2009) Table 4.1
m_foot  = 0.0145 * M  # 0.58 kg
m_shank = 0.0465 * M  # 1.86 kg
m_thigh = 0.1000 * M  # 4.00 kg
m_leg   = 0.1610 * M  # 6.44 kg
m_HAT   = 0.6780 * M  # 27.12 kg
com_HAT_above_hip = 0.626 * L_torso  # 0.3065 m

# Mass carried above each joint
m_above_knee_double = 0.5 * (M - 2*(m_foot + m_shank))  # 17.56 kg per leg
m_above_hip_double  = 0.5 * m_HAT                       # 13.56 kg per leg
m_above_knee_single = M - (m_foot + m_shank)            # 37.56 kg
m_above_hip_single  = M - m_leg                         # 33.56 kg (HAT + swing leg)

print("=== Anthropometry (1.70 m, 40 kg) ===")
print(f"L_thigh={L_thigh:.4f} m, L_shank={L_shank:.4f} m, L_torso={L_torso:.4f} m")
print(f"m_foot={m_foot:.2f} kg, m_shank={m_shank:.2f} kg, m_thigh={m_thigh:.2f} kg, m_leg={m_leg:.2f} kg, m_HAT={m_HAT:.2f} kg")
print(f"Load above knee: double={m_above_knee_double:.2f} kg ({m_above_knee_double*g:.1f} N), single={m_above_knee_single:.2f} kg ({m_above_knee_single*g:.1f} N)")
print(f"Load above hip:  double={m_above_hip_double:.2f} kg ({m_above_hip_double*g:.1f} N), single={m_above_hip_single:.2f} kg ({m_above_hip_single*g:.1f} N)")

# 2. Joint torque cases (Nm at joint output)
# Case 1: Quasi-static standing
# Near-straight (5-15 deg knee bend -> symmetric tilt 2.5-7.5 deg -> moment arm 0.018-0.054 m)
# Default RL crouch (20-30 deg knee bend -> symmetric tilt 10-15 deg -> moment arm 0.072-0.108 m)
T_k_stand_near = (m_above_knee_double * g * L_thigh * math.sin(math.radians(2.5)),
                  m_above_knee_double * g * L_thigh * math.sin(math.radians(7.5)))
T_k_stand_crouch = (m_above_knee_double * g * L_thigh * math.sin(math.radians(10.0)),
                    m_above_knee_double * g * L_thigh * math.sin(math.radians(15.0)))
# Hip pitch for 0-5 deg torso pitch lean:
T_h_stand = (0.0, m_above_hip_double * g * com_HAT_above_hip * math.sin(math.radians(5.0)))

# Case 2: Single-leg support with bent knee (30 deg to 45 deg knee flexion, symmetric COM over ankle -> tilt 15 to 22.5 deg; vs vertical shank -> 30 to 45 deg)
T_k_single_sym = (m_above_knee_single * g * L_thigh * math.sin(math.radians(15.0)),
                  m_above_knee_single * g * L_thigh * math.sin(math.radians(22.5)))
T_k_single_vshank = (m_above_knee_single * g * L_thigh * math.sin(math.radians(30.0)),
                     m_above_knee_single * g * L_thigh * math.sin(math.radians(45.0)))
# Hip pitch during single-leg support: swing leg held forward/back (COM ~0.447*0.835=0.373m, say 15-30 deg -> ~10-20 Nm) + torso pitch 5-15 deg (~7-21 Nm)
T_h_single = (m_leg * g * 0.373 * math.sin(math.radians(15)) + m_HAT * g * com_HAT_above_hip * math.sin(math.radians(5)),
              m_leg * g * 0.373 * math.sin(math.radians(30)) + m_HAT * g * com_HAT_above_hip * math.sin(math.radians(15)))

# Case 3: Squat / sit-to-stand (~90 deg knee)
# Literature: 0.88 - 1.14 Nm/kg knee (PMC7160724 / PMC10499118 / bme-151363), hip 0.44 - 0.78 Nm/kg
T_k_sts_lit = (0.88 * M, 1.14 * M)
T_h_sts_lit = (0.44 * M, 0.78 * M)
# Geometric check: balanced 90 deg squat with COM-to-knee horizontal lever 0.18-0.25 m (both legs), or 0.30m upright-torso
T_k_sts_geom = (m_above_knee_double * g * 0.18, m_above_knee_double * g * 0.28)

# Case 4: Walking peak
# Literature: knee 0.41 - 0.61 Nm/kg (Winter 0.61, Reiner 0.50, Nadeau 0.46, PMC10499118 0.445; upper range 0.95)
# Hip: 0.46 - 0.80 Nm/kg (Winter 0.60, Reiner 0.80, Nadeau 0.68)
T_k_walk = (0.45 * M, 0.61 * M)
T_k_walk_hi = 0.95 * M
T_h_walk = (0.50 * M, 0.80 * M)

# Case 5: Stair ascent / step-up
# Literature: knee 0.98 - 1.19 Nm/kg (ascent; descent up to 1.35-1.62 Nm/kg); hip 0.50 - 0.76 Nm/kg (PGO up to 1.22)
T_k_stair_asc = (0.98 * M, 1.19 * M)
T_k_stair_desc = 1.35 * M
T_h_stair = (0.50 * M, 0.76 * M)

# Case 6: Fall / landing impulse (rough)
# Drop h = 0.10-0.15m stopped over dz = 0.05-0.08m -> ~2.25x to 4x BW total -> per leg 1.5x to 3x BW (single-leg stumble/uneven landing)
# With knee bent 30-45 deg symmetric (lever 0.108 - 0.159 m):
T_k_imp_2bw = (2.0 * BW * 0.108, 2.0 * BW * 0.159)
T_k_imp_3bw = (3.0 * BW * 0.108, 3.0 * BW * 0.159)

print("\n=== Joint Torques (Nm) ===")
print(f"1. Standing (5-15 deg): Knee {T_k_stand_near[0]:.1f}-{T_k_stand_near[1]:.1f} Nm; (20-30 deg RL crouch): {T_k_stand_crouch[0]:.1f}-{T_k_stand_crouch[1]:.1f} Nm; Hip (0-5 deg): {T_h_stand[0]:.1f}-{T_h_stand[1]:.1f} Nm")
print(f"2. Single-leg bent (30-45 deg sym): Knee {T_k_single_sym[0]:.1f}-{T_k_single_sym[1]:.1f} Nm (v-shank up to {T_k_single_vshank[0]:.1f}-{T_k_single_vshank[1]:.1f} Nm); Hip {T_h_single[0]:.1f}-{T_h_single[1]:.1f} Nm")
print(f"3. Squat/STS (~90 deg): Knee {T_k_sts_lit[0]:.1f}-{T_k_sts_lit[1]:.1f} Nm (geom {T_k_sts_geom[0]:.1f}-{T_k_sts_geom[1]:.1f} Nm); Hip {T_h_sts_lit[0]:.1f}-{T_h_sts_lit[1]:.1f} Nm")
print(f"4. Walking peak: Knee {T_k_walk[0]:.1f}-{T_k_walk[1]:.1f} Nm (hi study {T_k_walk_hi:.1f} Nm); Hip {T_h_walk[0]:.1f}-{T_h_walk[1]:.1f} Nm")
print(f"5. Stair / Step-up: Knee ascent {T_k_stair_asc[0]:.1f}-{T_k_stair_asc[1]:.1f} Nm (descent ~{T_k_stair_desc:.1f} Nm); Hip {T_h_stair[0]:.1f}-{T_h_stair[1]:.1f} Nm")
print(f"6. Landing/fall impulse (rough, 2-3x BW on 1 leg, d=0.108-0.159m): Knee {T_k_imp_2bw[0]:.0f}-{T_k_imp_3bw[1]:.0f} Nm")

# 3 & 4. Motor torque and phase current conversion
N = 9.0
eta = 0.90  # assumption

def motor_and_current(T_joint, kv):
    T_motor = T_joint / (N * eta)
    Kt_peak = 8.27 / kv      # Nm / A_peak_phase
    Kt_rms  = 11.70 / kv     # Nm / A_rms_phase (= 8.27 * sqrt(2) / kv)
    I_peak  = T_motor / Kt_peak
    I_rms   = T_motor / Kt_rms
    return T_motor, I_peak, I_rms

print("\n=== Current Table (1:9 gear, eta=0.90) ===")
cases = [
    ("Standing (5-15 deg)", 3.1, 9.4),
    ("Standing crouch (20-30 deg)", 12.4, 18.6),
    ("Single-leg bent (30-45 deg sym)", 39.7, 58.6),
    ("Squat / STS (90 deg)", 35.2, 45.6),
    ("Walking peak (typical)", 18.0, 24.4),
    ("Walking peak (hip / bent-knee)", 20.0, 32.0),
    ("Stair ascent", 39.2, 47.6),
    ("Landing impulse (2-3x BW 1-leg)", 85.0, 187.0),
]
for kv in [60, 100, 120]:
    print(f"\n--- KV = {kv} (Kt_peak={8.27/kv:.4f} Nm/A_pk, Kt_rms={11.70/kv:.4f} Nm/A_rms) ---")
    for name, tmin, tmax in cases:
        tm1, ip1, ir1 = motor_and_current(tmin, kv)
        tm2, ip2, ir2 = motor_and_current(tmax, kv)
        print(f"  {name:34s}: T_j={tmin:5.1f}-{tmax:5.1f} Nm -> T_m={tm1:5.2f}-{tm2:5.2f} Nm | I_pk={ip1:5.1f}-{ip2:5.1f} A | I_rms={ir1:5.1f}-{ir2:5.1f} A")

# 5. Speed check
V_bus_nom = 48.0
V_bus_min = 42.9  # 13S * 3.3V discharged
V_bus_svm_phase_peak = V_bus_nom / math.sqrt(3)  # SVPWM max fundamental phase peak ~27.7V, line-line rms ~33.9V

print("\n=== Speed Check (1:9 gear) ===")
for kv in [60, 100, 120]:
    rpm_nl_48 = kv * V_bus_nom
    rad_s_motor_48 = rpm_nl_48 * 2 * math.pi / 60
    rad_s_joint_48 = rad_s_motor_48 / N
    deg_s_joint_48 = math.degrees(rad_s_joint_48)
    rad_s_joint_42_9 = (kv * V_bus_min * 2 * math.pi / 60) / N
    # Usable under load (~75-80% no-load speed accounting for IR drop and voltage margin)
    rad_s_usable_48 = 0.75 * rad_s_joint_48
    print(f"  KV={kv:3d}: 48V no-load motor={rpm_nl_48:5.0f} rpm ({rad_s_motor_48:5.1f} rad/s), joint={rad_s_joint_48:5.1f} rad/s ({deg_s_joint_48:4.0f} deg/s); ~75% loaded={rad_s_usable_48:4.1f} rad/s; 42.9V NL={rad_s_joint_42_9:4.1f} rad/s")

# What joint torque corresponds to 18A peak vs 18A rms on v15b?
print("\n=== Board 18A Limit -> Max Joint Torque (1:9, eta=0.90) ===")
for kv in [60, 100, 120]:
    T_j_at_18Apk = 18.0 * (8.27/kv) * N * eta
    T_j_at_18Arms = 18.0 * (11.70/kv) * N * eta
    print(f"  KV={kv:3d}: @18A_pk -> {T_j_at_18Apk:.1f} Nm | @18A_rms (25.5A_pk) -> {T_j_at_18Arms:.1f} Nm")

# What gear ratio is needed to hit 60 Nm / 80 Nm / 120 Nm at 18A_rms or 18A_pk with KV60?
print("\n=== Gear ratio check for KV60 at 18A ===")
for T_target in [45, 60, 80, 100, 120]:
    N_req_pk = T_target / (18.0 * (8.27/60) * eta)
    N_req_rms = T_target / (18.0 * (11.70/60) * eta)
    w_nl = (60 * 48 * 2 * math.pi / 60) / N_req_rms
    print(f"  Target {T_target:3d} Nm @ KV60: N_req(18A_pk)={N_req_pk:4.1f}:1, N_req(18A_rms)={N_req_rms:4.1f}:1 (NL speed @N_rms = {w_nl:.1f} rad/s)")
