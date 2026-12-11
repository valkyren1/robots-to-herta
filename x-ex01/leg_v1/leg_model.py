"""X-EX01 left leg concept v1. Units mm. World: x fwd, y left(lateral for left leg), z up. Origin = hip center."""
import cadquery as cq, numpy as np, json, math
from OCP.gp import gp_Trsf
J=json.load(open("/workspace/xex01/leg_v1/knee_linkage.json"))["params"]
# ---------------- materials (g/cm3) ----------------
RHO=dict(al=2.70, al7075=2.81, steel=7.85, pa6cf=1.25, fr4_pop=2.5, gappad=3.0,
         stator_eff=4.20, rotor_eff=4.60, al_pocketed=1.35, planet_eff=3.9)
MISC_PER_MODULE=0.15   # kg bearings, shaft, fasteners, magnet, connectors (lump)
ROD_END_MASS=0.045     # kg per rod end (M8 steel)
# ---------------- primitives ----------------
def box(x0,x1,y0,y1,z0,z1):
    return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,cq.Vector(x0,y0,z0))
def cyl(r,p0,p1):
    p0=np.array(p0,float);p1=np.array(p1,float);d=p1-p0;h=np.linalg.norm(d)
    return cq.Solid.makeCylinder(r,h,cq.Vector(*p0),cq.Vector(*(d/h)))
def tube(ro,ri,p0,p1):
    return cyl(ro,p0,p1).cut(cyl(ri,p0,p1))
def cut(a,b): return a.cut(b)
def M4(R=np.eye(3),t=(0,0,0)):
    T=np.eye(4);T[:3,:3]=R;T[:3,3]=t;return T
def Rx(a):a=math.radians(a);c,s=math.cos(a),math.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(a):a=math.radians(a);c,s=math.cos(a),math.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(a):a=math.radians(a);c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def loc(T):
    t=gp_Trsf();t.SetValues(*[float(T[i,j]) for i in range(3) for j in range(4)]);return cq.Location(t)
def frame(origin,zdir,xdir):
    z=np.array(zdir,float);z/=np.linalg.norm(z);x=np.array(xdir,float);x-=x.dot(z)*z;x/=np.linalg.norm(x);y=np.cross(z,x)
    return M4(np.c_[x,y,z],origin)
def place(solid,T): return solid.moved(loc(T))
# ---------------- actuator module (local: axis +Z, output flange faces -Z) ----------------
MOD=dict(OD=120.0, L_housing=89.0, plate=6.0, flange_d=80.0, flange_t=8.0, stack=50.0)
def module_parts(stack=50.0):
    """returns (housing_side, output_side) lists of (name,solid,rho,color). Stack scales stator/rotor length."""
    ds=stack-50.0
    Lh=89.0+ds
    hs=[]
    hs.append(("housing_front", cut(cyl(60,(0,0,0),(0,0,3)),cyl(20,(0,0,-1),(0,0,4))),RHO['al'],"gray"))
    hs.append(("housing_tube", tube(60,57.5,(0,0,3),(0,0,Lh)),RHO['al'],"gray"))
    hs.append(("planetary_1to9", cyl(29,(0,0,3.5),(0,0,23)),RHO['planet_eff'],"steel"))
    hs.append(("stator_10050", tube(50,32,(0,0,15),(0,0,73+ds)),RHO['stator_eff'],"copper"))
    hs.append(("rotor_magnets", tube(56,50.5,(0,0,14),(0,0,74+ds)),RHO['rotor_eff'],"dark"))
    hs.append(("encoder_board", cyl(20,(0,0,78+ds),(0,0,79.6+ds)),RHO['fr4_pop'],"green"))
    hs.append(("foc_v16_board_TBD", cyl(55,(0,0,84+ds),(0,0,85.6+ds)),RHO['fr4_pop'],"green"))
    hs.append(("gap_pad_insulated", cyl(50,(0,0,85.6+ds),(0,0,87.1+ds)),RHO['gappad'],"pink"))
    pl=box(-50,50,-50,50,Lh,Lh+MOD['plate'])
    for sx in (-1,1):
        for sy in (-1,1):
            pl=pl.cut(cyl(1.7,(sx*42,sy*42,Lh-1),(sx*42,sy*42,Lh+8)))  # screw keepout TBD
    hs.append(("al_heatsink_plate", pl,RHO['al'],"alu"))
    out=[("output_flange", cyl(40,(0,0,-8.5),(0,0,-0.5)),RHO['al'],"orange")]
    return hs,out
def module_mass(stack=50.0):
    hs,out=module_parts(stack)
    m=sum(s.Volume()*r for _,s,r,_ in hs+out)/1e6+MISC_PER_MODULE
    return m
# ---------------- leg geometry parameters ----------------
P=dict(
 yaw_flange_z=None,  # set below
 thigh=420.0, shank=420.0, ankle_h=70.0,
 knee_M=(J['xm'],J['zm']), r1=J['r1'], r2=J['r2'], psi0=J['psi0'], phi0=J['phi0'], c=J['c'],
 ankA=(-20.0,-135.0), ankB=(5.0,-265.0), dirA=1.0, dirB=-1.0, rA=55.0, rB=55.0,
 foot_lat=(50.0,18.0,0.0), foot_med=(-50.0,-50.0,0.0),
 y_beam=(-25.0,5.0),
)
YAW_FLANGE_BOTTOM=130.0
ROLL_X0=-90.0   # roll module output face x (moved back for knee-crank clearance)   # z of yaw output flange bottom face (tuned for roll clearance)
def build_bodies():
    """Each body: list of parts (name, solid, rho, color) in its own joint frame.
       Frames: B0 world; B1 yaw frame (origin hip, rotates about z); B2 roll frame (about x);
       B3 thigh frame (about y at hip); B4 shank frame (origin knee); B5 foot frame (origin ankle)."""
    B={}
    hs,out=module_parts(); 
    def mod(T,tag,stack=50.0):
        hs,out=module_parts(stack)
        return [(tag+"/"+n,place(s,T),r,c) for n,s,r,c in hs],[(tag+"/"+n,place(s,T),r,c) for n,s,r,c in out]
    zf=YAW_FLANGE_BOTTOM
    # B0 pelvis + yaw housing
    Tyaw=frame((0,0,zf+8.5),(0,0,1),(1,0,0))
    yh,yo=mod(Tyaw,"hip_yaw_module")
    ztop=zf+8.5+89+6
    B['B0_pelvis']=yh+[("pelvis_attach_plate(plane z=%.0f)"%ztop, box(-110,110,-100,90,ztop,ztop+12),RHO['al'],"pelvis")]
    # roll module: axis x, housing behind (x<-66), flange faces +x
    Troll=frame((ROLL_X0,0,0),(-1,0,0),(0,0,1))
    rh,ro=mod(Troll,"hip_roll_module")
    # B1: yaw output flange + bracket + roll housing
    br=[("yaw_bracket_top", box(-185,-10,-45,30,zf-14,zf-0.5),RHO['al_pocketed'],"alu"),
        ("yaw_bracket_drop", box(-185,-155,-40,30,55,zf-14),RHO['al_pocketed'],"alu")]
    B['B1_yaw']=yo+br+rh
    # pitch module: axis y, housing lateral y>=40, flange faces -y
    Tpit=frame((0,40,0),(0,1,0),(1,0,0))
    ph,po=mod(Tpit,"hip_pitch_module")
    B['B2_roll']=ro+[("roll_bracket_rear", box(ROLL_X0+8.5,ROLL_X0+19,-40,40,-30,40),RHO['al_pocketed'],"alu"),
                     ("roll_bracket_arm", box(ROLL_X0+8.5,-47,40,140,-25,25),RHO['al'],"alu"),
                     ("roll_bracket_strap", box(ROLL_X0+8.5,-47,40,140,25,62),RHO['al'],"alu")]+ph
    # B3 thigh (frame = hip, rotates about y)
    yb0,yb1=P['y_beam']
    th=[]
    th.append(("thigh_top_plate", cyl(40,(0,5,0),(0,31,0)).fuse(box(-20,20,5,31,-60,0)),RHO['al_pocketed'],"alu"))
    th.append(("thigh_beam_AlTube40x30", cut(box(-20,20,yb0,yb1,-345,-40),box(-17.5,17.5,yb0+2.5,yb1-2.5,-347,-38)),RHO['al'],"alu"))
    th.append(("knee_fork_med", box(-22,22,-31,-26,-445,-345),RHO['al'],"alu"))
    th.append(("knee_fork_lat", box(-22,22,4,9,-445,-345),RHO['al'],"alu"))
    th.append(("knee_hardstop_block_replaceable", box(14,26,-31,9,-392,-372),RHO['pa6cf'],"stop"))
    xm,zm=P['knee_M']
    Tkm=frame((xm,40,zm),(0,1,0),(1,0,0))
    kh,ko=mod(Tkm,"knee_module_KV30")
    th.append(("knee_module_saddle", box(xm+42,xm+64,5,40,zm-40,zm+40),RHO['al'],"alu"))
    th.append(("wire_clip_hip_axis", cyl(6,(0,-25,-60),(0,-15,-60)),RHO['pa6cf'],"stop"))
    B['B3_thigh']=po+th+kh
    # knee crank body (frame: knee motor axis; built at phi0, rotated by dphi)
    r1=P['r1'];ph0=P['phi0']
    tip=np.array([xm+r1*math.cos(ph0),zm+r1*math.sin(ph0)])
    cr=[("knee_crank_plate", cyl(14,(xm,24,zm),(xm,31,zm)).fuse(cyl(9,(tip[0],24,tip[1]),(tip[0],31,tip[1]))).fuse(
          _bar2d((xm,zm),tip,12,24,31)),RHO['al7075'],"orange")]
    B['C_knee']=ko+cr
    # B4 shank (frame origin = knee, at knee=0 aligned with thigh)
    sh=[]
    sh.append(("knee_hub", cyl(18,(0,-24,0),(0,3,0)),RHO['al'],"alu"))
    sh.append(("shank_beam_AlTube36x24", cut(box(-18,18,-22,2,-380,-15),box(-16,16,-20,0,-382,-13)),RHO['al'],"alu"))
    ps=P['psi0'];r2=P['r2']
    rt=np.array([r2*math.cos(ps),r2*math.sin(ps)])
    sh.append(("knee_rocker", cyl(15,(0,11,0),(0,31,0)).fuse(cyl(9,(rt[0],24,rt[1]),(rt[0],31,rt[1]))).fuse(_bar2d((0,0),rt,12,24,31)),RHO['al7075'],"orange"))
    sh.append(("ankle_fork_med", box(-15,15,-34,-28,-430,-375),RHO['al'],"alu"))
    sh.append(("ankle_fork_lat", box(-15,15,8,14,-430,-375),RHO['al'],"alu"))
    for tag,(ax,az) in (("ankle_A_module",P['ankA']),("ankle_B_module",P['ankB'])):
        T=frame((ax,40,az),(0,1,0),(1,0,0))
        h,o=mod(T,tag)
        sh+=h
        sh.append((tag+"_saddle", (box(ax-30,ax+15,2,40,az-75,az-53) if tag=="ankle_A_module" else box(ax-62,ax-42,2,40,az-35,az+35)),RHO['al'],"alu"))
        B['C_'+tag[:7]]=o
    # hole for B through-shaft in shank beam
    axb,azb=P['ankB']
    sh=[(n,(s.cut(cyl(11,(axb,-40,azb),(axb,40,azb))) if n.startswith("shank_beam") else s),r,c) for n,s,r,c in sh]
    B['B4_shank']=sh
    # ankle cranks
    ax,az=P['ankA'];rA=P['rA']
    B['C_ankle_A']+=[("ankle_crank_A", cyl(12,(ax,24,az),(ax,31,az)).fuse(cyl(8,(ax+rA,24,az),(ax+rA,31,az))).fuse(_bar2d((ax,az),(ax+rA,az),10,24,31)),RHO['al7075'],"orange")]
    rB=P['rB']
    B['C_ankle_B']+=[("ankle_B_throughshaft", cyl(10,(axb,-43,azb),(axb,31.5,azb)),RHO['steel'],"steel"),
                     ("ankle_crank_B_medial", cyl(12,(axb,-43,azb),(axb,-35,azb)).fuse(cyl(8,(axb-rB,-43,azb),(axb-rB,-35,azb))).fuse(_bar2d((axb,azb),(axb-rB,azb),10,-43,-35)),RHO['al7075'],"orange")]
    # cross (frame ankle center, rotates with pitch)
    B['X_cross']=[("ankle_cross_block", box(-14,14,-23,3,-12,12),RHO['steel'],"steel"),
                  ("ankle_pitch_pin", cyl(5,(0,-34,0),(0,14,0)),RHO['steel'],"steel")]
    # foot (frame ankle center)
    ft=[("foot_sole_plate_PA6CF", box(-60,160,-60,40,-70,-58),RHO['pa6cf'],"alu"),
        ("foot_sole_rubber", box(-60,160,-60,40,-72,-70),1.1,"dark"),
        ("foot_roll_upright_f", box(16,22,-20,0,-58,14),RHO['al'],"alu"),
        ("foot_roll_upright_r", box(-22,-16,-20,0,-58,14),RHO['al'],"alu"),
        ("foot_toe_bracket_lat", box(42,58,24,31,-58,8),RHO['al'],"alu"),
        ("foot_heel_bracket_med", box(-58,-42,-44,-37,-58,8),RHO['al'],"alu"),
        ("foot_ankle_hardstop_pads", box(40,60,-30,10,-58,-48),RHO['pa6cf'],"stop")]
    B['B5_foot']=ft
    return B
def _bar2d(p,q,w,y0,y1):
    p=np.array(p,float);q=np.array(q,float);d=q-p;L=np.linalg.norm(d);a=math.degrees(math.atan2(d[1],d[0]))
    b=box(0,L,y0,y1,-w/2,w/2)
    T=M4(Ry(-a),(p[0],0,p[1]))
    return place(b,T)
# ---------------- kinematics ----------------
def knee_crank_angle(theta_deg):
    K=np.array([0,-420.]);M=np.array(P['knee_M']);r1,r2,c=P['r1'],P['r2'],P['c']
    th=math.radians(theta_deg);R=K+r2*np.array([math.cos(P['psi0']-th),math.sin(P['psi0']-th)])
    C0=M+r1*np.array([math.cos(P['phi0']),math.sin(P['phi0'])])
    d=np.linalg.norm(R-M);a=(r1**2-c**2+d**2)/(2*d);h=math.sqrt(max(r1**2-a**2,0));e=(R-M)/d;n=np.array([-e[1],e[0]])
    sols=[M+a*e+h*n,M+a*e-h*n]
    # branch continuity: choose by tracking from 0
    return sols,R
_knee_cache={}
def knee_state(theta):
    # track branch from 0 in 1deg steps
    key=round(theta,3)
    if key in _knee_cache: return _knee_cache[key]
    M=np.array(P['knee_M']);r1=P['r1']
    prev=M+r1*np.array([math.cos(P['phi0']),math.sin(P['phi0'])])
    steps=np.linspace(0,theta,max(2,int(abs(theta))+2))
    for t in steps:
        sols,R=knee_crank_angle(t);C=min(sols,key=lambda s:np.linalg.norm(s-prev));prev=C
    phi=math.atan2(C[1]-M[1],C[0]-M[0])
    _knee_cache[key]=(C,R,phi);return C,R,phi
def ankle_solve(T_shank_foot_R, prevphi=None):
    """T_shank_foot_R: rotation of foot rel shank. returns crank angles (A,B) in x-z plane (atan2(z,x)) and rod endpoints in shank frame."""
    ank=np.array([0,0,-420.])
    res=[]
    for (cx,cz),r,Pf,yplane,dr in ((P['ankA'],P['rA'],P['foot_lat'],18.0,P['dirA']),(P['ankB'],P['rB'],P['foot_med'],-50.0,P['dirB'])):
        nphi=0.0 if dr>0 else math.pi
        A=ank+T_shank_foot_R@np.array(Pf)
        # rod length from neutral
        Pn=ank+np.array(Pf); tip0=np.array([cx+dr*r,yplane,cz]); L=np.linalg.norm(Pn-tip0)
        # find phi with |tip(phi)-A|=L ; tip=(cx+r cos, y, cz+r sin)
        phis=np.radians(np.linspace(-180,180,3601))
        tips=np.c_[cx+r*np.cos(phis),np.full_like(phis,yplane),cz+r*np.sin(phis)]
        f=np.linalg.norm(tips-A,axis=1)-L
        idx=np.where(np.sign(f[:-1])!=np.sign(f[1:]))[0]
        if len(idx)==0: res.append(None);continue
        cands=[phis[i]-f[i]*(phis[i+1]-phis[i])/(f[i+1]-f[i]) for i in idx]
        # choose closest to neutral (pi: crank pointing -x)
        ph=min(cands,key=lambda p:abs(math.remainder(p-nphi,2*math.pi)))
        tip=np.array([cx+r*math.cos(ph),yplane,cz+r*math.sin(ph)])
        res.append((ph,tip,A,L))
    return res
def pose_transforms(yaw=0,roll=0,pitch=0,knee=0,apitch=0,aroll=0):
    T={}
    T['B0_pelvis']=np.eye(4)
    T1=M4(Rz(yaw));T['B1_yaw']=T1
    T2=T1@M4(Rx(roll));T['B2_roll']=T2
    T3=T2@M4(Ry(pitch));T['B3_thigh']=T3
    C,R,phi=knee_state(knee)
    xm,zm=P['knee_M']
    Tc=T3@M4(t=(xm,0,zm))@M4(Ry(-math.degrees(phi-P['phi0'])))@M4(t=(-xm,0,-zm));T['C_knee']=Tc
    T4=T3@M4(Ry(knee),(0,0,-420));T['B4_shank']=T4
    Rf=Ry(apitch)@Rx(aroll)
    T['X_cross']=T4@M4(Ry(apitch),(0,0,-420))
    T['B5_foot']=T4@M4(Rf,(0,0,-420))
    an=ankle_solve(Rf)
    rods={}
    # knee rod in world
    Cw=T3@np.array([C[0],18.0,C[1],1]);Rw=T3@np.array([R[0],18.0,R[1]-0.0,1])
    # R is in thigh frame (knee rocker at angle) -> correct
    rods['rod_knee']=(Cw[:3],Rw[:3])
    for k,(tag,(cx,cz),nphi) in enumerate((("A",P['ankA'],0.0),("B",P['ankB'],math.pi))):
        s=an[k]
        if s is None: T['C_ankle_'+tag]=None;continue
        ph,tip,A,L=s
        T['C_ankle_'+tag]=T4@M4(t=(cx,0,cz))@M4(Ry(-math.degrees(math.remainder(ph-nphi,2*math.pi))))@M4(t=(-cx,0,-cz))
        rods['rod_ankle_'+tag]=((T4@np.r_[tip,1])[:3],(T4@np.r_[A,1])[:3])
    return T,rods,an
ROD_R=dict(rod_knee=5.0,rod_ankle_A=5.0,rod_ankle_B=5.0)
def rod_solid(name,p0,p1):
    return cyl(ROD_R[name],p0,p1)
