from leg_model import *
import json
B=build_bodies()
# ---- mass per part ----
rows=[];tot={}
cat_of=lambda body,name: ("hip_cluster" if body in ("B1_yaw","B2_roll") or name.startswith("hip_yaw_module") else
    "thigh+knee" if body in ("B3_thigh","C_knee") and not name.startswith("hip_pitch_module/output") else
    "hip_cluster" if name.startswith("hip_pitch_module") else
    "shank+ankle" if body in ("B4_shank","C_ankle_A","C_ankle_B") else "foot" if body in ("B5_foot","X_cross") else body)
for body,parts in B.items():
    for n,s,r,c in parts:
        if n.startswith("pelvis"): continue
        m=s.Volume()*r/1e6
        cat=cat_of(body,n)
        if n.startswith("knee_module") and body=="C_knee": cat="thigh+knee"
        rows.append((cat,body,n,round(m,3)));tot[cat]=tot.get(cat,0)+m
# module misc lumps (6 modules)
for cat,nmod in (("hip_cluster",3),("thigh+knee",1),("shank+ankle",2)): tot[cat]+=nmod*MISC_PER_MODULE
# rods: Al tube 16x2 (knee 18x2.5) + 2 rod ends each
import math
def tubem(do,di,L): return math.pi/4*(do**2-di**2)*L*RHO['al']/1e6
tot["thigh+knee"]+=(math.pi/4*10**2*290*RHO['steel']/1e6)+2*ROD_END_MASS
tot["shank+ankle"]+=tubem(14,10,285)+tubem(14,10,159)+4*ROD_END_MASS
# wiring/fasteners allowance
ALLOW=dict(hip_cluster=0.15,**{"thigh+knee":0.10,"shank+ankle":0.10,"foot":0.05})
for k in ALLOW: tot[k]+=ALLOW[k]
budget={"hip_cluster":3.0,"thigh+knee":2.6,"shank+ankle":1.6,"foot":0.8}
mm={k:round(v,2) for k,v in tot.items()}
print("MASS by group (kg):",mm,"total",round(sum(tot.values()),2),"budget 8.0")
m50=module_mass(50);m25=module_mass(25)
# alternative: 10025 modules for yaw, roll, ankle A/B (keep 10050 for hip pitch + knee)
alt={k:v for k,v in tot.items()}
alt["hip_cluster"]-=2*(m50-m25);alt["shank+ankle"]-=2*(m50-m25)
print("ALT (yaw/roll/ankles=10025):",{k:round(v,2) for k,v in alt.items()},"total",round(sum(alt.values()),2))
# ---- squat check ----
m,g,L=20.0,9.81,0.42
sq={}
for th in (90,120,140):
    Ts=m*g*L*math.sin(math.radians(th/2))
    sq[th]=dict(static=round(Ts,1),x1p5=round(1.5*Ts,1),x2=round(2*Ts,1))
print("squat knee torque req:",sq)
# KV60 (63Nm) case: ratio needed
for th in (90,140):
    print(th,"ratio needed w/63Nm for x1.5:",round(1.5*sq[th]['static']/(63*0.95),2))
# ---- ankle jacobian ----
def ankle_tau(ap,ar,tau_m=63.0):
    def angs(p,r):
        s=ankle_solve(Ry(p)@Rx(r));return None if None in s else np.array([s[0][0],s[1][0]])
    a0=angs(ap,ar)
    if a0 is None: return None
    h=0.5
    W=lambda v: np.array([math.remainder(x,2*math.pi) for x in v])
    J=np.c_[W(angs(ap+h,ar)-angs(ap-h,ar))/math.radians(2*h),W(angs(ap,ar+h)-angs(ap,ar-h))/math.radians(2*h)]  # dphi/dq
    # tau_q = J^T tau_m ; max pitch torque with |tau_m|<=63 each
    taup=tau_m*(abs(J[0,0])+abs(J[1,0]));taur=tau_m*(abs(J[0,1])+abs(J[1,1]))
    return round(taup,1),round(taur,1),np.round(J,3).tolist()
ank={}
for ap in (-40,-20,0,20,40):
    for ar in (-20,0,20):
        ank[f"{ap},{ar}"]=ankle_tau(ap,ar)
        print("ankle",ap,ar,ank[f"{ap},{ar}"])
# ankle rod forces at 63Nm crank torque: F = tau/(arm of rod about crank axis)
rodF={}
for ap in (-40,0,40):
  for ar in (-20,0,20):
    s=ankle_solve(Ry(ap)@Rx(ar));fs=[]
    for (cx,cz),(ph,tip,A,L) in zip((P['ankA'],P['ankB']),s):
        u=(A-tip)/np.linalg.norm(A-tip);rv=tip-np.array([cx,tip[1],cz]);arm=abs(rv[0]*u[2]-rv[2]*u[0])
        fs.append(round(63/(arm/1000)))
    rodF[f"{ap},{ar}"]=fs
print("ankle rod force N at 63Nm per crank [A,B]:",rodF)
json.dump(dict(mass=mm,mass_total=sum(tot.values()),alt=alt,module_mass_10050=m50,module_mass_10025=m25,parts=rows,squat=sq,ankle=ank,ankle_rodF=rodF),open("analysis.json","w"),indent=1,default=float)
