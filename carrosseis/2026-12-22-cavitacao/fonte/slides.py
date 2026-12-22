from base import *
I='#0f1f21';P='#e6eae8';D='#ef5439'
s2=f'''<section class="slide inv"><svg width=1080 height=1350><path d="M{curva_vapor()}L1080 1350L0 1350Z" fill="{P}"/><path d="M216 134V1322" stroke="{D}" stroke-width=7 fill=none /><circle cx=216 cy=1322 r=17 fill="{D}"/></svg>
<p class=l style="left:240px;top:115px">1 atm</p><p class=l style="left:240px;top:1140px;font-size:56px;font-weight:600">2,34 kPa</p><p class=l style="left:800px;top:1200px;color:var(--t);font-size:40px">vapor</p><p class=l style="left:240px;top:850px;font-size:40px">água líquida</p>
<h2 style="left:240px;top:240px;font-size:112px">A 20 °C<br>a água<br>também ferve</h2><p style="left:240px;top:610px;width:500px">Basta a pressão local cair a cerca de 2% da atmosfera.</p></section>'''
s4=f'''<section class=slide><svg width=1080 height=1350><path d="{tempo(600,90,1130,408)}" fill="{I}"/><path d="M192 90H72M600 1220H72" stroke="{I}" stroke-width=3 fill=none /></svg>
<p class=l style="left:72px;top:102px">0 µs</p><p class=l style="left:72px;top:1170px">92 µs</p>
<div style="left:250px;top:200px;color:var(--p);font-family:SS;font-weight:500;font-size:330px;line-height:1;letter-spacing:-.05em">92<span style="font-size:140px;letter-spacing:0"> µs</span></div><p style="left:300px;top:590px;width:600px;color:var(--p)">Uma bolha com 1 mm de raio some nesse tempo quando a pressão volta a 1 atm.</p>
<p class=l style="left:72px;top:1234px">Largura: diâmetro da bolha. Altura: tempo. Modelo de Rayleigh.</p></section>'''
b='fill="%s" stroke="none"'%I
s5=f'''<section class=slide><svg width=1080 height=1350><rect x=850 y=0 width=230 height=1350 fill="{I}"/>
<g fill="none" stroke="{I}" stroke-width=7>
<circle cx=718 cy=530 r=119 />
<path transform="translate(840 840) scale(.85) translate(-840 -830)" d="M832 830C832 915 775 960 700 955C625 950 590 905 612 868C625 846 625 814 612 792C590 755 625 710 700 705C775 700 832 745 832 830Z"/>
<path transform="translate(840 1140) scale(.85) translate(-840 -1130)" d="M838 1130C838 1205 790 1240 725 1236C655 1232 630 1190 662 1165C690 1146 770 1140 838 1138M838 1122C770 1120 690 1114 662 1095C630 1070 655 1028 725 1024C790 1020 838 1055 838 1130"/></g>
<path d="M545 1125C640 1125 760 1133 850 1135V1145C760 1147 640 1155 545 1155Z" fill="{D}"/></svg>
<h2 style="left:72px;top:84px;font-size:112px">Perto do metal,<br>a bolha<br>implode torta</h2>
<p style="left:72px;top:770px;width:440px">A parede atrapalha a água de um lado. O lado oposto afunda primeiro.</p><p style="left:72px;top:1060px;width:390px">O jato atravessa a bolha e bate no metal.</p>
<p class=l style="left:72px;top:1234px">Esquemático, sem escala</p><p class=l style="left:900px;top:1234px;color:var(--p)">metal</p></section>'''
s7=f'''<section class=slide><svg width=1080 height=1350>
<rect x=0 y=620 width=1080 height=730 fill="{I}"/>
<path d="M640 330H900L980 620H560Z" fill="{I}"/>
<path d="M560 620V1060Q560 1290 860 1290H1090M980 620V950Q980 1060 1090 1060" fill=none stroke="{P}" stroke-width=7 />
<path d="M662 330H878L914 450H626Z" fill="{D}"/><text x=770 y=405 text-anchor=middle fill="{I}" style="font-size:44px;font-weight:600">rotor</text><path d="M755 0H785V330H755Z" fill="{I}"/>
<path d="M607 450H470M510 450V620" stroke="{I}" stroke-width=4 fill=none /></svg>
<h2 style="left:72px;top:84px;font-size:112px">A defesa<br>começa<br>na cota</h2>
<p style="left:440px;top:500px;font-family:SS"><i>H</i><sub style="font-size:28px">s</sub></p>
<p class=l style="left:72px;top:570px">nível de jusante</p>
<div style="left:72px;top:690px;width:440px;color:var(--p);font-family:SS;font-size:50px;line-height:1.2;white-space:nowrap;display:grid;grid-template-columns:auto 1fr;column-gap:18px;align-items:center"><span><i>σ</i> =</span><span style="text-align:center"><span style="display:block;border-bottom:3px solid var(--p);padding-bottom:10px"><i>H</i><sub>atm</sub> − <i>H</i><sub>vap</sub> − <i>H</i><sub>s</sub></span><i style="display:block;padding-top:6px">H</i></span></div>
<p style="left:72px;top:900px;width:430px;color:var(--p)">Rotor mais baixo: <span style="font-family:SS"><i>H</i><sub style="font-size:28px">s</sub></span> diminui, <i style="font-family:SS">σ</i> sobe e sobra margem contra a cavitação.</p>
<p class=l style="left:72px;top:1246px;color:var(--p)"><i style="font-family:SS">H</i>: queda líquida. Esquemático.</p></section>'''
s3=f'''<section class=slide><img src="fotos/Cavitating-prop.jpg" style="left:200px;top:0;width:880px;height:701px;object-fit:cover"><h2 style="left:72px;top:770px;font-size:124px">As trilhas<br>brancas são vapor</h2><p style="left:200px;top:1060px;width:740px">Saem das pontas das pás, onde a pressão despenca. Aqui é uma hélice naval em túnel de água; na turbina, o mecanismo é o mesmo.</p></section>'''
