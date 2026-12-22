import json,sys
from cena import *
A=superficie(carrega(sys.argv[1])); Bm=superficie(carrega(sys.argv[2])); vm=float(A['vm'].max()); P={}
d=(1,1.25,.8)
def reg(k,f,pts): P[k]={n:[round(c,1) for c in f(X)] for n,X in pts.items()}
R=.5**.5
pts=dict(carga=(0,90,10),fil=(20,10.9,10.9),filE=(50,10.9,10.9),filD=(-50,10.9,10.9),h1=(30,10,95),h2=(-30,10,95),h3=(30,10,50),h4=(-30,10,50),ponta=(0,120,10),
 a0=(50,0,0),a1=(50,120,0),a2=(-50,120,0),b0=(50,0,120),b1=(50,10,120),c0=(50,0,0),t0=(50,10,106),larg0=(36,120,0),larg1=(-36,120,0))
reg('capa',cena(A,'i_capa.png',cam=(d,(6,36,48),70),modo='vm',vmax=vm),pts)
reg('s2',cena(A,'i_s2.png',cam=((1,2.2,.55),(4,40,68),96),modo='cad',cor='#d9dbde',linha='#141416'),pts)
reg('cad',cena(A,'i_cad.png',cam=(d,(0,52,62),122)),pts)
reg('malha',cena(A,'i_malha.png',cam=(d,(8,22,33),52),modo='malha',borda=1.8),pts)
fc=A.faces.reshape(-1,4)[:,1:]; X=A.points[fc]; l=(abs(X[:,:,0]-50)<1e-4).all(1); c=X.mean(1); q=np.where(l)[0]; j=q[np.argmin(np.hypot(c[q,1]-5.2,c[q,2]-6.4))]
reg('macro',cena(A,'i_macro.png',cam=((1,.35,.25),(50,11.5,9),8),modo='malha',tam=(480,420),borda=3.2),{**pts,'n0':X[j,0],'n1':X[j,1],'n2':X[j,2]})
reg('bc',cena(A,'i_bc.png',cam=(d,(0,45,72),105)),pts)
reg('faixa',cena(A,'i_faixa.png',cam=(d,(4,17,12),17),modo='vm',vmax=vm,tam=(1080,400)),pts)
reg('vm',cena(A,'i_vm.png',cam=(d,(0,45,78),105),modo='vm',vmax=vm),pts)
reg('u',cena(A,'i_u.png',cam=((1,.28,.16),(0,60,66),100),modo='u',desl=100,fantasma=True),pts)
reg('ga',cena(A,'i_ga.png',cam=(d,(0,40,52),86),modo='vm',vmax=vm,tam=(1080,900)),pts)
reg('gb',cena(Bm,'i_gb.png',cam=(d,(0,40,52),86),modo='vm',vmax=vm,tam=(1080,900)),pts)
reg('fim',cena(Bm,'i_fim.png',cam=((-1,1.25,.8),(0,45,80),112),cor='#d6006c',linha='#ffffff'),pts)
reg('fa',cena(A,'i_fa.png',cam=(d,(0,26,18),31),modo='vm',vmax=vm,tam=(1440,400)),pts)
reg('fb',cena(Bm,'i_fb.png',cam=(d,(0,26,18),31),modo='vm',vmax=vm,tam=(1440,400)),pts)
c2=(d,(0,52,62),122); cena(A,'i_m1.png',cam=c2,cor='#c6c9cd'); cena(A,'i_m2.png',cam=c2,modo='malha',borda=1.5)
# máscara por plano x=0: metade maciça, metade em malha
q=A.copy(); q['lado']=(q.points[:,0]>0).astype(float)
def meia(sinal,nome,**k): cena(A.clip('x' if sinal<0 else '-x',origin=(0,0,0)).extract_surface(),nome,cam=c2,**k)
meia(-1,'i_h1.png',modo='cad'); meia(1,'i_h2.png',modo='malha',borda=1.5)
z=Image.new('RGBA',(400,20)); 
for i in range(400): z.paste(tuple(int(255*v) for v in RAMPA(int(i/20)/19)),(i,0,i+1,20))
z.save('i_leg.png')
z=Image.new('RGBA',(400,20))
for i in range(400): z.paste(tuple(int(255*v) for v in CINZA(int(i/20)/19)),(i,0,i+1,20))
z.save('i_legu.png')
cena(A,'i_vmq.png',cam=c2,modo='vm',vmax=vm)
json.dump(P,open('pts.json','w')); print('vmax',vm)
