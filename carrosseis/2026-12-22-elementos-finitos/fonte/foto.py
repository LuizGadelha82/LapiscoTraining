import mitsuba as mi, numpy as np, sys, pyvista as pv, time
from scipy.spatial import cKDTree
from matplotlib.colors import LinearSegmentedColormap
mi.set_variant('scalar_rgb'); T4=mi.ScalarTransform4f
from cena import superficie,carrega
JET=LinearSegmentedColormap.from_list('cae',['#0018d8','#0078ff','#00d2f0','#00d878','#9be800','#ffe600','#ff8c00','#f01000'])
def cor(p,res,vmax):
    d=np.load(res); q=np.c_[abs(p[:,0]),p[:,1:]]; dd,i=cKDTree(d['p'].T).query(q,k=4); w=1/(dd+.15); v=(d['vm'][i]*w).sum(1)/w.sum(1)
    c=JET(np.clip(np.floor(v/vmax*18)/17,0,1))[:,:3]; return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def malha(nome,bsdf,ang=28,attrs=None):
    a=np.load(nome+'.npz'); m=pv.PolyData(a['p'],np.c_[np.full(len(a['f']),3),a['f']].ravel())
    m=m.compute_normals(split_vertices=True,feature_angle=ang,consistent_normals=True,auto_orient_normals=True)
    P=np.array(m.points); F=m.faces.reshape(-1,4)[:,1:]; pr=mi.Properties(); pr['bsdf']=mi.load_dict(bsdf)
    M=mi.Mesh('s',len(P),len(F),props=pr,has_vertex_normals=True,has_vertex_texcoords=False)
    for k,v in (attrs(P) if attrs else {}).items(): M.add_attribute(k,v.shape[1] if v.ndim>1 else 1,v.ravel().astype(np.float32))
    q=mi.traverse(M); q['vertex_positions']=P.ravel().astype(np.float32); q['vertex_normals']=np.array(m.point_data['Normals']).ravel().astype(np.float32); q['faces']=F.ravel().astype(np.uint32); q.update(); return M
def aco(a=.22,r=(.60,.61,.63),b=None): return {'type':'twosided','bsdf':{'type':'roughconductor','distribution':'ggx','alpha_u':a,'alpha_v':b or a,'material':'none','specular_reflectance':{'type':'rgb','value':list(r)}}}
def luz(o,t,w,h,i): return {'type':'rectangle','to_world':T4().look_at(origin=o,target=t,up=[0,0,1])@T4().scale([w,h,1]),'emitter':{'type':'area','radiance':{'type':'rgb','value':i}}}
def cam(o,t,fov,W,H,spp): return {'type':'perspective','fov':fov,'fov_axis':'x','to_world':T4().look_at(origin=o,target=t,up=[0,0,1]),'film':{'type':'hdrfilm','width':W,'height':H,'rfilter':{'type':'gaussian'}},'sampler':{'type':'independent','sample_count':spp}}
def dif(c): return {'type':'twosided','bsdf':{'type':'diffuse','reflectance':{'type':'rgb','value':list(c)}}}
def cil(a,b,r,bs):
    return [{'type':'cylinder','p0':a,'p1':b,'radius':r,'bsdf':bs}]+[{'type':'disk','to_world':T4().look_at(origin=b,target=(np.array(b)*2-np.array(a)).tolist(),up=[1,0,.01])@T4().scale([r,r,1]),'bsdf':bs}]+[{'type':'disk','to_world':T4().look_at(origin=a,target=(np.array(a)*2-np.array(b)).tolist(),up=[1,0,.01])@T4().scale([r,r,1]),'bsdf':bs}]
def hexa(c,r,h,ax,bs):
    p=pv.Cylinder(center=c,direction=ax,radius=r,height=h,resolution=6).triangulate(); n='hx%d_%d_%d.obj'%tuple(c)
    F=p.faces.reshape(-1,4)[:,1:]+1
    open(n,'w').write(''.join('v %f %f %f\n'%tuple(x) for x in p.points)+''.join('f %d %d %d\n'%tuple(x) for x in F)); return {'type':'obj','filename':n,'face_normals':True,'bsdf':bs}
def cena(q,W,H,spp):
    S={'type':'scene','integrator':{'type':'path','max_depth':9}}; L=[]
    if q=='capa':
        def at(P):
            w=1/(1+np.exp((P[:,0]-2)/.5)); return {'vertex_color':cor(P,'r_3_6.npz',72.2),'vertex_peso':w.reshape(-1,1)}
        bs={'type':'blendbsdf','weight':{'type':'mesh_attribute','name':'vertex_peso'},'a':aco(.24),'b':{'type':'twosided','bsdf':{'type':'principled','roughness':.38,'specular':.45,'base_color':{'type':'mesh_attribute','name':'vertex_color'}}}}
        L+=[malha('s3',bs,attrs=at),luz([250,330,420],[0,40,40],150,110,[12,12,12.6]),luz([-420,300,160],[0,40,40],90,220,[9,9.4,10]),luz([60,520,30],[0,40,40],160,30,[3,3,3])]
        S['env']={'type':'constant','radiance':{'type':'rgb','value':[.035,.04,.06]}}
        S['cam']=cam([300,330,215],[-6,50,86],26,W,H,spp)
    if q=='parede':
        L+=[malha('s3',aco(.28)),{'type':'rectangle','to_world':T4().translate([0,-.2,0])@T4().rotate([1,0,0],-90)@T4().scale([1500,1500,1]),'bsdf':dif((.60,.42,.10))}]
        for x in(30,-30):
            for z in(50,95): L+=[hexa([x,14,z],9.5,7,[0,1,0],aco(.16,(.75,.76,.78)))]+cil([x,9.9,z],[x,11.2,z],12,aco(.2,(.7,.7,.72)))
        p=aco(.3,(.34,.35,.37)); L+=cil([0,90,-70],[0,90,16],6,aco(.18,(.7,.7,.72)))+cil([0,90,10.1],[0,90,12],13,aco(.2,(.7,.7,.72)))+[hexa([0,90,16.5],11,9,[0,0,1],aco(.16,(.75,.76,.78)))]
        L+=cil([0,90,-703],[0,90,-70],80,p)
        L+=[luz([420,420,520],[0,40,0],190,190,[11,10.6,10]),luz([-500,400,0],[0,60,-60],60,300,[2.2,2.4,2.8])]
        S['env']={'type':'constant','radiance':{'type':'rgb','value':[.22,.22,.24]}}
        S['cam']=cam([400,640,190],[34,6,-38],27,W,H,spp)
    if q=='fim':
        L+=[malha('s12n',aco(.2)),{'type':'rectangle','to_world':T4().translate([0,0,-.1])@T4().scale([3000,3000,1]),'bsdf':dif((.52,.045,.02))},
            luz([-300,260,520],[0,50,40],170,170,[12,11.8,11.5]),luz([500,300,140],[0,50,50],60,220,[4,4.2,4.6])]
        S['env']={'type':'constant','radiance':{'type':'rgb','value':[.35,.33,.33]}}
        S['cam']=cam([-300,430,300],[14,66,88],28.5,W,H,spp)
    for i,o in enumerate(L): S[f'o{i}']=o
    return mi.load_dict(S)
if __name__=='__main__':
    q,W,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); t=time.time(); im=mi.render(cena(q,W,W*5//4,spp),seed=int(sys.argv[4]) if len(sys.argv)>4 else 0)
    if len(sys.argv)>4: np.save(f'p_{q}_{sys.argv[4]}.npy',np.array(im))
    else: mi.util.write_bitmap(f'f_{q}.png',im)
    print(q,round(time.time()-t))
