# Min-cut cross-section of a net between two pad sets, all 4 copper layers + vias (raster, 4-connected => conservative)
# capacity units: grid h * copper thickness (outer 2oz=70um, inner 1oz=35um); via barrel pi*d*25um
import pcbnew,sys,json,math,numpy as np, shapely, time
from shapely.geometry import Polygon,Point,LineString
from shapely.ops import unary_union
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import maximum_flow, breadth_first_order
BOARD=sys.argv[1]; H=float(sys.argv[2]) if len(sys.argv)>2 else 0.15
b=pcbnew.LoadBoard(BOARD)
def mm(v): return (v.x/1e6-100,v.y/1e6-100)
def shp(sp):
    out=[]
    for i in range(sp.OutlineCount()):
        o=sp.Outline(i); pts=[mm(o.CPoint(k)) for k in range(o.PointCount())]
        if len(pts)<3: continue
        g=Polygon(pts)
        for h in range(sp.HoleCount(i)):
            hh=sp.Hole(i,h); g=g.difference(Polygon([mm(hh.CPoint(k)) for k in range(hh.PointCount())]))
        out.append(g.buffer(0))
    return out
LAYS=[('F.Cu',pcbnew.F_Cu,70),('In1.Cu',pcbnew.In1_Cu,70),('In2.Cu',pcbnew.In2_Cu,70),('B.Cu',pcbnew.B_Cu,70)]  # v16: 2oz all layers
FP={f.GetReference():f for f in b.GetFootprints()}
def netcopper(net,L):
    g=[]
    for z in b.Zones():
        if z.GetIsRuleArea() or z.GetNetname()!=net or not z.IsOnLayer(L): continue
        g+=shp(z.GetFilledPolysList(L))
    for t in b.GetTracks():
        if t.GetNetname()!=net or t.GetClass()=='PCB_VIA': continue
        if t.GetLayer()==L: g.append(LineString([mm(t.GetStart()),mm(t.GetEnd())]).buffer(t.GetWidth()/2e6,cap_style=1))
    for f in b.GetFootprints():
        for p in f.Pads():
            if p.GetNetname()==net and p.IsOnLayer(L) and p.FlashLayer(L): g+=shp(p.GetEffectivePolygon(L))
    return unary_union(g)
def vias(net):
    out=[]
    for t in b.GetTracks():
        if t.GetClass()=='PCB_VIA' and t.GetNetname()==net: out.append((mm(t.GetPosition()),t.GetWidth(pcbnew.F_Cu)/2e6,t.GetDrillValue()/1e6))
    for f in b.GetFootprints():   # plated pad holes (FET thermal vias, wire pads) are vertical conductors too
        for p in f.Pads():
            if p.GetNetname()==net and p.GetAttribute()==pcbnew.PAD_ATTRIB_PTH and p.GetDrillSize().x>0:
                out.append((mm(p.GetPosition()),max(p.GetSize().x,p.GetDrillSize().x)/2e6,p.GetDrillSize().x/1e6))
    return out
def padset(spec,net):
    g=[]
    for ref in spec:
        for p in FP[ref].Pads():
            if p.GetNetname()==net:
                L=pcbnew.F_Cu if p.IsOnLayer(pcbnew.F_Cu) else pcbnew.B_Cu
                g+=shp(p.GetEffectivePolygon(L))
    return unary_union(g)
def padlayers(spec,net):
    out=set()
    for ref in spec:
        for p in FP[ref].Pads():
            if p.GetNetname()!=net: continue
            for i,(ln,L,th) in enumerate(LAYS):
                if p.IsOnLayer(L) and p.FlashLayer(L): out.add(i)
            if p.GetAttribute()==pcbnew.PAD_ATTRIB_PTH and p.GetDrillSize().x>0: out=set(range(len(LAYS)))
    return out
xs=np.arange(-1,101.5,H)+H/2; ys=np.arange(-1,71.5,H)+H/2; X,Y=np.meshgrid(xs,ys); NX=len(xs); NY=len(ys); N=NX
cache={}
DBG=None
PADBUF=1.0
def masks(net):
    if net in cache: return cache[net]
    m=[shapely.contains_xy(netcopper(net,L),X,Y) for _,L,_ in LAYS]
    cache[net]=m; return m
def ipc(w,ext):  # IPC-2221, dT=20C
    if w<=0: return 0.0
    oz=2.0; k=0.048 if ext else 0.024
    return k*20**0.44*(w/0.0254*oz*1.378)**0.725
def via_amp(n,drill=0.3):  # barrel: width pi*d, 25um (~0.7oz) plating, internal-k (conservative), IPC-2221 estimate
    w=math.pi*drill; return n*0.024*20**0.44*(w/0.0254*0.7*1.378)**0.725
def mincut(net,src,dst,thick_src_all=True,conn8=False):
    M=masks(net); V=vias(net); A=padset(src,net); B=padset(dst,net)
    SL=padlayers(src,net); DL=padlayers(dst,net)
    nL=len(LAYS); cell=NX*NY
    # node ids: layer l cell c: in=2*(l*cell+c), out=in+1 ; via k: base=2*nL*cell+2k ; S,T last
    nv=len(V); S=2*nL*cell+2*nv; T=S+1
    rows=[];cols=[];caps=[]
    BIG=10**7
    def add(u,v,c): rows.append(u); cols.append(v); caps.append(c)
    for l,(ln,L,th) in enumerate(LAYS):
        m=M[l].ravel(); idx=np.nonzero(m)[0]
        base=2*l*cell
        rows.append(base+2*idx); cols.append(base+2*idx+1); caps.append(np.full(len(idx),th))
        col=np.arange(cell)%N
        for d in ((1,N,N+1,N-1) if conn8 else (1,N)):
            if d==1: ok=m[:-1]&m[1:]&(col[:-1]!=N-1)
            elif d==N: ok=m[:-N]&m[N:]
            elif d==N+1: ok=m[:-N-1]&m[N+1:]&(col[:-N-1]!=N-1)
            else: ok=m[:-N+1]&m[N-1:]&(col[:-N+1]!=0)
            u=np.nonzero(ok)[0]; v=u+d
            rows+= [base+2*u+1, base+2*v+1]; cols+=[base+2*v, base+2*u]; caps+=[np.full(len(u),BIG)]*2
    def cells_in(g):
        mk=shapely.contains_xy(g,X,Y).ravel(); return np.nonzero(mk)[0]
    for k,(c,r,dr) in enumerate(V):
        ci=cells_in(Point(c).buffer(max(r,H*0.75)))
        vin=2*nl_cell+2*k if False else 2*nL*cell+2*k
        rows.append(np.array([vin])); cols.append(np.array([vin+1])); caps.append(np.array([int(math.pi*dr/H*25)]))
        for l in range(nL):
            m=M[l].ravel(); cc=ci[m[ci]]
            base=2*l*cell
            rows+=[base+2*cc+1, np.full(len(cc),vin+1)]; cols+=[np.full(len(cc),vin), base+2*cc]; caps+=[np.full(len(cc),BIG)]*2
    ca=cells_in(A.buffer(0.3 if src[0].startswith('J') else PADBUF)); cb=cells_in(B.buffer(PADBUF))
    for l in range(nL):
        m=M[l].ravel(); base=2*l*cell
        a=ca[m[ca]]; bb=cb[m[cb]]
        # rev2b fix: inject source/sink only on the copper layers the pad actually exists on.
        # (rev2 bug: thick_src_all injected J5-J11 wire pads, which are F.Cu-only SMD, into all 4 layers)
        if l in SL: rows.append(np.full(len(a),S)); cols.append(base+2*a); caps.append(np.full(len(a),BIG))
        if l in(0,3): rows.append(base+2*bb+1); cols.append(np.full(len(bb),T)); caps.append(np.full(len(bb),BIG))
    r=np.concatenate([np.atleast_1d(x) for x in rows]).astype(np.int32); c=np.concatenate([np.atleast_1d(x) for x in cols]).astype(np.int32); cp=np.concatenate([np.atleast_1d(x) for x in caps]).astype(np.int32)
    G=coo_matrix((cp,(r,c)),shape=(T+1,T+1)).tocsr(); G.sum_duplicates()
    res=maximum_flow(G,S,T)
    F=res.flow.tocsr()
    R=(G-F); R.data=np.maximum(R.data,0)
    # residual includes reverse flow edges: F^T positive parts
    Ft=(-F).copy(); Ft.data=np.maximum(Ft.data,0)
    R=R+Ft; R.eliminate_zeros()
    reach=np.zeros(T+1,bool); reach[breadth_first_order(R,S,directed=True,return_predecessors=False)]=True
    out={}
    tot=0
    for l,(ln,L,th) in enumerate(LAYS):
        base=2*l*cell; ii=np.arange(cell)
        cut=reach[base+2*ii]&~reach[base+2*ii+1]&M[l].ravel()
        w=cut.sum()*H; out[ln]=round(float(w),2)
        tot+=ipc(w,ln in('F.Cu','B.Cu'))
        if DBG is not None: DBG.append((ln,M[l],cut.reshape(NY,NX)))
        if cut.sum():
            yy,xx=np.nonzero(cut.reshape(NY,NX)); out[ln+'_at']=(round(float(xs[xx].mean()),1),round(float(ys[yy].mean()),1))
    vk=[k for k in range(nv) if reach[2*nL*cell+2*k] and not reach[2*nL*cell+2*k+1]]
    out['vias_in_cut']=len(vk); tot+=via_amp(len(vk))
    out['flow_units']=int(res.flow_value); out['est_A']=round(tot,1)
    return out
def mincut2(net,src,dst,thick_src_all=True):
    a=mincut(net,src,dst,thick_src_all,False); c=mincut(net,src,dst,thick_src_all,True)
    out={}
    for ln,_,_ in LAYS:
        if a[ln] or c[ln]: out[ln]=[a[ln],c[ln]]
        if a.get(ln+'_at'): out[ln+'_at']=a[ln+'_at']
    out['vias_in_cut']=[a['vias_in_cut'],c['vias_in_cut']]
    out['est_A']=round(math.sqrt(float(a['est_A'])*float(c['est_A'])),1)
    out['est_A_4conn']=round(float(a['est_A']),1); out['est_A_8conn']=round(float(c['est_A']),1)
    return out
PATHS=[('VIN J5->Q7+Q8 src','VIN',['J5'],['Q7','Q8']),
 ('VBUS Q7Q8->Q1','VBUS',['Q7','Q8'],['Q1']),('VBUS Q7Q8->Q3','VBUS',['Q7','Q8'],['Q3']),('VBUS Q7Q8->Q5','VBUS',['Q7','Q8'],['Q5']),
 ('GND J6->RS1','GND',['J6'],['RS1']),('GND J6->RS2','GND',['J6'],['RS2']),('GND J6->Q6','GND',['J6'],['Q6']),
 ('SH_A RS1->Q2','SH_A',['RS1'],['Q2']),('SH_B RS2->Q4','SH_B',['RS2'],['Q4']),
 ('PH_A J7->Q1','PH_A',['J7'],['Q1']),('PH_A J7->Q2','PH_A',['J7'],['Q2']),('PH_B J8->Q3','PH_B',['J8'],['Q3']),('PH_B J8->Q4','PH_B',['J8'],['Q4']),('PH_C J9->Q5','PH_C',['J9'],['Q5']),('PH_C J9->Q6','PH_C',['J9'],['Q6']),
 ('VBUS bar A->C (Q1->Q5)','VBUS',['Q1'],['Q5']),('VBUS bar A->B (Q1->Q3)','VBUS',['Q1'],['Q3']),('GND RS1->Q6','GND',['RS1'],['Q6']),('GND RS2->Q6','GND',['RS2'],['Q6'])]
if len(sys.argv)>4 and sys.argv[4]=='v13':
    PATHS=[(n.replace('Q7Q8','J5'),net,(['J5'] if s==['Q7','Q8'] else s),d) for n,net,s,d in PATHS if net!='VIN']
if len(sys.argv)>4 and sys.argv[4]=='v15b':
    PATHS=[(n.replace('Q7Q8','J5'),net,(['J5'] if s==['Q7','Q8'] else s),d) for n,net,s,d in PATHS if net!='VIN']
    PATHS+=[('BRK_SW Q9->J11','BRK_SW',['J11'],['Q9']),('GND J6->Q9 src','GND',['J6'],['Q9']),('VBUS J5->J10','VBUS',['J5'],['J10']),('VBUS J10->D4','VBUS',['J10'],['D4'])]
if len(sys.argv)>4 and sys.argv[4]=='v16':
    PATHS=[('VBUS J5->Q1','VBUS',['J5'],['Q1']),('VBUS J5->Q3','VBUS',['J5'],['Q3']),('VBUS J5->Q5','VBUS',['J5'],['Q5']),
     ('GND J6->RS1','GND',['J6'],['RS1']),('GND J6->RS2','GND',['J6'],['RS2']),('GND J6->Q6','GND',['J6'],['Q6']),
     ('SH_A RS1->Q2','SH_A',['RS1'],['Q2']),('SH_B RS2->Q4','SH_B',['RS2'],['Q4']),
     ('PH_A J7->Q1','PH_A',['J7'],['Q1']),('PH_A J7->Q2','PH_A',['J7'],['Q2']),('PH_B J8->Q3','PH_B',['J8'],['Q3']),('PH_B J8->Q4','PH_B',['J8'],['Q4']),('PH_C J9->Q5','PH_C',['J9'],['Q5']),('PH_C J9->Q6','PH_C',['J9'],['Q6']),
     ('BRK_SW J11->Q9','BRK_SW',['J11'],['Q9']),('GND J6->Q9 src','GND',['J6'],['Q9']),('VBUS J5->J10','VBUS',['J5'],['J10']),('BRK_SW J11->D4','BRK_SW',['J11'],['D4'])]
if __name__=='__main__':
    sel=sys.argv[3] if len(sys.argv)>3 else ''
    allr={}
    for name,net,s,d in PATHS:
        if sel and sel not in name: continue
        o=mincut2(net,s,d, thick_src_all=s[0].startswith('J')); allr[name]=o; print(name,o,flush=True)
    if sel and '--img' in sys.argv:
        import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
        for name,net,s_,d in PATHS:
            if sel not in name: continue
            DBG=[]; globals()['DBG']=DBG; mincut(net,s_,d,thick_src_all=s_[0].startswith('J'))
            fig,axs=plt.subplots(1,4,figsize=(28,7))
            for ax,(ln,m,c) in zip(axs,DBG):
                img=np.zeros((NY,NX,3)); img[m]=(0.7,0.7,0.9); img[c]=(1,0,0)
                ax.imshow(img,extent=(-1,101.5,71.5,-1)); ax.set_title(ln); ax.grid(True,lw=0.3)
            plt.tight_layout(); fn='/tmp/cut_'+name.split('(')[0].strip().replace(' ','_').replace('>','')+'.png'; plt.savefig(fn,dpi=60); print(fn)
    if not sel: json.dump(allr,open(BOARD.replace('.kicad_pcb','_mincut.json'),'w'),indent=1)
