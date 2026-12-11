import cadquery as cq, math
m=1;z=12;pa=math.radians(20)
rp=m*z/2;rb=rp*math.cos(pa);ra=rp+m;rf=rp-1.25*m
def inv(a): return math.tan(a)-a
# half tooth angle at pitch
ht=math.pi/(2*z)
pts=[]
N=12
def flank(sign):
    out=[]
    for i in range(N+1):
        r=rb+(ra-rb)*i/N
        a=math.acos(rb/r)
        th=ht+inv(pa)-inv(a)
        out.append((r*math.cos(sign*th),r*math.sin(sign*th)))
    return out
L=flank(-1);R=flank(1)
prof=[]
for k in range(z):
    c=2*math.pi*k/z
    rot=lambda p:(p[0]*math.cos(c)-p[1]*math.sin(c),p[0]*math.sin(c)+p[1]*math.cos(c))
    thb=ht+inv(pa)
    prof.append(rot((rf*math.cos(-thb),rf*math.sin(-thb))))
    prof+= [rot(p) for p in L]
    prof+= [rot(p) for p in reversed(R)]
    prof.append(rot((rf*math.cos(thb),rf*math.sin(thb))))
g=cq.Workplane("XY").polyline(prof).close().extrude(18)
g=g.cut(cq.Workplane("XY").circle(3.0).extrude(18))
for ang in (0,90):
    h=cq.Workplane("YZ").workplane(offset=0).center(0,12).circle(1.65).extrude(8)
    g=g.cut(h.rotate((0,0,0),(0,0,1),ang))
cq.exporters.export(g,"sun_1M12T_bore6.step")
bb=g.val().BoundingBox();print(bb.xlen,bb.zlen,g.val().isValid())
