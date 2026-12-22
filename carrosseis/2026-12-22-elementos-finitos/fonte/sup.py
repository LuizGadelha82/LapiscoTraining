"""Superfície fina (com quebra de canto de 0,6 mm) só para os renders fotorrealistas."""
import gmsh,numpy as np,sys
from modelo import *
def sup(R,nerv=False,ch=.7):
    gmsh.initialize(); gmsh.option.setNumber('General.Terminal',0); o=gmsh.model.occ
    a=o.addBox(-B/2,0,0,B,L,T); b=o.addBox(-B/2,0,0,B,T,H); c,_=o.fuse([(3,a)],[(3,b)])
    p=o.addBox(-B/2,T-1,T-1,B,R+1,R+1); q=o.addCylinder(-B,T+R,T+R,2*B,0,0,R); f,_=o.cut([(3,p)],[(3,q)]); c,_=o.fuse(c,f)
    if nerv:
        P=[o.addPoint(-4,*v) for v in((T-1,T-1),(75,T-1),(75,T),(T,75),(T-1,75))]; l=[o.addLine(P[i],P[(i+1)%5]) for i in range(5)]
        e=o.extrude([(2,o.addPlaneSurface([o.addCurveLoop(l)]))],8,0,0); c,_=o.fuse(c,[x for x in e if x[0]==3])
    t=[(3,o.addCylinder(s*x,-1,z,0,T+2,0,DF/2)) for x,z in FUROS for s in(1,-1)]+[(3,o.addCylinder(0,YC,-1,0,0,T+2,DC/2))]
    c,_=o.cut(c,t); o.synchronize()
    bb=lambda k:np.array(gmsh.model.getBoundingBox(1,k))
    ed=[k for _,k in gmsh.model.getEntities(1) if abs(bb(k)[0])>B/2-.1 and abs(bb(k)[3]-bb(k)[0])<.1 and((bb(k)[1]>L-.1 and bb(k)[5]-bb(k)[2]>5) or(bb(k)[2]>H-.1 and bb(k)[4]-bb(k)[1]>5))]
    c=o.fillet([k for _,k in c],ed,[14.]); o.synchronize()
    if ch and not nerv:
        base=o.copy(c); o.synchronize()
        try:
            ed=[k for _,k in gmsh.model.getBoundary(c,combined=False,oriented=False,recursive=False) and gmsh.model.getEntities(1)]
            sel=[]
            for k in ed:
                x=bb(k); 
                if x[3]-x[0]>90 and 9<x[1]<T+R+1 and 9<x[2]<T+R+1 : continue
                sel.append(k)
            print('ed',len(sel))
        except Exception as e: print(e)
        o.remove(base,recursive=True); o.synchronize()
    gmsh.option.setNumber('Mesh.MeshSizeFromCurvature',64); gmsh.option.setNumber('Mesh.MeshSizeMax',4); gmsh.option.setNumber('Mesh.MeshSizeMin',.3)
    gmsh.model.mesh.generate(2); tag,xyz,_=gmsh.model.mesh.getNodes(); et,_,en=gmsh.model.mesh.getElements(2); gmsh.finalize()
    mp=np.zeros(int(tag.max())+1,int); mp[tag.astype(int)]=np.arange(len(tag)); return xyz.reshape(-1,3),mp[en[0].astype(int)].reshape(-1,3)
if __name__=='__main__':
    for n,a in dict(s3=(3,),s12=(12,),s12n=(12,True)).items():
        p,f=sup(*a); np.savez(n+'.npz',p=p,f=f); print(n,len(p),len(f))
