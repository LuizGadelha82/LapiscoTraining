import numpy as np, pyvista as pv, vtk
from PIL import Image
from matplotlib.colors import LinearSegmentedColormap
CINZA=LinearSegmentedColormap.from_list('u',['#e2e4e6','#8f9499','#2a2b2e'])
pv.OFF_SCREEN=True; vtk.vtkObject.GlobalWarningDisplayOff()
RAMPA=LinearSegmentedColormap.from_list('t',['#d3d5d8','#e6b8cf','#e874ab','#d6006c','#7d0044'])
def carrega(a): return dict(np.load(a))
def superficie(r):
    t=r['t'].T; f=np.vstack([t[:,[0,2,1]],t[:,[0,1,3]],t[:,[0,3,2]],t[:,[1,2,3]]]); s=np.sort(f,1)
    _,i,c=np.unique(s,axis=0,return_index=True,return_counts=True); f=f[i[c==1]]
    p=r['p'].T; f=f[~(abs(p[f][:,:,0])<1e-6).all(1)]
    # orientação para fora
    n=len(p); P=np.vstack([p,p*[-1,1,1]]); F=np.vstack([f,f[:,[0,2,1]]+n])
    U=r['U'].T; U=np.vstack([U,U*[-1,1,1]]); v=np.r_[r['vm'],r['vm']]
    m=pv.PolyData(P,np.c_[np.full(len(F),3),F].ravel()); m['vm']=v; m['U']=U
    return m.clean(tolerance=1e-7)
def cena(m,nome,cam=((1,1.25,.8),(0,48,56),92),modo='cad',cor='#c6c9cd',linha='#141416',tam=(1080,1350),vmax=None,desl=0,centro=None,fantasma=None,borda=1.6,niveis=20):
    p=pv.Plotter(off_screen=True,window_size=tam,lighting='none')
    for pos,i in(((2,1.2,3),.62),((-3,2,1),.22),((1,4,.5),.30)): p.add_light(pv.Light(position=np.array(pos)*500,focal_point=(0,0,0),light_type='scene light',intensity=i))
    g=m.copy(); 
    if desl: g.points=g.points+desl*g['U']
    s=g.compute_normals(split_vertices=True,feature_angle=28,consistent_normals=True,auto_orient_normals=True)
    kw=dict(smooth_shading=False,ambient=.42,diffuse=.72,specular=.0)
    kw['smooth_shading']=True
    if modo=='cad': p.add_mesh(s,color=cor,**kw)
    if modo=='malha': p.add_mesh(s,color='#dfe3e4',**kw); p.add_mesh(g,style='wireframe',color='#141416',line_width=borda,lighting=False)
    if modo in('vm','u'):
        q='vm' if modo=='vm' else 'mag'; s['mag']=np.linalg.norm(s['U'],axis=1)
        p.add_mesh(s,scalars=q,cmap=RAMPA if modo=='vm' else CINZA,clim=(0,vmax or s[q].max()),n_colors=niveis,interpolate_before_map=True,show_scalar_bar=False,smooth_shading=True,ambient=.66,diffuse=.42,specular=0)
    if modo!='malha': p.add_mesh(g.extract_feature_edges(28,manifold_edges=False,non_manifold_edges=False,boundary_edges=False),color=linha,line_width=2.6,lighting=False)
    if fantasma: p.add_mesh(m.extract_feature_edges(28,manifold_edges=False,non_manifold_edges=False,boundary_edges=False),color='#141416',line_width=3.2,lighting=False,opacity=.8)
    d,f,e=cam; d=np.array(d,float); d/=np.linalg.norm(d); f=np.array(f,float)
    p.camera.focal_point=f; p.camera.position=f+d*900; p.camera.up=(0,0,1); p.camera.parallel_projection=True; p.camera.parallel_scale=e; p.camera.clipping_range=(10,2500)
    im=p.screenshot(None,transparent_background=True,return_img=True,scale=2)
    Image.fromarray(im).resize(tam,Image.LANCZOS).save(nome)
    p.close(); k=tam[1]/2/e; rt=np.cross(-d,(0,0,1)); rt/=np.linalg.norm(rt); up=np.cross(rt,-d)
    return lambda X:(tam[0]/2+k*np.dot(np.array(X)-f,rt), tam[1]/2-k*np.dot(np.array(X)-f,up))
