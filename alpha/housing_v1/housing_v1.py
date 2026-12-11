"""ALPHA 8110 + 1:9 planetary common-module HOUSING v1 (CadQuery, parametric)

Frame: Z-up, Z = motor axis. Z values == Y values of actuator8110_v7_assembly.step
(v7 parts are rotated +90deg about X on import). Stator wire kidney slot is at +X.
Run:  python housing_v1.py (with CadQuery installed)   (from this folder)
Parts exported (print orientation = as modelled unless noted):
  housing_lower_v1   : floor + motor-chamber can + joint/bracket flange  (print floor-down)
  housing_upper_v1   : 96T ring gear + 61812 seat                         (print flange-down)
  housing_partition_v1 / housing_clampring_v1 / housing_boardcover_v1 : small extra parts
"""
import math, os, sys
import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
ALPHA = os.path.dirname(HERE)

# ------------------------------------------------------------------ PARAMETERS
# --- measured from v7 STEP (do not change unless v7 changes)
ROTOR_R      = 48.0    # rotor_v6b_hub_cap OD96 (measured). NOTE: not 91 - ring Ø91 sits inside the PA6-CF cup
ROTOR_ZMIN   = -0.5    # rotor/ring bottom
ROTOR_ZTOP   = 23.0    # rotor lid top (r16..48)
COUPL_ZTOP   = 28.3    # coupling flange top / sun base (r<=16)
SUN_TIP_R    = 6.99    # sun 12T m1 tip
SUN_Z        = (28.3, 46.3)
SETSCREW_Z   = 34.3    # sun set screw (6 above flange)
MOUNT_FLANGE_R = 35.0  # mount_v7 flange OD70, z 1..3
MOUNT_BOT_Z  = 1.0     # mount underside (puck + flange)
MOUNT_BOSS_R = 11.0    # mount bearing boss Ø22, z -4..1  -> used as centering spigot
STATOR_R, STATOR_Z0 = 40.5, 3.0
KIDNEY = dict(R=31.5, W=4.0, A=24.0, ang=0.0)  # same as mount v7
PCB_INS_PCD, PCB_INS_ANG = 40.0, 45.0          # mount v7 existing Ø4 holes
MAG_ZMIN = -15.75

# --- gears
M = 1.0; Z_SUN, Z_PL, Z_RING = 12, 42, 96
PRESSURE = 20.0
CD = (Z_SUN + Z_PL) * M / 2                    # 27 planet PCD radius
RING_BACKLASH = 0.25   # [ASSUMPTION] extra tooth-space width at pitch circle (≈0.125/flank thinning)
RING_TIP_EXTRA = 0.20  # [ASSUMPTION] ring tip radius +0.2 (printed tip clearance)
RING_ROOT_EXTRA = 0.20 # ring root radius +0.2
PLANET_Z = (36.2, 46.2)  # B10, above set screw hole (34.3±1.65)
RING_Z   = (35.2, 47.2)  # face 12 (1 mm each side)

# --- housing
R_OUT     = 53.5   # can OD107 (lower wall 4.0, ring wall 4.05; spec target ~110)
R_IN_LOW  = 49.5   # lower can ID99 (rotor OD96 + 1.5 radial)
FLOOR_Z   = (-4.5, MOUNT_BOT_Z)   # floor under mount
FLOOR_STEP_R = 35.5               # beyond: floor dropped (end-turn room + rotor bottom clearance)
FLOOR_STEP_TOP = -1.5             # 1.0 axial gap under rotor
SPIGOT_CLR = 0.10                 # radial, boss Ø22 -> hole Ø22.2 (concentric <0.3)
JOINT_Z   = 31.8                  # lower/upper can joint plane
PART_Z    = (29.8, 32.8)          # partition plate (2 mm in lower cbore, 1 mm in upper cbore)
PART_R    = 51.4; CBORE_R = 51.5
LABY_GAP  = 0.30                  # partition bore vs sun tip
FLANGE_R  = 63.0                  # upper-can flange OD126 = standard leg-bracket flange
LFL_T, UFL_T = 6.0, 4.0            # lower lug height, upper flange thickness
LUG = dict(r=(52.0, 62.5), w=10.0)  # lower-can joint lugs (45° chamfer underneath, no supports)
# can joint seal: RTV land (2 mm rim r51.5..53.5 + partition faces). No room for O-ring at OD107 -> v2 item
JOINT_BOLT = dict(n=8, r=58.5, a0=22.5)   # M3 can-to-can (upper flange -> lower lugs, inserts)
BRKT_BOLT  = dict(n=8, r=58.5, a0=0.0)    # M4 through + nut, leg-bracket pattern PCD117 (45° indexing)
M3_INSERT_D, M3_INSERT_L = 4.2, 5.5       # [UNVERIFIED] heat-set hole for test coupons
M4_INSERT_D, M4_INSERT_L = 5.6, 8.0       # [UNVERIFIED]
M3_CLR, M4_CLR = 3.4, 4.5
MOUNT_BOLT = dict(n=4, r=23.0, a0=0.0)    # [ASSUMPTION] floor -> mount_v7 puck, M3 x4 PCD46 (mount needs 4 new holes)
CB_D, CB_H = 6.5, 3.0                     # M3 SHCS counterbore (from underside)
STANDOFF_HOLE_D = 7.5                     # clearance for M3 hex brass standoffs (mount-side, existing)
VENT_FLAT = dict(d=52.5, z=(3.0, 20.0), angs=(90, 270))  # flat zones for future louvres (motor chamber only)
# upper can
SEAT_D   = 78.0    # 61812 seat (print test rings 77.8/78.0/78.2 first)
SEAT_H   = 10.0
SEAT_SHOULDER_R = 36.5
UP_OUT_CONE = (49.0, 45.0)  # outer r55 up to z49, then 45° to r46
CLAMP = dict(ri=37.6, ro=45.0, t=3.0, n=6, r=42.0)
STOP_PADS = dict(n=4, a0=45.0, r=(49.0, 57.0), w=12.0, ztop=60.0)  # bolt-on hard-stop locations (2x M3 each)
# board cover
COVER_Z = (-29.6, FLOOR_Z[0]); COVER_BOT_T = 2.0
COVER_R = (37.5, 40.0)   # cup around Ø72 board; fixed by M3x6 into M-F standoffs (7 mm) below PCB on PCD40 45°
CABLE_EXIT = dict(ang=180.0, w=14.0, h=8.0)  # [ASSUMPTION] CAN+power exit notch
# PCB envelope [ASSUMPTION: bottom-side parts <= 6 mm, top-side <= 1.6 mm]
PCB = dict(r=36.0, ztop=-19.0, t=1.6, bot=6.0, top=1.6)

# ------------------------------------------------------------------ helpers
def cyl(r, z0, z1, ri=0.0):
    w = cq.Workplane().circle(r)
    if ri: w = w.circle(ri)
    return w.extrude(z1 - z0).translate((0, 0, z0))

def polar(n, r, a0):
    return [(r*math.cos(math.radians(a0+360*i/n)), r*math.sin(math.radians(a0+360*i/n))) for i in range(n)]

def holes(body, pts, d, z0, z1):
    for x, y in pts:
        body = body.cut(cq.Workplane().circle(d/2).extrude(z1-z0).translate((x, y, z0)))
    return body

def revolve(pts):
    return cq.Workplane("XZ").polyline(pts).close().revolve(360, (0, 0, 0), (0, 1, 0))

def kidney(z0, z1, R=KIDNEY['R'], W=KIDNEY['W'], A=KIDNEY['A'], ang=KIDNEY['ang']):
    h = z1 - z0
    sec = cq.Workplane().circle(R+W/2).circle(R-W/2).extrude(h)
    wedge = cq.Workplane().polyline([(0, 0), (80*math.cos(math.radians(-A/2)), 80*math.sin(math.radians(-A/2))),
                                     (80*math.cos(math.radians(A/2)), 80*math.sin(math.radians(A/2)))]).close().extrude(h)
    k = sec.intersect(wedge)
    for a in (-A/2, A/2):
        k = k.union(cq.Workplane().circle(W/2).extrude(h).translate((R*math.cos(math.radians(a)), R*math.sin(math.radians(a)), 0)))
    return k.rotate((0, 0, 0), (0, 0, 1), ang).translate((0, 0, z0))

def inv(a): return math.tan(a) - a

def gear_pts(z, m, ra, rf, half_pitch_thick, N=10):
    """external involute outline; half_pitch_thick = half tooth thickness at pitch circle (mm)"""
    pa = math.radians(PRESSURE); rp = m*z/2; rb = rp*math.cos(pa)
    ht = half_pitch_thick/rp
    r0 = max(rb, rf)
    def th(r): return ht + inv(pa) - inv(math.acos(min(1.0, rb/r)))
    pts = []
    for k in range(z):
        c = 2*math.pi*k/z
        rot = lambda r, a: (r*math.cos(a+c), r*math.sin(a+c))
        t0 = th(r0)
        pts.append(rot(rf, -t0))
        for i in range(N+1):
            r = r0 + (ra-r0)*i/N; pts.append(rot(r, -th(r)))
        for i in range(N, -1, -1):
            r = r0 + (ra-r0)*i/N; pts.append(rot(r, th(r)))
        pts.append(rot(rf, t0))
    out = [pts[0]]
    for p in pts[1:]:
        if math.dist(p, out[-1]) > 1e-4: out.append(p)
    if math.dist(out[0], out[-1]) < 1e-4: out.pop()
    return out

def ring_cutter(z0, z1):
    rp = M*Z_RING/2
    ra = rp + 1.25*M + RING_ROOT_EXTRA          # cutter tip = ring root
    rf = rp - M + RING_TIP_EXTRA - 0.6          # below ring tip (bore)
    half = (math.pi*M/2 + RING_BACKLASH)/2      # tooth SPACE of ring = cutter tooth
    return cq.Workplane().polyline(gear_pts(Z_RING, M, ra, rf, half)).close().extrude(z1-z0).translate((0, 0, z0))

def planet(z0, z1, phase_deg=0.0):
    rp = M*Z_PL/2
    g = cq.Workplane().polyline(gear_pts(Z_PL, M, rp+M, rp-1.25*M, math.pi*M/4)).close().extrude(z1-z0)
    return g.cut(cyl(8.0, 0, z1-z0)).rotate((0, 0, 0), (0, 0, 1), phase_deg).translate((0, 0, z0))

RING_TIP_R  = M*Z_RING/2 - M + RING_TIP_EXTRA     # 47.2
RING_ROOT_R = M*Z_RING/2 + 1.25*M + RING_ROOT_EXTRA  # 49.45

# ------------------------------------------------------------------ LOWER CAN
def build_lower():
    zb, zt = FLOOR_Z
    prof = [(MOUNT_BOSS_R+SPIGOT_CLR, zb), (R_OUT, zb), (R_OUT, JOINT_Z), (CBORE_R, JOINT_Z), (CBORE_R, PART_Z[0]),
            (R_IN_LOW, PART_Z[0]), (R_IN_LOW, FLOOR_STEP_TOP), (FLOOR_STEP_R, FLOOR_STEP_TOP),
            (FLOOR_STEP_R, zt), (MOUNT_BOSS_R+SPIGOT_CLR, zt)]
    b = revolve(prof)
    b = b.cut(revolve([(R_OUT-0.6, zb), (R_OUT+1, zb), (R_OUT+1, zb+1.6)]))   # bed edge chamfer
    # joint lugs with 45° underside
    r0, r1 = LUG['r']; h = LFL_T; d = r1 - R_OUT
    lugprof = cq.Workplane("XZ").polyline([(r0, JOINT_Z), (r1, JOINT_Z), (r1, JOINT_Z-h), (R_OUT, JOINT_Z-h-d), (r0, JOINT_Z-h-d)]).close()
    lug = lugprof.extrude(LUG['w']/2, both=True)
    for i in range(JOINT_BOLT['n']):
        b = b.union(lug.rotate((0, 0, 0), (0, 0, 1), JOINT_BOLT['a0']+360*i/JOINT_BOLT['n']))
    b = b.cut(cyl(R_IN_LOW, FLOOR_STEP_TOP, PART_Z[0]))   # keep bore clean after lug union
    b = b.cut(cyl(CBORE_R, PART_Z[0], JOINT_Z+1))
    b = b.cut(kidney(zb-1, zt+1))
    b = holes(b, polar(4, PCB_INS_PCD/2, PCB_INS_ANG), STANDOFF_HOLE_D, zb-1, zt+1)
    mp = polar(MOUNT_BOLT['n'], MOUNT_BOLT['r'], MOUNT_BOLT['a0'])
    b = holes(b, mp, M3_CLR, zb-1, zt+1)
    b = holes(b, mp, CB_D, zb-1, zb+CB_H)
    b = holes(b, polar(JOINT_BOLT['n'], JOINT_BOLT['r'], JOINT_BOLT['a0']), M3_INSERT_D, JOINT_Z-M3_INSERT_L-0.5, JOINT_Z+1)
    for a in VENT_FLAT['angs']:
        z0, z1 = VENT_FLAT['z']
        cutter = cq.Workplane().box(20, 60, z1-z0).translate((VENT_FLAT['d']+10, 0, (z0+z1)/2))
        b = b.cut(cutter.rotate((0, 0, 0), (0, 0, 1), a))
    return b

# ------------------------------------------------------------------ UPPER CAN
def build_upper():
    z0 = JOINT_Z; zt = RING_Z[1] + (RING_TIP_R - SEAT_SHOULDER_R) + SEAT_H   # top face
    zsh = zt - SEAT_H
    oc_z, oc_r = UP_OUT_CONE
    oc_z1 = oc_z + (R_OUT - oc_r)
    prof = [(CBORE_R, z0), (FLANGE_R, z0), (FLANGE_R, z0+UFL_T), (R_OUT, z0+UFL_T), (R_OUT, oc_z),
            (oc_r, oc_z1), (oc_r, zt), (SEAT_D/2, zt), (SEAT_D/2, zsh), (SEAT_SHOULDER_R, zsh),
            (RING_TIP_R, RING_Z[1]), (RING_TIP_R, RING_Z[0]), (R_IN_LOW+0.1, RING_Z[0]),
            (R_IN_LOW+0.1, PART_Z[1]), (CBORE_R, PART_Z[1])]
    b = revolve(prof)
    b = b.cut(revolve([(FLANGE_R-0.6, z0), (FLANGE_R+1, z0), (FLANGE_R+1, z0+1.6)]))
    b = b.cut(ring_cutter(RING_Z[0]-0.01, RING_Z[1]+0.01))
    # hard-stop pads (ribs up from the flange), bolt-on stop blocks attach with 2x M3 inserts
    r0, r1 = STOP_PADS['r']
    for i in range(STOP_PADS['n']):
        a = STOP_PADS['a0'] + 360*i/STOP_PADS['n']
        pad = cq.Workplane().box(r1-r0, STOP_PADS['w'], STOP_PADS['ztop']-(z0+UFL_T)).translate(((r0+r1)/2, 0, (STOP_PADS['ztop']+z0+UFL_T)/2))
        pad = pad.cut(cyl(SEAT_D/2+1, 0, 200))
        for dy in (-3.0, 3.0):
            pad = pad.cut(cq.Workplane().circle(M3_INSERT_D/2).extrude(M3_INSERT_L+0.5).translate(((r0+r1)/2+1.5, dy, STOP_PADS['ztop']-M3_INSERT_L-0.5)))
        b = b.union(pad.rotate((0, 0, 0), (0, 0, 1), a))
    # joint bolt clearance + counterbore, bracket clearance
    jp = polar(JOINT_BOLT['n'], JOINT_BOLT['r'], JOINT_BOLT['a0'])
    b = holes(b, jp, M3_CLR, z0-1, z0+UFL_T+1)
    b = holes(b, jp, CB_D, z0+UFL_T-2.0, z0+UFL_T+30)   # 2 mm counterbore for SHCS head clearance from wall/rib
    b = holes(b, polar(BRKT_BOLT['n'], BRKT_BOLT['r'], BRKT_BOLT['a0']), M4_CLR, z0-1, z0+UFL_T+1)
    # clamp ring inserts on top face
    b = holes(b, polar(CLAMP['n'], CLAMP['r'], 0), M3_INSERT_D, zt-M3_INSERT_L-0.5, zt+1)
    return b, zt

def build_partition():
    p = cyl(PART_R, PART_Z[0], PART_Z[1], SUN_TIP_R+LABY_GAP)
    p = p.cut(cyl(13.3, PART_Z[1]-1.0, PART_Z[1]+1, 11.7))   # labyrinth groove for carrier rib
    p = p.cut(kidney(PART_Z[0]-1, PART_Z[1]+1, R=40.0, W=0.0001, A=1)) if False else p
    return p

def build_clamp(zt):
    c = cyl(CLAMP['ro'], zt, zt+CLAMP['t'], CLAMP['ri'])
    c = holes(c, polar(CLAMP['n'], CLAMP['r'], 0), M3_CLR, zt-1, zt+CLAMP['t']+1)
    return c

def build_cover():
    z0, z1 = COVER_Z; ri, ro = COVER_R
    c = cyl(ro, z0, z1, ri).union(cyl(ro, z0, z0+COVER_BOT_T))
    c = c.cut(revolve([(ro-0.6, z0), (ro+1, z0), (ro+1, z0+1.2)]))
    c = holes(c, polar(4, PCB_INS_PCD/2, PCB_INS_ANG), M3_CLR, z0-1, z0+COVER_BOT_T+1)
    w, h = CABLE_EXIT['w'], CABLE_EXIT['h']
    notch = cq.Workplane().box(10, w, h).translate((ri+1, 0, z1-h/2+0.01)).rotate((0, 0, 0), (0, 0, 1), CABLE_EXIT['ang'])
    return c.cut(notch)

# ------------------------------------------------------------------ PLACEHOLDERS (check only)
def build_carrier(zt):
    zl = (PART_Z[1]+0.3, PLANET_Z[0]-0.5)      # lower plate
    zu = (PLANET_Z[1]+0.5, PLANET_Z[1]+4.5)    # upper plate
    lower = cyl(35.0, *zl, 10.0).union(cyl(13.0, PART_Z[1]-0.7, zl[0]+0.01, 12.0))  # + labyrinth rib
    upper = cyl(35.0, *zu, 8.0)
    boss = cyl(30.0, zu[1], zt, 8.0)
    outp = cyl(35.0, zt+0.5, zt+6.5, 8.0)       # output flange Ø70 (standard face)
    car = lower.union(upper).union(boss).union(outp)
    for x, y in polar(3, CD, 60):              # posts Ø8 between planets
        car = car.union(cyl(4.0, zl[1], zu[0]).translate((x, y, 0)))
    pins = None
    for x, y in polar(3, CD, 0):
        p = cyl(4.0, zl[0], zu[1]).translate((x, y, 0))
        pins = p if pins is None else pins.union(p)
    return car, pins

def place_planets(phase):
    out = []
    for i, (x, y) in enumerate(polar(3, CD, 0)):
        a = 120*i
        # carrier rotation a -> planet spin relation for equal spacing: phase_i = phase - a*(Z_RING/Z_PL)
        ph = phase + a - a*(Z_RING/Z_PL)
        out.append(planet(*PLANET_Z, ph).translate((x, y, 0)))
    return out

def load_v7():
    s = cq.importers.importStep(os.path.join(ALPHA, 'actuator8110_v7_assembly.step')).solids().vals()
    names = ['stator', 'steel_ring', 'rotor_hub_cap', 'sun_1M12T_bore6', 'mount_v7', '686ZZ_lower', '686ZZ_upper',
             'shaft_D6_L58', 'shim', 'collar', 'magnet_holder_v7', 'spacer', 'flange_coupling_8mm', 'sleeve']
    return {n: v.rotate(cq.Vector(0, 0, 0), cq.Vector(1, 0, 0), 90) for n, v in zip(names, s)}

def pcb_env():
    zt = PCB['ztop']
    board = cyl(PCB['r'], zt-PCB['t'], zt)
    bot = cyl(PCB['r']-2, zt-PCB['t']-PCB['bot'], zt-PCB['t'])
    top = cyl(PCB['r']-2, zt, zt+PCB['top']).cut(cyl(9, zt, zt+PCB['top']+1))   # keep MT6701 zone clear
    so = None
    for x, y in polar(4, PCB_INS_PCD/2, PCB_INS_ANG):
        c = cq.Workplane().polygon(6, 6.35).extrude(MOUNT_BOT_Z-zt).translate((x, y, zt))
        so = c if so is None else so.union(c)
    return board.union(bot).union(top), so

if __name__ == '__main__':
    os.chdir(HERE)
    lower = build_lower(); upper, ZT = build_upper()
    part = build_partition(); clamp = build_clamp(ZT); cover = build_cover()
    for n, w in [('housing_lower_v1', lower), ('housing_upper_v1', upper), ('housing_partition_v1', part),
                 ('housing_clampring_v1', clamp), ('housing_boardcover_v1', cover)]:
        assert w.val().isValid(), n
        cq.exporters.export(w, n+'.step'); cq.exporters.export(w, n+'.stl', tolerance=0.05, angularTolerance=0.15)
        print(n, 'vol_cm3=%.1f' % (w.val().Volume()/1000), 'bbox', [round(x, 1) for x in (lambda b: (b.xlen, b.ylen, b.zmin, b.zmax))(w.val().BoundingBox())])
    print('ZT(top of upper can)=', ZT)
