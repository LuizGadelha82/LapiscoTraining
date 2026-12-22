from slides import *
import sys
r=np.random.default_rng(7)
def pits(n,cx,cy,sx,sy,a,b):
    u=r.random(n); R=a*(1-u*(1-(a/b)**1.6))**(-1/1.6)
    return ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{q:.1f}"/>' for x,y,q in zip(r.normal(cx,sx,n),r.normal(cy,sy,n),R))
s1=f'''<section class=slide><div data-arte style="left:44px;top:545px;font-family:SS;font-weight:600;font-size:725px;line-height:.8;letter-spacing:-.045em;white-space:nowrap">aço</div>
<svg width=1080 height=1350><g fill="{P}">{pits(230,905,850,62,120,5,34)}{pits(130,620,900,200,130,4,17)}</g></svg>
<h2 style="left:72px;top:92px;font-size:180px;line-height:.94">A água<br>que come</h2></section>'''
# erosão: crateras somadas ao acaso, concentradas numa região
X=np.arange(0,1081,3.); y=np.zeros_like(X); etapas=[]
for k in range(1,2601):
    c=r.normal(690,170); w=r.uniform(8,34); y+=np.where(abs(X-c)<w,.62*w*np.sqrt(np.clip(1-((X-c)/w)**2,0,1))*.16,0)
    if k in(300,800,1500): etapas.append(y.copy())
print('prof',y.max())
f=430/y.max(); Y0=150
pl=lambda v:'L'.join(f'{a:.0f} {Y0+b*f:.1f}' for a,b in zip(X,v))
s6=f'''<section class=slide><svg width=1080 height=1350><path d="M{pl(y)}L1080 1350L0 1350Z" fill="{I}"/><g fill=none stroke="{I}" stroke-width=3><path d="M0 {Y0}H1080"/>{''.join(f'<path d="M{pl(e)}"/>' for e in etapas)}</g></svg>
<p class=l style="left:72px;top:96px">superfície original</p>
<h2 style="left:72px;top:650px;font-size:136px;color:var(--p)">A cratera<br>é soma<br>de golpes</h2>
<p style="left:360px;top:1125px;width:640px;color:var(--p)">O metal cansa e solta material na mesma região. Soldar tapa o buraco, mas não remove a causa.</p><p class=l style="left:72px;top:1234px;width:230px;color:var(--p)">Perfil ilustrativo</p></section>'''
s5=s5.replace('left:72px;top:1234px">Esquemático, sem escala','left:72px;top:1234px">Esquemático')
open('final.html','w').write(f'<!doctype html><html lang=pt-BR><meta charset=utf-8><style>{css}</style>{s1}{s2}{s3}{s4}{s5}{s6}{s7}')
