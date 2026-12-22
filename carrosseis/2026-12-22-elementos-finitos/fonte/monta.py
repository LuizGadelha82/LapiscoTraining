import json,sys
P=json.load(open('pts.json')); NEL=sys.argv[1]; saida=sys.argv[2]
K='#141416';W='#f5f5f5';M='#d6006c'
css=''.join(f"@font-face{{font-family:{f};font-weight:{w};src:url(fonts/{n}-latin-{w}-normal.woff2)}}" for f,n in(('B','barlow'),('C','barlow-semi-condensed')) for w in(400,500,600))+f'''
:root{{--p:{W};--t:{K};--d:{M}}}body{{margin:0;font-family:B}}
.slide{{position:relative;width:1080px;height:1350px;overflow:hidden;background:var(--p);color:var(--t)}}.inv{{background:var(--t);color:var(--p)}}
.slide>*{{position:absolute;margin:0}}h2{{font-family:C;font-weight:600;font-size:100px;line-height:.96;letter-spacing:-.022em}}
p{{font-size:42px;line-height:1.28;font-weight:400}}.l{{font-size:32px;line-height:1.2}}b{{font-weight:600}}svg{{left:0;top:0}}svg text{{font-family:B;font-size:32px}}'''
svg=lambda c:f'<svg width=1080 height=1350>{c}</svg>'
def img(n,x=0,y=0,h=1350,w=1080): return f'<img src="i_{n}.png" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
def pt(k,n,x=0,y=0): a=P[k][n]; return a[0]+x,a[1]+y
def linha(a,b,c=K,w=3): return f'<path d="M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}" stroke="{c}" stroke-width="{w}" fill="none"/>'
def seta(a,b,c=K,w=7,t=26):
    import math; g=math.atan2(b[1]-a[1],b[0]-a[0]); q=lambda s:(b[0]-t*math.cos(g+s),b[1]-t*math.sin(g+s)); u,v=q(.45),q(-.45); m=((u[0]+v[0])/2,(u[1]+v[1])/2)
    return linha(a,m,c,w)+f'<path d="M{b[0]:.0f} {b[1]:.0f}L{u[0]:.0f} {u[1]:.0f}L{v[0]:.0f} {v[1]:.0f}Z" fill="{c}"/>'
S=[]
esc=lambda n,x,y,a,b,c,w=400:f'<img src="i_{n}.png" style="left:{x}px;top:{y}px;width:{w}px;height:20px"><p class=l style="left:{x}px;top:{y+26}px;color:{c}">{a}</p><p class=l style="left:{x+60}px;top:{y+26}px;width:{w-60}px;text-align:right;color:{c}">{b}</p>'
S.append(f"""<section class="slide inv"><img src="i_capa.png" style="left:-40px;top:275px;width:1200px;height:1500px"><div style="left:0;top:0;width:1080px;height:470px;background:var(--t)"></div><h2 style="left:72px;top:84px;font-size:106px;width:940px">Como um computador<br>consegue prever onde<br>uma peça vai quebrar?</h2></section>""")
S.append(f"""<section class=slide>{img('s2',60,-250)}<div style="left:0;top:905px;width:1080px;height:445px;background:var(--p)"></div><h2 style="left:66px;top:920px;font-size:150px">Parece robusta</h2>
<p style="left:72px;top:1095px;width:900px">Aço de 10 mm, quatro parafusos. Mesmo assim, a carga castiga mais uma faixa estreita. <b>Como achá-la antes de fabricar?</b></p></section>""")
o=(-60,90); f=lambda n:pt('cad',n,*o); a0,a1,c0,b0,fd=f('a0'),f('a1'),f('c0'),f('b0'),f('filD')
S.append(f"""<section class=slide>{img('cad',*o)}{svg(linha((a0[0]-10,a0[1]+44),(a1[0]-10,a1[1]+44))+linha((a0[0]-10,a0[1]+14),(a0[0]-10,a0[1]+58))+linha((a1[0]-10,a1[1]+14),(a1[0]-10,a1[1]+58))+linha((fd[0]+8,fd[1]-8),(fd[0]+110,fd[1]-110))+linha((fd[0]+110,fd[1]-110),(fd[0]+262,fd[1]-110)))}
<h2 style="left:72px;top:84px">Primeiro,<br>a geometria</h2><p style="left:600px;top:320px;width:408px">O CAD descreve faces, furos e raios com medidas exatas. O cálculo só enxerga o que foi desenhado.</p>
<p class=l style="left:{(a0[0]+a1[0])/2-150:.0f}px;top:{(a0[1]+a1[1])/2+58:.0f}px;font-size:36px">120 mm</p><p class=l style="left:{fd[0]+115:.0f}px;top:{fd[1]-156:.0f}px;font-size:36px">raio 3 mm</p></section>""")
o=(-60,90); m=(600,345); n=[pt('macro',k,*m) for k in('n0','n1','n2')]; up=min(n,key=lambda a:a[1]); cen=(sum(a[0] for a in n)/3,sum(a[1] for a in n)/3); dn=max(n,key=lambda a:a[1])
S.append(f"""<section class=slide>{img('h1',*o)}{img('h2',*o)}<div style="left:596px;top:341px;width:488px;height:428px;background:var(--t)"></div><div style="left:600px;top:345px;width:480px;height:420px;background:var(--p)"></div>{img('macro',600,345,420,480)}{svg(f'<path d="M{"L".join(f"{a[0]:.0f} {a[1]:.0f}" for a in n)}Z" fill="{W}" stroke="{K}" stroke-width="6"/>'+''.join(f'<circle cx="{a[0]:.0f}" cy="{a[1]:.0f}" r="13" fill="{K}"/>' for a in n)+linha(cen,(cen[0],786))+linha(dn,(dn[0]+190,786)))}
<p class=l style="left:{cen[0]-90:.0f}px;top:788px;font-size:38px;font-weight:600">elemento</p><p class=l style="left:{dn[0]+168:.0f}px;top:788px;font-size:38px;font-weight:600">nó</p>
<h2 style="left:72px;top:84px">A peça vira malha</h2><p style="left:72px;top:204px;width:900px">São cerca de {NEL} mil pedaços simples, os <b>elementos</b>, ligados por pontos, os <b>nós</b>.</p></section>""")
o=(-60,90); f=lambda n:pt('cad',n,*o); q=f('carga'); hs=[f(k) for k in('h1','h2','h3','h4')]
item=lambda y,a,b:f'<p style="left:610px;top:{y}px;width:395px;font-size:40px"><b>{a}</b><br>{b}</p>'
S.append(f"""<section class=slide>{img('cad',*o)}{svg(seta((q[0],q[1]-230),(q[0],q[1]-6),K,14,50)+''.join(f'<circle cx="{h[0]:.0f}" cy="{h[1]:.0f}" r="32" fill="none" stroke="{K}" stroke-width="7"/>' for h in hs))}
<h2 style="left:72px;top:84px">O engenheiro diz<br>como ela será usada</h2>{item(330,'Apoio','furos presos e costas na parede')}{item(530,'Força','1.000 N para baixo')}{item(680,'Material','aço, com sua rigidez')}<p class=l style="left:72px;top:1240px">Caso hipotético</p></section>""")
S.append(f"""<section class="slide inv"><h2 style="left:72px;top:84px">Da força à tensão</h2>
<div data-arte style="left:62px;top:195px;font-family:C;font-weight:500;font-size:300px;line-height:1;white-space:nowrap;letter-spacing:-.02em">K<span style="margin-left:40px">u</span><span style="margin:0 50px">=</span>F</div>
<p class=l style="left:72px;top:482px;font-size:36px">rigidez</p><p class=l style="left:270px;top:482px;font-size:36px">deslocamentos</p><p class=l style="left:652px;top:482px;font-size:36px">forças</p>
<p style="left:72px;top:585px;width:900px">O programa resolve o deslocamento de cada nó. Dele saem as deformações e, delas, as tensões.</p>
<p style="left:72px;top:728px;width:900px"><b>Von Mises</b> resume as tensões de um ponto em um só valor, comparável ao limite de escoamento em metais dúcteis.</p>{img('faixa',0,970,400)}</section>""")
o=(-60,90); f=lambda n:pt('cad',n,*o); e=f('filD')
S.append(f"""<section class=slide>{img('vmq',*o)}{svg(linha((e[0]+6,e[1]-6),(e[0]+70,e[1]-70))+linha((e[0]+70,e[1]-70),(1008,e[1]-70)))}<h2 style="left:72px;top:84px">Tensão alta ainda<br>não é ruptura</h2>
<p style="left:600px;top:300px;width:408px;font-size:38px;line-height:1.2"><b>Concentração:</b> pico local onde a forma muda.</p><p style="left:600px;top:462px;width:408px;font-size:38px;line-height:1.2"><b>Tensão elevada:</b> valor perto do limite do material.</p><p style="left:600px;top:624px;width:408px;font-size:38px;line-height:1.2"><b>Falha:</b> ele escoa, trinca ou rompe.</p>
<p class=l style="left:{e[0]+90:.0f}px;top:{e[1]-116:.0f}px;font-size:38px;font-weight:600">pico no canto interno</p>{esc('leg',72,1232,'baixa','alta',K,300)}</section>""")
S.append(f"""<section class=slide>{img('u',0,-20)}<h2 style="left:430px;top:84px">A ponta desce,<br>o canto sofre</h2>
<p style="left:430px;top:320px;width:580px"><b>Deslocamento</b> é quanto cada ponto anda. <b>Deformação</b> é quanto o material estica ou encolhe.</p><p style="left:430px;top:580px;width:580px">Aqui, o cinza escuro marca quem mais andou.</p>{esc('legu',72,1226,'menor','maior deslocamento',K)}<p class=l style="left:430px;top:705px;width:560px;font-size:36px">Movimento ampliado 100 vezes</p></section>""")
S.append(f"""<section class=slide>{img('fa',-362,0,400,1444)}{img('fb',-362,420,400,1444)}
<p class=l style="left:640px;top:72px;font-size:48px"><b>raio 3 mm</b></p><p class=l style="left:640px;top:492px;font-size:48px"><b>raio 12 mm</b></p><p class=l style="left:640px;top:554px;width:350px">mesma escala de cores</p>
<h2 style="left:72px;top:862px">Canto suave, pico menor</h2><p style="left:72px;top:985px;width:900px">Só o raio mudou. Espessura, nervuras e material também alteram o resultado, e às vezes levam o pico para outro lugar. Por isso cada versão é recalculada.</p></section>""")
S.append(f"""<section class="slide inv"><img src="nasa2.jpg" style="left:-40px;top:0;width:1160px;height:650px;object-fit:cover;object-position:50% 78%"><h2 style="left:72px;top:682px;font-size:92px">O modelo presta<br>contas ao ensaio</h2>
<p style="left:72px;top:885px;width:930px;font-size:40px">Em 2020, a NASA rompeu este tanque de propósito. Ele falhou na solda, como os engenheiros previam.</p><p style="left:72px;top:1010px;width:930px;font-size:40px">Dados, apoios ou malha ruins geram um mapa bonito e errado. Fadiga, flambagem e fratura pedem análises próprias.</p><p class=l style="left:72px;top:1238px;font-size:30px">Foto: NASA/David Olive</p></section>""")
S.append(f"""<section class=slide style="background:var(--d);color:var(--p)"><img src="i_fim.png" style="left:300px;top:190px;width:900px;height:1125px"><h2 style="left:66px;top:76px;font-size:150px">Errar na tela<br>custa menos</h2>
<p style="left:72px;top:400px;width:430px">A simulação não garante que a peça resiste. Ela mostra onde olhar antes de fabricar.</p><p style="left:72px;top:720px;width:430px"><b>Que peça você colocaria neste teste?</b></p><p class=l style="left:72px;top:1200px;width:330px">Salve e envie a quem projeta.</p></section>""")
open(saida+'.html','w').write(f'<!doctype html><html lang=pt-BR><meta charset=utf-8><style>{css}</style>'+''.join(S))
