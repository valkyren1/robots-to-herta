import cadquery as cq
def Y(w): return w.rotate((0,0,0),(1,0,0),-90)
def Z(s): return cq.Workplane().add(s).rotate((0,0,0),(1,0,0),90)
cyl=lambda r,a,b,ri=0:(cq.Workplane().circle(r).circle(ri).extrude(b-a) if ri else cq.Workplane().circle(r).extrude(b-a)).translate((0,0,a))
v6=cq.importers.importStep('actuator8110_v6_assembly.step').solids().vals()
mount,stator,ring,mh_old,hub,cpl6,gear=[v6[i] for i in (0,3,4,5,6,8,10)]
B1=(-4.05,0.95); B2=(7.9,12.9)
# mount: 688 pockets -> 686 (13.1 x 5)
m=Z(mount).union(cyl(8.3,-4.0,13.0)).cut(cyl(4.5,-10,20))
for a,b in (B1,B2): m=m.cut(cyl(6.55,a-0.1,b+0.05))

import math
R0=31.5; W=4; A=24
sec=cq.Workplane().circle(R0+W/2).circle(R0-W/2).extrude(10).translate((0,0,-2))
wedge=cq.Workplane().polyline([(0,0),(60*math.cos(math.radians(-A/2)),60*math.sin(math.radians(-A/2))),(60*math.cos(math.radians(A/2)),60*math.sin(math.radians(A/2)))]).close().extrude(10).translate((0,0,-2))
kid=sec.intersect(wedge)
for a in (-A/2,A/2): kid=kid.union(cq.Workplane().circle(W/2).extrude(10).translate((R0*math.cos(math.radians(a)),R0*math.sin(math.radians(a)),-2)))
m=m.cut(kid)
brg=lambda a,b: cyl(6.5,a,b,3)
SH0=-11.0; SH1=SH0+58
shaft=cyl(3,SH0,SH1)
shim=cyl(4,-5.05,-4.05,3.1)
collar=cyl(6,-11.05,-5.05,3)
for a in (0,90):
    collar=collar.cut(cq.Workplane("XZ").circle(1.6).extrude(-7).translate((0,0,-8.05)).rotate((0,0,0),(0,0,1),a))
# magnet holder: printed cap glued on shaft end under collar, Ø6x2.5 magnet pocket
gear=gear.mirror('XZ',(0,37.3,0))
mh=cyl(7,-15.75,-10.1).cut(cyl(6.025,-11.1,-10.0)).cut(cyl(3.05,-15.8,-13.25))
spacer=cyl(4,12.95,15.25,3.1)
# coupling Ø32 flange, Ø16 hub, bore 8, 2x M4 set at 90°
YS=20.3
c=Z(cpl6)
for a in (0,90): c=c.cut(cq.Workplane("XZ").circle(2).extrude(-9).translate((0,0,YS)).rotate((0,0,0),(0,0,1),a))
slv=cyl(4,15.3,27.3,3).cut(cq.Workplane().box(0.8,3,13).translate((0,3.5,21.3)))
slv=slv.cut(cq.Workplane("XZ").circle(2).extrude(-6).translate((0,0,YS)).rotate((0,0,0),(0,0,1),90))
P={'mount_v7':m,'686ZZ_lower':brg(*B1),'686ZZ_upper':brg(*B2),'shaft_D6_L58':shaft,'shim_6.2x8x1':shim,
   'collar_FGDA_D6':collar,'magnet_holder_v7':mh,'spacer_6.2x8':spacer,'flange_coupling_8mm':c,'sleeve_AYHA_6x8x12':slv}
asm=cq.Assembly()
for n,s in [('stator',stator),('steel_ring',ring),('rotor_hub_cap',hub),('sun_1M12T_bore6',gear)]: asm.add(cq.Workplane().add(s),name=n)
out={}
for n,w in P.items(): out[n]=Y(w); asm.add(out[n],name=n)
asm.save('actuator8110_v7_assembly.step')
for n in ('mount_v7','magnet_holder_v7'): cq.exporters.export(out[n],n+'.step')
al={**{k:v.val() for k,v in out.items()},'stator':stator,'hub':hub,'gear':gear}
ks=list(al)
for i in range(len(ks)):
  for j in range(i+1,len(ks)):
    v=al[ks[i]].intersect(al[ks[j]]).Volume()
    if v>1e-2: print('INTERF',ks[i],ks[j],round(v,2))
print('ok')
