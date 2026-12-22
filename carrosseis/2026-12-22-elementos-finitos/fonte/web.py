import json,glob,math
P={}; [P.update(json.load(open(f))) for f in glob.glob('w_*.json')]
N=9; J8=['#0018d8','#0078ff','#00d2f0','#00d878','#9be800','#ffe600','#ff8c00','#f01000']
def jet(x):
    k=min(int(x*7),6); f=x*7-k; h=lambda c:[int(c[i:i+2],16) for i in(1,3,5)]; return 'rgb(%d,%d,%d)'%tuple(round(a+(b-a)*f) for a,b in zip(h(J8[k]),h(J8[k+1])))
css=''.join(f"@font-face{{font-family:{f};font-weight:{w};src:url(fonts/{n}-latin-{w}-normal.woff2)}}" for f,n in(('B','barlow'),('C','barlow-semi-condensed')) for w in(400,500,600))+'''
body{margin:0;font-family:B}.slide{position:relative;width:1080px;height:1350px;overflow:hidden;color:#0f1418;background:#f4f6f8}.w{color:#fff}.slide>*{position:absolute;margin:0}
h2{font-family:C;font-weight:600;font-size:100px;line-height:.96;letter-spacing:-.022em}p{font-size:42px;line-height:1.28}.l{font-size:34px;line-height:1.2}b{font-weight:600}svg{left:0;top:0}svg text{font-family:B;font-size:34px}'''
VP='background:linear-gradient(#8fa9c6,#f3f7fb 78%)'
def tx(x,y,w,s,c='',st=''): return f'<p class="{c}" style="left:{x}px;top:{y}px;width:{w}px;{st}">{s}</p>'
def h(x,y,s,fs=100,st=''): return f'<h2 style="left:{x}px;top:{y}px;font-size:{fs}px;{st}">{s}</h2>'
def im(n,x,y,w,hh,st=''): return f'<img src="{n}" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;{st}">'
def svg(c): return f'<svg width=1080 height=1350>{c}</svg>'
def leg(x,y,vm,u,ch=46,dec=0,cor='#0f1418'):
    f=lambda v:f'{v:.{dec}f}'.replace('.',','); o=''
    for i in range(N): o+=f'<rect x="{x}" y="{y+i*ch}" width="44" height="{ch}" fill="{jet((N-1-i)/(N-1))}" stroke="#0f1418" stroke-width="1.5"/>'
    for i in range(0,N+1,1): o+=f'<text x="{x+58}" y="{y+i*ch+11}" fill="{cor}" style="font-size:32px">{f(vm*(N-i)/N)}</text>' 
    return o
def L(*a,c='#0f1418',w=3,d=''): return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x,y in a)}" fill="none" stroke="{c}" stroke-width="{w}" {d}/>'
def tri(cx,cy,d,s=62):
    import numpy as np; d=np.array(d,float); d/=np.linalg.norm(d); r=np.cross(-d,(0,0,1)); r/=np.linalg.norm(r); u=np.cross(r,-d); o=''
    for e,c,n in(((1,0,0),'#e01818','X'),((0,1,0),'#0a9a3c','Y'),((0,0,1),'#1540e0','Z')):
        e=np.array(e); x,y=cx+s*(e@r),cy-s*(e@u); o+=L((cx,cy),(x,y),c=c,w=7)+f'<text x="{cx+1.42*s*(e@r)-10:.0f}" y="{cy-1.42*s*(e@u)+11:.0f}" fill="{c}" font-weight="600">{n}</text>'
    return o
S=[]; add=lambda c,st,*b:S.append(f'<section class="slide {c}" style="{st}">{"".join(b)}</section>')
add('w','background:#0b0d12',im('foto_capa.jpg',0,0,1080,1350),h(72,76,'Como um computador<br>consegue prever onde<br>uma peça vai quebrar?',106))
add('','background:#c08a22',im('foto_parede.jpg',0,0,1080,1350),h(66,76,'Parece<br>robusta',132),tx(72,365,390,'Aço de 10 mm e quatro parafusos seguram cerca de 100 kg.'),tx(72,1080,340,'<b>Onde ela sofre mais? E como saber antes de fabricar?</b>','','color:#000'))
# 3: desenho técnico, 1º diedro
k=3.55; W='#ffffff'; x0,y0=150,370
fx=lambda x:x0+(x+50)*k; fz=lambda z:y0+(120-z)*k; sx=lambda y:x0+100*k+95+y*k; ty=lambda y:y0+120*k+75+y*k; r=14*k
o=f'<path d="M{fx(-50)} {fz(0)}V{fz(106)}A{r} {r} 0 0 1 {fx(-36)} {fz(120)}H{fx(36)}A{r} {r} 0 0 1 {fx(50)} {fz(106)}V{fz(0)}Z" fill="none" stroke="{W}" stroke-width="5"/>'+L((fx(-50),fz(10)),(fx(50),fz(10)),c=W,w=5)+L((fx(-50),fz(13)),(fx(50),fz(13)),c=W,w=1.5)
ce=lambda x,y,q:L((x-q,y),(x+q,y),c=W,w=1.6,d='stroke-dasharray="16 5 4 5"')+L((x,y-q),(x,y+q),c=W,w=1.6,d='stroke-dasharray="16 5 4 5"')
for x in(-30,30):
    for z in(50,95): o+=f'<circle cx="{fx(x)}" cy="{fz(z)}" r="{5.5*k}" fill="none" stroke="{W}" stroke-width="5"/>'+ce(fx(x),fz(z),34)
o+=f'<path d="M{sx(0)} {fz(0)}V{fz(120)}H{sx(10)}V{fz(13)}A{3*k} {3*k} 0 0 0 {sx(13)} {fz(10)}H{sx(120)}V{fz(0)}Z" fill="#ffffff22" stroke="{W}" stroke-width="5"/>'
hid='stroke-dasharray="13 8"'
for z in(50,95): o+=''.join(L((sx(0),fz(z+e)),(sx(10),fz(z+e)),c=W,w=2.5,d=hid) for e in(-5.5,5.5))
o+=''.join(L((sx(90+e),fz(0)),(sx(90+e),fz(10)),c=W,w=2.5,d=hid) for e in(-7,7))
o+=f'<path d="M{fx(-50)} {ty(0)}H{fx(50)}V{ty(106)}A{r} {r} 0 0 1 {fx(36)} {ty(120)}H{fx(-36)}A{r} {r} 0 0 1 {fx(-50)} {ty(106)}Z" fill="none" stroke="{W}" stroke-width="5"/>'+L((fx(-50),ty(10)),(fx(50),ty(10)),c=W,w=5)+L((fx(-50),ty(13)),(fx(50),ty(13)),c=W,w=1.5)+f'<circle cx="{fx(0)}" cy="{ty(90)}" r="{7*k}" fill="none" stroke="{W}" stroke-width="5"/>'+ce(fx(0),ty(90),42)
def cota(a,b,t,vert=0):
    (x1,y1),(x2,y2)=a,b; g=lambda x,y,s:(f'<path d="M{x} {y}l{-6} {s*18}h12z" fill="{W}"/>' if vert else f'<path d="M{x} {y}l{s*18} -6v12z" fill="{W}"/>'); mx,my=(x1+x2)/2,(y1+y2)/2
    return L(a,b,c=W,w=2)+g(x1,y1,1)+g(x2,y2,-1)+(f'<text transform="translate({mx-12} {my}) rotate(-90)" text-anchor="middle" fill="{W}" style="font-size:36px">{t}</text>' if vert else f'<text x="{mx}" y="{my-12}" text-anchor="middle" fill="{W}" style="font-size:36px">{t}</text>')
e=lambda a,b:L(a,b,c=W,w=1.5)
o+=cota((fx(-50),fz(120)-36),(fx(50),fz(120)-36),'100')+e((fx(-50),fz(106)),(fx(-50),fz(120)-46))+e((fx(50),fz(106)),(fx(50),fz(120)-46))
o+=cota((fx(-50)-36,fz(120)),(fx(-50)-36,fz(0)),'120',1)+e((fx(-36),fz(120)),(fx(-50)-46,fz(120)))+e((fx(-50),fz(0)),(fx(-50)-46,fz(0)))
o+=cota((sx(0),fz(0)+58),(sx(120),fz(0)+58),'120')+e((sx(0),fz(0)+6),(sx(0),fz(0)+68))+e((sx(120),fz(0)+6),(sx(120),fz(0)+68))
o+=L((sx(11),fz(12)),(sx(34),fz(45)),(sx(62),fz(45)),c=W,w=2)+f'<text x="{sx(36)}" y="{fz(45)-10}" fill="{W}" style="font-size:36px">R3</text>'
g=''.join(L((x,0),(x,1350),c='#ffffff',w=1,d='opacity=".10"') for x in range(36,1080,48))+''.join(L((0,y),(1080,y),c='#ffffff',w=1,d='opacity=".10"') for y in range(3,1350,48))
add('w','background:#0f3fa8',svg(g+o),h(72,76,'Primeiro, a geometria'),tx(sx(0),ty(0)+60,430,'O CAD guarda cada medida: faces, furos e raios. O cálculo só enxerga o que foi desenhado.','','width:400px'),tx(sx(0),1228,400,'medidas em mm','l'))
add('w','background:#052a33',im('w_malha.png',0,60,1080,1350),h(560,76,'A peça<br>vira<br>malha',124),tx(72,1130,936,'','')+f'<div style="left:0;top:1080px;width:1080px;height:270px;background:#052a33"></div>'+tx(72,1112,920,'Milhares de pedaços simples, os <b>elementos</b>, ligados por pontos, os <b>nós</b>. O programa junta todos em um só sistema de equações.'))
b=P['w_bc']; f=lambda k:(b[k][0]*.88+150,b[k][1]*.88+250)
A_,F_=f('a'),f('f')
add('',VP,im('w_bc.png',150,250,950,1188),svg(tri(140,1235,(-1,1.7,.62))+L((A_[0]-52,A_[1]),(72,A_[1]),c='#00793b',w=4)+L((F_[0]-48,F_[1]+10),(72,F_[1]+10),c='#a800a0',w=4)),h(72,76,'Agora, como<br>ela será usada'),tx(72,A_[1]-150,250,'<b>Apoio</b><br>furos presos e costas na parede','','font-size:38px;color:#005c2c;width:330px;line-height:1.2'),tx(72,F_[1]-92,330,'<b>Força</b><br>1.000 N no total','','font-size:38px;color:#86007f;line-height:1.2'),tx(740,90,300,'<b>Material</b><br>aço estrutural<br>caso hipotético','','font-size:38px;line-height:1.2'))
add('w','background:#07080b',im('w_c2.png',0,0,1080,860),h(400,60,'Da força<br>à tensão',124),f'<div data-arte style="left:398px;top:330px;font-family:C;font-weight:500;font-size:130px;line-height:1">K u = F</div>',tx(402,475,560,'rigidez × deslocamento = força','l','font-size:36px'),tx(72,830,936,'O programa descobre quanto cada nó se move. Disso saem as deformações e, delas, as tensões.'),tx(72,1000,936,'<b>Von Mises</b> junta as tensões de cada ponto em um só valor, comparável ao limite de escoamento de metais dúcteis, os que deformam bastante antes de romper.'))
v=P['w_vm']; M=(v['mxm'][0]+60,v['mxm'][1]+88)
q=lambda x,y,t,c,w:f'<rect x="{x}" y="{y}" width="{w}" height="58" fill="{c}"/><text x="{x+16}" y="{y+41}" fill="#fff" font-weight="600">{t}</text>'
bar=f'<rect width="1080" height="84" fill="#20262d"/><text x="72" y="54" fill="#fff" font-weight="500">Tensão de von Mises (MPa)</text><text x="1008" y="54" text-anchor="end" fill="#b9c6d2">caso hipotético</text>'
add('',VP,im('w_vm.png',60,88,1080,1350),f'<div style="left:0;top:1068px;width:1080px;height:282px;background:#20262d"></div>',svg(bar+leg(72,290,72,0,50)+L(M,(M[0]+190,M[1]-120),c='#c00000',w=4)+q(M[0]+190,M[1]-150,'Máx 72','#c00000',150)+tri(130,975,(.62,1.45,.95),58)),h(72,120,'Vermelho não é ruptura',98),
 tx(72,1096,300,'<b>Concentração</b><br>pico local onde a forma muda','w','font-size:36px;line-height:1.22;width:290px'),tx(392,1096,300,'<b>Tensão alta</b><br>valor perto do limite do material','w','font-size:36px;line-height:1.22;width:290px'),tx(712,1096,300,'<b>Falha</b><br>a peça escoa, trinca ou rompe','w','font-size:36px;line-height:1.22;width:290px'))
u=P['w_u']; a0,a1=(u['p0'][0],u['p0'][1]+470),(u['p1'][0],u['p1'][1]+470)
add('','background:#ffffff',im('w_u.png',-30,470,1080,860),svg(L((985,a0[1]),(985,a1[1]),c='#0f1418',w=5)+f'<path d="M985 {a1[1]+4}l-13 -26h26z"/>'+leg(400,470,.2,0,0,2) if 0 else L((1010,a0[1]),(1010,a1[1]-20),c='#0f1418',w=6)+f'<path d="M1010 {a1[1]+4}l-14 -28h28z"/>'+''.join(f'<rect x="{72+i*62}" y="1210" width="62" height="40" fill="{jet(i/8)}" stroke="#0f1418" stroke-width="1.5"/>' for i in range(9))+'<text x="72" y="1290">0</text><text x="630" y="1290" text-anchor="end">0,20 mm</text>'),h(290,76,'A ponta desce,<br>o canto sofre',116),tx(290,330,700,'<b>Deslocamento</b> é quanto um ponto anda. <b>Deformação</b> é quanto o material estica, encolhe ou distorce, em proporção ao seu tamanho.'),tx(290,568,700,'Aqui a cor mostra só o deslocamento. A ponta desceu 0,20 mm, ampliados 150 vezes na imagem.'))
row=lambda i,n,t,s:im(f'w_{n}.png',250,14+i*314,1080,470,'clip-path:inset(0)' )
T=[('t1','raio 3 mm','72 MPa no canto'),('t2','raio 12 mm','46 MPa no canto'),('t3','raio 12 mm<br>e nervura','o pico muda<br>de lugar')]
H=320; body=''
for i,(n,t,s) in enumerate(T):
    body+=f'<div style="left:0;top:{i*H}px;width:1080px;height:{H-6}px;overflow:hidden;background:linear-gradient(#2b3644,#5a6a7c)"><img src="w_{n}.png" style="position:absolute;left:270px;top:{-150 if i==2 else -88}px;width:1080px;height:470px"></div>'+tx(72,i*H+54,360,f'<b>{t}</b>','w','font-size:48px;line-height:1.1')+tx(72,i*H+(168 if i==2 else 116),360,s,'w','font-size:40px;line-height:1.15')
z=P['w_t3']['mx']; zz=(270+z[0],2*H-150+z[1])
add('w','background:#14181d',body,svg(f'<circle cx="{zz[0]}" cy="{zz[1]}" r="30" fill="none" stroke="#fff" stroke-width="6"/>'),h(72,978,'Mudar, recalcular, comparar',80,'white-space:nowrap'),tx(72,1082,936,'Mesma carga e mesma escala de cor, em caso hipotético. Mudar espessura ou material também exige nova verificação.','','font-size:40px'))
add('w','background:#000',im('nasa2.jpg',-75,-170,1230,1054),'<div style="left:0;top:0;width:1080px;height:1350px;background:linear-gradient(#0000 42%,#000c 54%,#000 65%)"></div>',h(72,720,'Na vida real,<br>o ensaio confere',116),tx(72,965,936,'Em 2020, a NASA rompeu de propósito este tanque de teste. A falha foi na solda, como previsto.','','font-size:40px'),tx(72,1085,936,'Dados, apoios ou malha ruins geram um mapa bonito e errado. Fadiga, flambagem e fratura pedem análises próprias.','','font-size:40px'),tx(72,1262,600,'Foto: NASA/David Olive','l','font-size:30px'))
add('w','background:#c8401c',im('foto_fim.jpg',0,0,1080,1350),h(66,76,'Errar na tela<br>custa menos',150),tx(72,385,480,'A simulação não garante que a peça resiste. Mostra onde olhar antes de fabricar.'),tx(72,1150,936,'<b>Que peça você colocaria neste teste?</b>','','font-size:46px'),tx(72,1226,900,'Salve e envie a quem projeta.','l','font-size:36px'))
open('carrossel.html','w').write(f'<!doctype html><html lang=pt-BR><meta charset=utf-8><style>{css}</style>'+''.join(S))
