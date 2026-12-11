"""interference / clearance checks, assembly STEP, mass, renders for housing v1"""
import math, os, sys, json
import cadquery as cq, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from housing_v1 import *
os.chdir(HERE)
L = cq.importers.importStep('housing_lower_v1.step').val()
U = cq.importers.importStep('housing_upper_v1.step').val()
P = cq.importers.importStep('housing_partition_v1.step').val()
C = cq.importers.importStep('housing_clampring_v1.step').val()
BC = cq.importers.importStep('housing_boardcover_v1.step').val()
ZT = U.BoundingBox().zmax
v7 = load_v7()
car, pins = build_carrier(ZT)
# --- find planet phase with minimal ring overlap (thin slab)
ringslab = U.intersect(cyl(60, 40.0, 41.0).val())
best = None
for k in range(0, 43):
    ph = k * (360/42) / 43
    pl = planet(40.0, 41.0, ph).translate((CD, 0, 0)).val()
    v = pl.intersect(ringslab).Volume()
    if best is None or v < best[1]: best = (ph, v)
ph0 = best[0]
# refine
for k in range(-10, 11):
    ph = ph0 + k*0.02
    v = planet(40.0, 41.0, ph).translate((CD, 0, 0)).val().intersect(ringslab).Volume()
    if v < best[1]: best = (ph, v)
ph0 = best[0]
print('planet phase', round(ph0, 3), 'min overlap slab vol', round(best[1], 4))
# sun phase for planet 0: check planet vs sun overlap with sun rotated
sun = v7['sun_1M12T_bore6']
sunslab = sun.intersect(cyl(10, 40, 41).val())
pl0 = planet(40.0, 41.0, ph0).translate((CD, 0, 0)).val()
sb = None
for k in range(0, 61):
    a = k*(30/60)
    v = sunslab.rotate(cq.Vector(0,0,0), cq.Vector(0,0,1), a).intersect(pl0).Volume()
    if sb is None or v < sb[1]: sb = (a, v)
print('sun rot', sb)
planets = [p.val() for p in place_planets(ph0)]
# backlash measure: rotate planet0 +/- until contact with ring
def contact_angle(sign):
    for k in range(1, 400):
        a = sign*k*0.01
        v = planet(40.0, 41.0, ph0+a).translate((CD, 0, 0)).val().intersect(ringslab).Volume()
        if v > 1e-4: return a
bl = (contact_angle(1) - contact_angle(-1))
print('ring-planet free play (planet spin, deg)', round(bl, 3), '-> arc at pitch mm', round(math.radians(bl)*21, 3))

res = {}
def mind(a, b): return round(a.distance(b), 3)
def inter(a, b): return round(a.intersect(b).Volume(), 3)
pcb, so = pcb_env()
rot = v7['rotor_hub_cap'].fuse(v7['steel_ring'])
res['rotor <-> lower can (min dist)'] = mind(rot, L)
res['rotor <-> partition'] = mind(rot, P)
res['coupling <-> partition'] = mind(v7['flange_coupling_8mm'], P)
res['sun <-> partition (labyrinth)'] = mind(sun, P)
res['stator <-> lower can (axial, w/o end turns)'] = mind(v7['stator'], L)
res['mount_v7 <-> lower can (contact expected 0)'] = mind(v7['mount_v7'], L)
res['mount_v7 ∩ lower can vol'] = inter(v7['mount_v7'], L)
res['magnet holder <-> lower can'] = mind(v7['magnet_holder_v7'], L)
res['carrier placeholder <-> upper can'] = mind(car.val(), U)
res['carrier placeholder <-> partition'] = mind(car.val(), P)
res['carrier placeholder <-> sun'] = mind(car.val(), sun)
res['carrier <-> clamp ring'] = mind(car.val(), C)
res['planets <-> partition'] = min(mind(p, P) for p in planets)
res['planets <-> carrier plates (axial)'] = min(mind(p, car.val()) for p in planets)
res['planets ∩ ring vol (meshed, phase-opt)'] = round(sum(p.intersect(U).Volume() for p in planets), 3)
res['PCB env <-> lower can'] = mind(pcb.val(), L)
res['PCB env <-> board cover'] = mind(pcb.val(), BC)
res['PCB env <-> magnet holder'] = mind(pcb.val(), v7['magnet_holder_v7'])
res['standoffs <-> lower can (holes)'] = mind(so.val(), L)
res['upper ∩ lower vol'] = inter(U, L)
res['partition ∩ lower vol'] = inter(P, L); res['partition ∩ upper vol'] = inter(P, U)
for k, v in res.items(): print(f'{k:45s} {v}')
json.dump({**res, 'planet_phase': ph0, 'freeplay_deg': bl}, open('check_results.json', 'w'), indent=1, ensure_ascii=False)

# --- assembly STEP
asm = cq.Assembly()
col = {'housing': cq.Color(0.25, 0.25, 0.28, 1), 'ph': cq.Color(0.9, 0.5, 0.1, 0.6)}
for n, s in [('housing_lower_v1', L), ('housing_upper_v1', U), ('housing_partition_v1', P), ('housing_clampring_v1', C), ('housing_boardcover_v1', BC)]:
    asm.add(cq.Workplane().add(s), name=n, color=col['housing'])
for n, s in v7.items(): asm.add(cq.Workplane().add(s), name='v7_'+n)
asm.add(car, name='PLACEHOLDER_carrier', color=col['ph']); asm.add(pins, name='PLACEHOLDER_pins_D8')
for i, p in enumerate(planets): asm.add(cq.Workplane().add(p), name=f'PLACEHOLDER_planet42T_{i}')
asm.add(cq.Workplane().add(cyl(39, ZT-SEAT_H, ZT, 30).val()), name='PLACEHOLDER_61812')
asm.add(pcb, name='PLACEHOLDER_pcb_envelope'); asm.add(so, name='PLACEHOLDER_standoffs')
asm.add(cyl(25, ZT+6.5, ZT+26.5), name='ENVELOPE_knee_belt_pulley_D50x20')
asm.save('housing_v1_assembly.step')

# --- mass (PA6-CF 1.2 g/cm3). shell = area * 4 perimeters*0.45 + top/bottom; capped by volume
rho = 1.2
def mass(s, infill):
    V = s.Volume()/1000; A = s.Area()/100   # cm3, cm2
    shell = min(V, A*0.18)   # 1.8 mm skin all round (4 x 0.45 walls / 5 x 0.36 top/bot approx)
    return rho*V, rho*(shell + infill*(V-shell))
ms = {}
for n, s, inf in [('lower', L, 0.4), ('upper (gear chamber, 100%)', U, 1.0), ('partition (100%)', P, 1.0), ('clamp ring', C, 1.0), ('board cover', BC, 0.25)]:
    ms[n] = [round(x, 1) for x in mass(s, inf)] + [inf]
    print('mass', n, ms[n])
json.dump(ms, open('mass.json', 'w'), indent=1, ensure_ascii=False)

# --- renders
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
def section_faces(s):
    plane = cq.Workplane('XZ').rect(300, 300).extrude(0.001, both=True).val()  # y=0 thin
    f = cq.Face.makePlane(400, 400, basePnt=(0, 0, 20), dir=(0, 1, 0))
    try:
        sec = s.intersect(f)
    except Exception:
        return []
    tris = []
    for face in sec.Faces():
        vs, ts = face.tessellate(0.05)
        P2 = [(v.x, v.z) for v in vs]
        tris += [[P2[a], P2[b], P2[c]] for a, b, c in ts]
    return tris
items = [('lower can', L, '#3a3f4b'), ('upper can (96T ring)', U, '#5a6378'), ('partition', P, '#8a6f3a'), ('clamp ring', C, '#5a6378'), ('board cover', BC, '#3a3f4b'),
         ('mount v7', v7['mount_v7'], '#7aa0c8'), ('stator', v7['stator'], '#b07040'), ('rotor cup', v7['rotor_hub_cap'], '#9aa9b8'), ('steel ring', v7['steel_ring'], '#555555'),
         ('shaft', v7['shaft_D6_L58'], '#aaaaaa'), ('sun 12T', sun, '#c9b037'), ('coupling', v7['flange_coupling_8mm'], '#c0c0c0'),
         ('686 bearings', v7['686ZZ_lower'].fuse(v7['686ZZ_upper']), '#e0e0e0'), ('magnet holder', v7['magnet_holder_v7'], '#d080d0'),
         ('carrier (placeholder)', car.val(), '#f0a040'), ('pins Ø8', pins.val(), '#888888'), ('planets 42T', cq.Compound.makeCompound(planets), '#e0c060'),
         ('61812 (placeholder)', cyl(39, ZT-SEAT_H, ZT, 30).val(), '#d0d0d0'), ('PCB envelope', pcb.val(), '#2e8b57'), ('standoffs', so.val(), '#b8860b')]
fig, ax = plt.subplots(figsize=(13, 10))
for name, s, c in items:
    t = section_faces(s)
    if t: ax.add_collection(PolyCollection(t, facecolors=c, edgecolors=c, linewidths=0.2, label=name))
ax.set_xlim(-70, 70); ax.set_ylim(-35, 82); ax.set_aspect('equal'); ax.grid(alpha=0.25)
ax.axvline(0, color='k', lw=0.4, ls='-.')
for z, lab in [(JOINT_Z, 'can joint z31.8'), (FLOOR_Z[0], 'floor bottom z-4.5'), (ZT, f'top z{ZT:.1f}')]:
    ax.axhline(z, color='r', lw=0.4, ls=':'); ax.text(66, z+0.5, lab, fontsize=7, color='r', ha='right')
ax.legend(loc='upper left', fontsize=7, ncol=2)
ax.set_title('ALPHA 8110 housing v1 — section through axis (XZ, y=0; kidney slot at +X)\nmm, Z = v7 assembly Y', fontsize=10)
fig.savefig('housing_v1_section.png', dpi=130, bbox_inches='tight'); plt.close()

import trimesh
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
def mesh_of(s):
    vs, ts = s.tessellate(0.15, 0.3)
    return np.array([(v.x, v.y, v.z) for v in vs]), np.array(ts)
def render(parts, fname, title, el=22, az=-60):
    fig = plt.figure(figsize=(10, 9)); ax = fig.add_subplot(111, projection='3d', proj_type='ortho')
    Lv = np.array([0.4, -0.5, 0.8]); Lv /= np.linalg.norm(Lv); allv = []
    for s, rgb in parts:
        v, f = mesh_of(s); tri = v[f]
        n = np.cross(tri[:, 1]-tri[:, 0], tri[:, 2]-tri[:, 0]); n /= (np.linalg.norm(n, axis=1)[:, None]+1e-12)
        sh = np.clip(np.abs(n@Lv), 0, 1)*0.65+0.35
        cols = np.c_[np.outer(sh, rgb), np.ones(len(sh))]
        ax.add_collection3d(Poly3DCollection(tri, facecolors=cols, linewidths=0)); allv.append(v)
    v = np.vstack(allv); c = (v.max(0)+v.min(0))/2; r = (v.max(0)-v.min(0)).max()/2
    for i, s in enumerate('xyz'): getattr(ax, f'set_{s}lim')(c[i]-r, c[i]+r)
    ax.set_box_aspect((1, 1, 1)); ax.view_init(el, az); ax.set_axis_off(); ax.set_title(title)
    fig.savefig(fname, dpi=110, bbox_inches='tight'); plt.close()
quarter = cq.Workplane().box(200, 200, 300).translate((100, -100, 0)).val()   # remove x>0,y<0 quadrant
cut = lambda s: s.cut(quarter)
gray = (0.42, 0.45, 0.52); blue = (0.45, 0.62, 0.8); orange = (0.95, 0.62, 0.25); brass = (0.85, 0.72, 0.3)
render([(cut(L), gray), (cut(U), (0.55, 0.58, 0.66)), (cut(P), (0.7, 0.55, 0.3)), (cut(BC), gray), (cut(car.val()), orange)],
       'housing_v1_iso_cutaway.png', 'housing v1 — quarter cutaway (housing parts + placeholder carrier only;\nfor v7 motor parts see section PNG / assembly STEP)')
render([(L, gray), (U, (0.55, 0.58, 0.66)), (C, gray), (BC, gray)], 'housing_v1_iso.png', 'housing v1 — exterior (lower + upper + clamp + board cover)', el=25, az=-50)
render([(L, gray)], 'housing_lower_v1_iso.png', 'housing_lower_v1 (print floor-down)', el=40, az=-60)
render([(U, (0.55, 0.58, 0.66))], 'housing_upper_v1_iso.png', 'housing_upper_v1 (print flange-down) — 96T ring', el=-35, az=-60)
print('done')
