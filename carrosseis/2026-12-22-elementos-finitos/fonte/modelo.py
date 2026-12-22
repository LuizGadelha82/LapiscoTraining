"""Suporte em L: geometria (gmsh) + análise estática linear elástica 3D (scikit-fem, tetraedros quadráticos).
Unidades: mm, N, MPa. Caso HIPOTÉTICO. Meio modelo (simetria em x=0)."""
import numpy as np, gmsh, sys, time
from skfem import *
from skfem.models.elasticity import linear_elasticity, lame_parameters
from skfem.helpers import *
import pypardiso, scipy.sparse as sp
E,NU=210000.,0.3; F=1000.; B,L,H,T=100.,120.,120.,10.  # largura, balanço, altura, espessura
FUROS=[(30.,50.),(30.,95.)]; DF=11.; YC=90.; DC=14.; DP=34.
def malha(R=3.,h=6.,n=6,nervura=False,arq=None):
    gmsh.initialize(); gmsh.option.setNumber('General.Terminal',0); o=gmsh.model.occ
    a=o.addBox(0,0,0,B/2,L,T); b=o.addBox(0,0,0,B/2,T,H); c,_=o.fuse([(3,a)],[(3,b)])
    if R>0:   # filete interno: prisma menos cilindro
        p=o.addBox(0,T-1,T-1,B/2,R+1,R+1); q=o.addCylinder(-1,T+R,T+R,B/2+2,0,0,R)
        f,_=o.cut([(3,p)],[(3,q)]); c,_=o.fuse(c,f)
    if nervura:   # nervura central triangular, meia espessura no meio modelo
        P=[o.addPoint(0,*v) for v in((T-1,T-1),(75,T-1),(75,T),(T,75),(T-1,75))]
        l=[o.addLine(P[i],P[(i+1)%5]) for i in range(5)]; s=o.addPlaneSurface([o.addCurveLoop(l)])
        e=o.extrude([(2,s)],4,0,0); c,_=o.fuse(c,[x for x in e if x[0]==3])
    t=[(3,o.addCylinder(x,-1,z,0,T+2,0,DF/2)) for x,z in FUROS]+[(3,o.addCylinder(0,YC,-1,0,0,T+2,DC/2))]
    c,_=o.cut(c,t); 
    # arredonda cantos externos livres
    o.synchronize(); ed=[]
    for d,k in gmsh.model.getEntities(1):
        x0,y0,z0,x1,y1,z1=gmsh.model.getBoundingBox(d,k)
        if x0>B/2-.1 and ((y0>L-.1 and z1-z0>5) or (z0>H-.1 and y1-y0>5)): ed.append(k)
    c=o.fillet([k for _,k in c],ed,[14.]); o.synchronize()
    fil=[];fin=[];ext=[]
    for d,k in gmsh.model.getEntities(2):
        bb=gmsh.model.getBoundingBox(d,k); ty=gmsh.model.getType(d,k)
        if R>0 and ty=='Cylinder' and abs(bb[1]-T)<.1 and abs(bb[2]-T)<.1 and bb[4]<T+R+.1 and bb[5]<T+R+.1: fil.append(k)
        elif ty=='Cylinder' and bb[3]-bb[0]<13: fin.append(k)
        elif ty=='Cylinder' and bb[3]-bb[0]<14.5: ext.append(k)
    fd=gmsh.model.mesh.field; fs=[]
    def lim(sup,h0,d,cur=()):
        i=fd.add('Distance'); fd.setNumbers(i,'SurfacesList',sup); fd.setNumbers(i,'CurvesList',list(cur)); fd.setNumber(i,'Sampling',60)
        j=fd.add('Threshold'); [fd.setNumber(j,k,v) for k,v in dict(InField=i,SizeMin=h0,SizeMax=h,DistMin=d,DistMax=d+22).items()]; fs.append(j)
    if fil: lim(fil,1.5708*R/n,.3*R)
    if R==0:
        cur=[k for d,k in gmsh.model.getEntities(1) if np.allclose(np.array(gmsh.model.getBoundingBox(d,k))[[1,2,4,5]],T,atol=.01)]; lim([],6./n,.5,cur)
    if nervura:
        cur=[k for d,k in gmsh.model.getEntities(1) if gmsh.model.getBoundingBox(d,k)[3]<4.1 and gmsh.model.getBoundingBox(d,k)[0]>-.1 and (abs(gmsh.model.getBoundingBox(d,k)[4]-75)<.1 or abs(gmsh.model.getBoundingBox(d,k)[5]-75)<.1)]; lim([],2.,1.,cur)
    if fin: lim(fin,2.0,0)
    if ext: lim(ext,2.6,0)
    m=fd.add('Min'); fd.setNumbers(m,'FieldsList',fs); fd.setAsBackgroundMesh(m)
    for k in('MeshSizeExtendFromBoundary','MeshSizeFromPoints','MeshSizeFromCurvature'): gmsh.option.setNumber('Mesh.'+k,0)
    gmsh.option.setNumber('Mesh.Algorithm3D',10); gmsh.option.setNumber('General.NumThreads',4)
    gmsh.model.mesh.generate(3); gmsh.model.mesh.optimize('Netgen')
    tag,xyz,_=gmsh.model.mesh.getNodes(); et,_,en=gmsh.model.mesh.getElements(3); gmsh.finalize()
    mp=np.zeros(int(tag.max())+1,int); mp[tag.astype(int)]=np.arange(len(tag)); X=xyz.reshape(-1,3).T; C=mp[en[0].astype(int)].reshape(-1,4).T
    u=np.unique(C); r=np.zeros(X.shape[1],int); r[u]=np.arange(len(u)); return MeshTet(X[:,u],r[C])
def resolve(m):
    ib=Basis(m,ElementVector(ElementTetP2())); K=linear_elasticity(*lame_parameters(E,NU)).assemble(ib)
    top=m.facets_satisfying(lambda x:(abs(x[2]-T)<1e-6)&(x[0]**2+(x[1]-YC)**2<(DP/2)**2)&(x[1]>T+15),boundaries_only=True)
    fb=FacetBasis(m,ElementVector(ElementTetP2()),facets=top)
    A=Functional(lambda w:1.+0*w.x[0]).assemble(fb); f=LinearForm(lambda v,w:-(F/2/A)*v[2]).assemble(fb)
    X=ib.doflocs; comp=np.zeros(ib.N,int); 
    for i in range(3):
        for d in(ib.nodal_dofs[i::3] if ib.nodal_dofs.shape[0]>3 else ib.nodal_dofs[[i]],ib.edge_dofs[[i]]): comp[d.ravel()]=i
    bf=ib.get_dofs(m.boundary_facets()).all(); na=np.zeros(ib.N,bool); na[bf]=True
    furo=na&np.any([(np.hypot(X[0]-a,X[2]-b)<DF/2+.02)&(X[1]<T+.01) for a,b in FUROS],0)
    sim=(abs(X[0])<1e-6)&(comp==0); tras=na&(abs(X[1])<1e-6)&(comp==1)&~furo
    base=furo|sim; cont=tras.copy()     # contato unilateral com a parede: conjunto ativo
    for it in range(25):
        D=np.where(base|cont)[0]; I=np.setdiff1d(np.arange(ib.N),D); u=np.zeros(ib.N)
        u[I]=pypardiso.spsolve(K[I][:,I].tocsr(),f[I]); r=K@u-f
        novo=tras&((cont&(r>0))|(~cont&(u<-1e-9)))   # reação da parede só empurra (+y)
        if (novo!=cont).sum()<=max(2,.0005*tras.sum()): break
        cont=novo
    reac=r[comp==2][(furo)[comp==2]].sum()
    # tensão nos nós (vértices), média ponderada por volume
    q=Basis(m,ElementVector(ElementTetP2()),quadrature=(np.array([[0,1,0,0],[0,0,1,0],[0,0,0,1.]]),np.ones(4)/24))
    g=q.interpolate(u).grad; e=(g+np.swapaxes(g,0,1))/2; lam,mu=lame_parameters(E,NU); tr=e[0,0]+e[1,1]+e[2,2]
    s=2*mu*e; [s.__setitem__((i,i),s[i,i]+lam*tr) for i in range(3)]
    V=abs(np.linalg.det((m.p[:,m.t[1:]]-m.p[:,m.t[:1]]).transpose(2,0,1)))/6; S=np.zeros((3,3,m.p.shape[1])); W=np.zeros(m.p.shape[1])
    for k in range(4): np.add.at(W,m.t[k],V); [np.add.at(S[i,j],m.t[k],s[i,j,:,k]*V) for i in range(3) for j in range(3)]
    S/=W; vm=np.sqrt(.5*((S[0,0]-S[1,1])**2+(S[1,1]-S[2,2])**2+(S[2,2]-S[0,0])**2)+3*(S[0,1]**2+S[1,2]**2+S[0,2]**2))
    U=u[ib.nodal_dofs]; p1=np.linalg.eigvalsh(S.transpose(2,0,1))[:,2]
    return dict(p=m.p,t=m.t,U=U,vm=vm,p1=p1,it=it,reac=reac,ndof=ib.N,cont=cont.sum()/tras.sum())
def resumo(r,R,nome=''):
    p=r['p']; y,z=p[1],p[2]; lim=max(R,3)+T+2; fil=(y>T-.5)&(z>T-.5)&(y<lim)&(z<lim); k=np.where(fil)[0][r['vm'][fil].argmax()]; g=r['vm'].argmax()
    ponta=-r['U'][2].min()
    print(f"{nome:16s} elem={r['t'].shape[1]:7d} gdl={r['ndof']:7d} it={r['it']} reacZ={r['reac']:.1f} contato={r['cont']:.2f} | filete vm={r['vm'][k]:.2f} p1={r['p1'][k]:.2f} em {p[:,k].round(1)} | max global {r['vm'][g]:.2f} em {p[:,g].round(1)} | flecha {ponta:.4f}",flush=True)
if __name__=='__main__':
    t0=time.time(); R=float(sys.argv[1]); n=int(sys.argv[2]); h=float(sys.argv[3]); nv=len(sys.argv)>4
    r=resolve(malha(R,h,n,nv)); resumo(r,R,f'R{R:g} n{n}'+(' nerv' if nv else '')); np.savez(f'{"F" if len(sys.argv)>5 else "r"}_{R:g}_{n}{"_n" if nv else ""}.npz',**r); print('t',round(time.time()-t0,1))
