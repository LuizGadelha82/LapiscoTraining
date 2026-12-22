import json,sys
from cena import *
from matplotlib.colors import LinearSegmentedColormap,ListedColormap
J8=['#0018d8','#0078ff','#00d2f0','#00d878','#9be800','#ffe600','#ff8c00','#f01000']
JET=LinearSegmentedColormap.from_list('c',J8); N=9; JB=ListedColormap([JET(i/(N-1)) for i in range(N)])
PT={}
def plot(tam): 
    p=pv.Plotter(off_screen=True,window_size=tam,lighting='none')
    for q,i in(((2,1.2,3),.55),((-3,2,1),.25),((1,4,.5),.30)): p.add_light(pv.Light(position=np.array(q)*500,focal_point=(0,0,0),light_type='scene light',intensity=i))
    return p
def fecha(p,nome,cam,tam,pts={},persp=0):
    d,f,e=cam; d=np.array(d,float); d/=np.linalg.norm(d); f=np.array(f,float); c=p.camera
    c.focal_point=f; c.up=(0,0,1)
    if persp: D=e/np.tan(np.radians(persp/2)); c.position=f+d*D; c.view_angle=persp; c.parallel_projection=False; c.clipping_range=(5,D*3)
    else: c.position=f+d*900; c.parallel_projection=True; c.parallel_scale=e; c.clipping_range=(10,2500)
    im=p.screenshot(None,transparent_background=True,return_img=True,scale=2); Image.fromarray(im).resize(tam,Image.LANCZOS).save(nome+'.png'); p.close()
    r=np.cross(-d,(0,0,1)); r/=np.linalg.norm(r); u=np.cross(r,-d); o={}
    for k,X in pts.items():
        v=np.array(X,float)-f; s=tam[1]/2/e
        if persp: s=s*D/(D-v@d)
        o[k]=(round(tam[0]/2+s*(v@r),1),round(tam[1]/2-s*(v@u),1))
    PT[nome]=o
MAT=dict(ambient=.62,diffuse=.45,specular=0)
def ar(p,g,w=2.6,c='#101418'): p.add_mesh(g.extract_feature_edges(28,manifold_edges=False,non_manifold_edges=False,boundary_edges=False),color=c,line_width=w,lighting=False)
def res(p,m,q='vm',vmax=1,malha=.9,desl=0,edges=True):
    g=m.copy(); g['mag']=np.linalg.norm(g['U'],axis=1)
    if desl: g.points=g.points+desl*g['U']
    s=g.compute_normals(split_vertices=True,feature_angle=28,consistent_normals=True,auto_orient_normals=True)
    p.add_mesh(s,scalars=q,cmap=JB,clim=(0,vmax),n_colors=N,interpolate_before_map=True,show_scalar_bar=False,smooth_shading=True,**MAT)
    if malha: p.add_mesh(g,style='wireframe',color='#101418',line_width=malha,opacity=.35,lighting=False)
    if edges: ar(p,g)
    return g
A=superficie(carrega('r_3_6.npz')); B12=superficie(carrega('r_12_10.npz')); Bn=superficie(carrega('r_12_10_n.npz')); VM=float(A['vm'].max()); UM=float(np.linalg.norm(A['U'],axis=1).max())
def mx(m): i=m['vm'].argmax(); q=m.points[i].copy(); return q
q=sys.argv[1:]
if 'malha' in q:
    r=carrega('r_3_2.npz'); X=np.c_[r['p'],r['p']*[[-1],[1],[1]]]; n=r['p'].shape[1]; t=np.c_[r['t'],r['t'][[1,0,2,3]]+n].T
    P=X.T[t]; c=P.mean(1); k=np.clip((c[:,1]-34)/86,0,1)**1.3
    rng=np.random.default_rng(3); e=c.copy(); e[:,1]+=k*62; e[:,0]*=1+k*.75; e[:,2]+=k*(c[:,2]-5)*5+k*rng.uniform(-9,16,len(k))
    keep=rng.random(len(k))>.72*np.clip(k*2,0,1); P=P[keep]; c=c[keep]; e=e[keep]; k=k[keep]
    P=e[:,None]+(P-c[:,None])*(1-.12*(k>0)[:,None,None])
    F=np.array([[0,2,1],[0,1,3],[0,3,2],[1,2,3]]); g=pv.PolyData(P.reshape(-1,3),np.c_[np.full(len(P)*4,3),(np.arange(len(P))[:,None,None]*4+F).reshape(-1,3)].ravel())
    p=plot((1080,1350)); p.add_mesh(g,color='#5fd6e6',ambient=.35,diffuse=.8,specular=0); p.add_mesh(g,style='wireframe',color='#06262e',line_width=1.7,lighting=False)
    fecha(p,'w_malha',((1.25,1.1,.75),(-6,64,46),92),(1080,1350),persp=28)
if 'bc' in q:
    p=plot((1080,1350)); s=A.compute_normals(split_vertices=True,feature_angle=28); p.add_mesh(s,color='#b9c2ca',smooth_shading=True,**MAT); ar(p,A)
    for x in(30,-30):
        for z in(50,95):
            for a in np.linspace(0,2*np.pi,8,endpoint=False):
                for y in(9.5,): 
                    b=np.array([x+5.5*np.cos(a),y+.5,z+5.5*np.sin(a)]); d=np.array([np.cos(a),0,np.sin(a)]); p.add_mesh(pv.Cone(center=b+d*3+[0,1,0],direction=-d,height=6,radius=1.9,resolution=16),color='#00a651',ambient=.6,diffuse=.5)
    for a in np.linspace(0,2*np.pi,10,endpoint=False):
        b=np.array([13*np.cos(a),90+13*np.sin(a),10]); p.add_mesh(pv.Arrow(start=b+[0,0,34],direction=(0,0,-1),scale=34,tip_length=.28,tip_radius=.075,shaft_radius=.026),color='#d400c8',ambient=.65,diffuse=.45)
    fecha(p,'w_bc',((-1,1.7,.62),(0,50,58),100),(1080,1350),dict(f=(0,90,46),a=(30,10,95),m=(-50,60,5)))
if 'corte' in q:
    d=carrega('r_3_6.npz'); t=d['t'].T; f=np.vstack([t[:,x] for x in([0,1,2],[0,1,3],[0,2,3],[1,2,3])]); f=f[(abs(d['p'].T[f][:,:,0])<1e-6).all(1)]
    g=pv.PolyData(d['p'].T.copy(),np.c_[np.full(len(f),3),f].ravel()); g['vm']=d['vm']; g['U']=d['U'].T; g['mag']=np.linalg.norm(g['U'],axis=1); g=g.clean()
    for n,sc,v,de in(('w_c2','vm',VM,0),):
        h=g.copy(); h.points=h.points+de*h['U']; p=plot((1080,860)); p.add_mesh(h,scalars=sc,cmap=JB,clim=(0,v),n_colors=N,interpolate_before_map=True,show_scalar_bar=False,lighting=False); p.add_mesh(h,style='wireframe',color='#101418',line_width=2.2,opacity=.55,lighting=False)
        p.add_mesh(h.extract_feature_edges(180,boundary_edges=True,feature_edges=False,manifold_edges=False),color='#ffffff',line_width=3,lighting=False); fecha(p,n,((1,0,0),(0,26,15),19.5),(1080,860))
if 'vm' in q:
    p=plot((1080,1350)); res(p,A,vmax=VM); fecha(p,'w_vm',((.62,1.45,.95),(8,56,50),118),(1080,1350),dict(mx=mx(A),mxm=mx(A)*[-1,1,1],mn=(-36,10,112)),persp=30)
if 'u' in q:
    p=plot((1080,860))
    for k in(0,50,100,150): 
        g=A.copy(); g['U']=g['U']*k/150
        res(p,g,'mag',UM,malha=0,desl=150)
    fecha(p,'w_u',((1,0,0),(0,64,4),53),(1080,860),dict(p0=(0,120,10),p1=np.array([0,120,10])+150*A['U'][A.find_closest_point((0,120,10))]))
if 'tri' in q:
    for n,m in(('w_t1',A),('w_t2',B12),('w_t3',Bn)):
        p=plot((1080,470)); res(p,m,vmax=VM,malha=0); fecha(p,n,((1.1,1.15,.72),(0,46,42),62),(1080,470),dict(mx=mx(m),mxm=mx(m)*[-1,1,1]),persp=22); print(n,m['vm'].max(),mx(m))
    # vista da nervura por baixo do máximo
json.dump(PT,open('w_%s.json'%q[0],'w')); print(q,VM,UM,PT)
