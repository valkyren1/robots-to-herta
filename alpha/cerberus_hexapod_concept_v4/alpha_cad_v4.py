"""ALPHA v4 - Cerberus-style hexapod, parametric concept model (CadQuery).
All sizes are PLACEHOLDERS pending 8110 KV / 2oz board current tests.
Frame: X forward, Y left, Z up, mm. Run: python alpha_cad_v2.py [render]"""
import math, sys, cadquery as cq
# ================= PARAMETERS =================
SCALE = 1.0
BODY_L, BODY_W, BODY_H = 360, 216, 156   # v4: x1.2
THIGH_LEN, THIGH_W, THIGH_T = 340, 190, 48      # armor plate: length, broad width, thickness
THIGH_DEG = 72          # thigh elevation from horizontal (leans outward to knee)
SHIN_LEN, SHIN_W = 390, 42   # exposed strut length at SHIN_EXTENSION=0
SHIN_EXTENSION = 60          # prismatic telescoping travel, 0-120 mm
SLEEVE_LEN = 150             # telescoping sleeve under the knee
SHIN_DEG = -84          # shin direction from horizontal (down + outward)
FOOT_H = 85             # ankle/foot block height (ground -> shin end)
ACT_D, ACT_L = 90, 40   # 8110 placeholder
LEG_X   = {"front": 140, "mid": 0, "rear": -140}
LEG_YAW = {"front": 68, "mid": 0, "rear": -68}  # deg, + = swept toward the leg's end of the body
HIP_OUT = BODY_W/2 + 25                          # hip axis offset from centreline
SERVO = (40, 20, 38)        # MG996R
HOSE_R = 30                  # bellows hose outer radius
# ================ derived =====================
_t, _s = math.radians(THIGH_DEG), math.radians(SHIN_DEG)
KNEE = (THIGH_LEN*math.cos(_t), THIGH_LEN*math.sin(_t))
INBOARD = THIGH_T/2 + 42/2 + 10                  # shin/sleeve/drive sit this far inboard of plate mid-plane
_n = (-math.sin(_t), math.cos(_t))               # plate inward normal (in leg plane)
SKNEE = (KNEE[0]+INBOARD*_n[0], KNEE[1]+INBOARD*_n[1])   # shin pivot, hidden behind plate
ARM_SCALE = 1.4
_SL = SHIN_LEN + SHIN_EXTENSION
FOOT = (SKNEE[0]+_SL*math.cos(_s), SKNEE[1]+_SL*math.sin(_s))
HIP_Z = -FOOT[1] + FOOT_H                        # feet on z=0
BODY_Z = HIP_Z - 45                               # body centre (hangs below hip axis)
# ==============================================
W = cq.Workplane
def box(l, w, h, c=(0,0,0)): return W().box(l, w, h).translate(c)
def cyl(d, l, axis, c):
    return W({"x":"YZ","y":"XZ","z":"XY"}[axis]).circle(d/2).extrude(l/2, both=True).translate(c)
def place(s, p0, p1):
    dx, dz = p1[0]-p0[0], p1[1]-p0[1]; a = math.degrees(math.atan2(dz, dx))
    return s.rotate((0,0,0),(0,1,0),-a).translate(((p0[0]+p1[0])/2, 0, (p0[1]+p1[1])/2))
def bar(p0, p1, w, t):
    L = math.hypot(p1[0]-p0[0], p1[1]-p0[1]); return place(W().box(L, w, t), p0, p1)

def shin():
    L = math.hypot(FOOT[0]-SKNEE[0], FOOT[1]-SKNEE[1])
    prof = [(-L/2,-35),(-L/2+60,-45),(L/2-90,-28),(L/2,-22),(L/2,22),(L/2-120,30),(-L/2+40,40),(-L/2,30)]
    s = W("XZ").polyline(prof).close().extrude(SHIN_W/2, both=True)        # profile in strut plane
    s = s.union(W("XZ").polyline([(-L/2+80,-30),(L/2-140,-20),(L/2-140,-5),(-L/2+80,-10)]).close()
                .extrude(SHIN_W/2+6, both=True))                            # raised rib
    return place(s, SKNEE, FOOT)

def leg():
    """local frame: +X outward from body, hip pitch axis at origin. returns dict colour->solid"""
    L = math.hypot(*KNEE)
    # thigh armor shell: plate, broad face toward outside (local -Z of plate = outward)
    # plate outline (in plate local X=length, Y=width): tapered/chamfered ends like the art
    hl, hw = (L+60)/2, THIGH_W/2
    bolts = []
    outline = [(-hl+40,-hw),(hl-60,-hw),(hl,-hw+50),(hl,hw-25),(hl-25,hw),(-hl+15,hw),(-hl,hw-30),(-hl,-hw+45)]
    pl = W("XY").workplane(offset=-THIGH_T/2).polyline(outline).close().extrude(THIGH_T)
    pl = pl.edges("|Z").fillet(8).faces(">Z").shell(-4)                    # hollow cover, open to inside
    pl = pl.union(W("XY").workplane(offset=-THIGH_T/2-6).center(hl-95, 10).circle(40).extrude(8))  # disc boss
    for bx, by in [(-hl+30,hw-15),(hl-30,hw-15),(-hl+30,-hw+40),(hl-15,-hw+55),(0,hw-12)]:
        bolts.append(cyl(14, 8, "z", (bx, by, -THIGH_T/2-4)))             # gold bolt caps
    for k in range(6):                                                       # side vent slats
        pl = pl.union(box(8, 6, THIGH_T*0.7, (-hl+80+k*14, hw+3, 0)))
    yellow = [place(pl, (0,0), KNEE)]
    gold = [place(b, (0,0), KNEE) for b in bolts]
    black = [bar((0,0), KNEE, 30, 25),                                     # internal frame
             place(W().box(L*0.8, 26, 22), (0,0), KNEE).translate((INBOARD*_n[0], -THIGH_W/2+20, INBOARD*_n[1]))]  # pushrod/belt housing
    grey = [cyl(ACT_D, ACT_L, "z", (0, 0, -ACT_D/2-10)),                   # hip yaw 8110
            cyl(ACT_D, ACT_L, "y", (0, -ACT_L*0.55, 0)),                   # hip pitch 8110
            cyl(ACT_D, ACT_L, "y", (0,  ACT_L*0.55, 0))]                   # knee drive 8110
    black += [cyl(70, 70, "y", (SKNEE[0], 0, SKNEE[1])),                     # knee pulley
              place(W().box(60, 70, 60), SKNEE, FOOT).translate(
                  (-0.4*(FOOT[0]-SKNEE[0]), 0, -0.4*(FOOT[1]-SKNEE[1]))),     # swappable shin mount
              shin(),
              bar(SKNEE, (SKNEE[0]+SLEEVE_LEN*math.cos(_s), SKNEE[1]+SLEEVE_LEN*math.sin(_s)), SHIN_W+26, SHIN_W+16)]  # telescoping sleeve
    grey.append(place(W().box(math.hypot(*KNEE)*0.85, 12, 12), (0,0), KNEE).translate((INBOARD*_n[0], THIGH_W/2-20, INBOARD*_n[1])))  # belt/rack for prismatic drive (8110 at hip)                                                      # fixed shin (angular strut)
    fx, fz = FOOT
    g0 = fz - FOOT_H   # ground level in leg frame
    black += [W().sphere(36).translate((fx, 0, fz)),                       # ankle ball
              cyl(30, 50, "z", (fx, 0, fz-40)),                            # spring foot
              cyl(55, 95, "y", (fx, 0, g0+32)), cyl(40, 110, "y", (fx-45, 0, g0+22)),
              cyl(40, 110, "y", (fx+45, 0, g0+22)),                           # multi-cylinder ankle block
              box(160, 100, 14, (fx, 0, g0+7)).edges("|Z").chamfer(20)]       # claw pad
    claw = W().box(70, 22, 16).rotate((0,0,0),(0,1,0),-30).translate((fx+95, 0, g0+22))
    black.append(claw)
    return {"yellow": yellow, "black": black, "grey": grey, "gold": gold}

def bellows(pts, r, pitch=13):
    """corrugated hose: core sweep + alternating-radius rings along a spline"""
    import numpy as np
    sp = cq.Edge.makeSpline(pts); n = max(6, int(sp.Length()/pitch)); out = []
    t0 = sp.tangentAt(0)
    xd = (0,0,1) if abs(t0.z) < 0.9 else (1,0,0)
    out.append(W(cq.Plane(origin=pts[0].toTuple(), xDir=xd, normal=t0.toTuple())).circle(r*0.8).sweep(W().add(cq.Wire.assembleEdges([sp]))))
    for k, t in enumerate(np.linspace(0, 1, n)):
        p = sp.positionAt(t); d = sp.tangentAt(t)
        xd = (0,0,1) if abs(d.z) < 0.9 else (1,0,0)
        rr = r if k % 2 == 0 else r*0.86
        out.append(W(cq.Plane(origin=p.toTuple(), xDir=xd, normal=d.toTuple())).circle(rr).extrude(pitch*0.3, both=True))
    return out

def body():
    zt, zb = BODY_Z+BODY_H/2, BODY_Z-BODY_H/2
    y = [box(BODY_L, BODY_W, BODY_H, (0,0,BODY_Z)).edges("|X").chamfer(30).edges("|Y").fillet(15),
         box(BODY_L*0.5, BODY_W*0.7, 30, (-10, 0, zt+15)).edges("|Z").fillet(10)]   # top cooling duct
    for px in (-BODY_L*0.28, 0, BODY_L*0.28):                                 # raised top panels
        y.append(box(BODY_L*0.24, BODY_W*0.55, 6, (px, 0, zt+3)).edges("|Z").chamfer(8))
    for sy in (-1, 1):                                                         # side panels + vent grilles
        y.append(box(BODY_L*0.6, 6, BODY_H*0.5, (0, sy*(BODY_W/2+3), BODY_Z)).edges("|Y").chamfer(10))
    g0_ = [box(4, 8, BODY_H*0.3, (BODY_L*0.1+k*10, sy*(BODY_W/2+8), BODY_Z)) for k in range(6) for sy in (-1, 1)]
    g = [box(120, BODY_W*0.8, BODY_H*0.6, (-BODY_L/2+55, 0, BODY_Z-10))]          # rear slide-in battery bay face
    import numpy as np
    for sy in (-1, 1):                                                        # twin rear slide-in packs
        g.append(box(150, 70, 80, (-BODY_L/2+40, sy*48, BODY_Z-5)).edges("|X").fillet(8))
        g.append(box(14, 50, 30, (-BODY_L/2-38, sy*48, BODY_Z+10)))          # pull handle
    hoses = []
    for pos in ("front", "rear"):                                            # 4 bellows hoses body top -> front/rear hips (as in art top view)
        sx = LEG_X[pos]
        for sy in (-1, 1):
            p0 = cq.Vector(sx*0.25, sy*25, zt+10); p2 = cq.Vector(sx, sy*HIP_OUT, HIP_Z+50)
            p1 = cq.Vector(sx*0.55, sy*HIP_OUT*0.55, zt+85)
            hoses += bellows([p0, p1, p2], HOSE_R)
    for sy in (-1, 1):                                                        # mid hips get thinner hoses
        hoses += bellows([cq.Vector(0, sy*30, zt+5), cq.Vector(0, sy*HIP_OUT*0.6, zt+55), cq.Vector(0, sy*HIP_OUT, HIP_Z+50)], HOSE_R*0.7)
    for sy in (-1, 1):                                                       # yellow cylinder cluster rear/sides
        for k in range(3):
            y.append(cyl(36, 90, "x", (-BODY_L/2+20, sy*(BODY_W/2-10), BODY_Z-35+k*38)))
    return {"yellow": y, "grey": g+g0_, "black": hoses}

def arm(base, links, angs, th, fingers, flen, side):
    """segmented arm in XZ plane at y=base[1]: servo block per joint, links, finger gripper"""
    y, blk, x, z, a = [], [], base[0], base[2], 0
    for L, da in zip(links, angs):
        a += da; r = math.radians(a)
        nx, nz = x + L*math.cos(r), z + L*math.sin(r)
        blk.append(box(th*1.6, th*1.5, th*1.6, (x, base[1], z)).edges("|Y").chamfer(th*0.3))   # servo-block joint
        y.append(bar((0,0), (nx-x, nz-z), th, th).translate((x, base[1], z)))
        x, z = nx, nz
    blk.append(cyl(th*1.4, th*1.6, "y", (x, base[1], z)))
    for k in range(fingers):                                                # gripper fingers
        fa = math.radians(a - 25 + 50*k/max(1, fingers-1)); off = (k - (fingers-1)/2)*th*0.7
        blk.append(bar((0,0), (flen*math.cos(fa), flen*math.sin(fa)), th*0.45, th*0.45).translate((x, base[1]+off, z)))
    return y, blk

def head():
    hx, hz = BODY_L/2 + 40, BODY_Z - 5
    y = [box(100, 140, 90, (hx, 0, hz)).edges("|Y").chamfer(20)]
    black = [box(16, 110, 40, (hx+50, 0, hz-8))]                            # visor bezel
    glow = [box(8, 96, 28, (hx+56, 0, hz-8))]                               # big glowing red visor
    for s in (-1, 1):
        a1, b1 = arm((hx+30, s*75, hz-15), tuple(ARM_SCALE*v for v in (75, 60, 45, 25)), (35, -35, -40, -30), 22*ARM_SCALE, 3, 45*ARM_SCALE, s)
        a2, b2 = arm((hx+45, s*30, hz-40), tuple(ARM_SCALE*v for v in (55, 45, 35)), (25, -35, -45), 10*ARM_SCALE, 2, 22*ARM_SCALE, s)
        y += a1 + a2; black += b1 + b2
        black += [bar((0,0),(0,-(hz-75)), 14, 14).translate((hx-15, s*45, hz-40)),
                  box(70, 16, 16, (hx+15, s*45, 30))]
    return {"yellow": y, "black": black, "glow": glow}

def build():
    groups = {}
    def add(name, d, tf=lambda s: s):
        for c, sl in d.items():
            for i, s in enumerate(sl): groups.setdefault(c, []).append((f"{name}_{c}{i}", tf(s)))
    add("body", body()); add("head", head())
    lg = leg()
    for side, sn in ((1,"L"), (-1,"R")):
        for pos, x in LEG_X.items():
            yaw = side*(90 - LEG_YAW[pos])
            tf = lambda s, yaw=yaw, x=x, side=side: s.rotate((0,0,0),(0,0,1),yaw).translate((x, side*HIP_OUT, HIP_Z))
            add(f"leg{sn}_{pos}", lg, tf)
    keep = {"xavier_nx_devkit": box(103, 90.5, 35, (40, 0, BODY_Z-20)),
            "teensy41": box(61, 18, 5, (40, 0, BODY_Z+10)),
            "pdb": box(90, 80, 15, (-20, 0, BODY_Z+35)),
            "pack36v10ah": box(110, 80, 70, (-BODY_L/2+60, 0, BODY_Z-10)),
            "fan_duct": cyl(70, 40, "z", (-10, 0, BODY_Z+BODY_H/2-5))}
    return groups, keep

COL = {"yellow": (0.95,0.78,0.10), "black": (0.22,0.22,0.24), "grey": (0.45,0.45,0.48),
       "red": (0.85,0.1,0.1), "gold": (0.85,0.65,0.2), "glow": (1.0,0.12,0.08)}
if __name__ == "__main__":
    groups, keep = build()
    asm = cq.Assembly()
    allsolids = []
    for c, lst in groups.items():
        for n, s in lst:
            s = s.val().scale(SCALE); allsolids.append((c, s))
            asm.add(s, name=n, color=cq.Color(*COL[c]))
    for n, s in keep.items(): asm.add(s.val().scale(SCALE), name="KEEPOUT_"+n, color=cq.Color(1,0,0,0.3))
    import itertools
    print("--- keep-out clash check (intersection volume mm^3) ---")
    kv = {n: s.val().scale(SCALE) for n, s in keep.items()}
    for (a, A), (b, B) in itertools.combinations(kv.items(), 2):
        v = A.intersect(B).Volume()
        if v > 1: print(f"CLASH {a} x {b}: {v:.0f}")
    others = [(n, s0.val().scale(SCALE)) for c, lst in groups.items() for n, s0 in lst if n != "body_yellow0"]
    hull = groups["yellow"][0][1].val().scale(SCALE)
    for a, A in kv.items():
        for n, B in others:
            try: v = A.intersect(B).Volume()
            except Exception: continue
            if v > 1: print(f"CLASH {a} x {n}: {v:.0f}")
        print(f"{a}: {100*A.intersect(hull).Volume()/A.Volume():.0f}% inside body hull")
    asm.export("alpha_v4_assembly.step")
    comp = cq.Compound.makeCompound([s for _, s in allsolids])
    bb = comp.BoundingBox(); print("bbox mm", round(bb.xlen), round(bb.ylen), round(bb.zlen), "zmin", round(bb.zmin,1),
        "| HIP_Z", round(HIP_Z), "BODY_Z", round(BODY_Z), "knee z", round(HIP_Z+KNEE[1]), "body top", round(BODY_Z+BODY_H/2))
    cq.exporters.export(W().add(comp), "alpha_v4.stl", tolerance=0.5, angularTolerance=0.3)
    if len(sys.argv) > 1:
        import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        from mpl_toolkits.mplot3d.art3d import Poly3DCollection
        tris, cols, Ln = [], [], np.array([0.3,-0.5,0.8]); Ln /= np.linalg.norm(Ln)
        for c, s in allsolids:
            v, f = s.tessellate(1.0, 0.4); v = np.array([p.toTuple() for p in v]); f = np.array(f)
            t = v[f]; n = np.cross(t[:,1]-t[:,0], t[:,2]-t[:,0]); n /= (np.linalg.norm(n,axis=1)[:,None]+1e-9)
            sh = (np.ones(len(n)) if c == "glow" else 0.35 + 0.65*np.abs(n@Ln)); tris.append(t); cols.append(np.c_[np.outer(sh, COL[c]), np.ones(len(sh))])
        tris, cols = np.concatenate(tris), np.concatenate(cols); V = tris.reshape(-1,3)
        tag = sys.argv[1]
        for name,(el,az,pj) in {"iso":(25,-50,"ortho"),"front":(0,0,"ortho"),"side":(0,-90,"ortho"),
                                "top":(90,-90,"ortho"),"persp34":(8,-65,"persp")}.items():
            fig = plt.figure(figsize=(10,7), facecolor="k"); ax = fig.add_subplot(111, projection="3d", proj_type=pj)
            ax.set_facecolor("k"); ax.add_collection3d(Poly3DCollection(tris, facecolors=cols, linewidths=0))
            c = (V.max(0)+V.min(0))/2; r = (V.max(0)-V.min(0)).max()*0.36
            for i, a in enumerate("xyz"): getattr(ax, f"set_{a}lim")(c[i]-r, c[i]+r)
            ax.set_box_aspect((1,1,1)); ax.view_init(el, az); ax.set_axis_off()
            if pj == "persp": ax.dist = 7
            fig.savefig(f"{tag}_{name}.png", dpi=85, bbox_inches="tight", facecolor="k"); plt.close()
