from calc import *
css='''
@font-face{font-family:SS;src:url(fonts/source-serif-4-latin-opsz-normal.woff2);font-weight:200 900}
@font-face{font-family:SS;src:url(fonts/source-serif-4-greek-opsz-normal.woff2);font-weight:200 900;unicode-range:U+0370-03FF}
@font-face{font-family:SS;font-style:italic;src:url(fonts/source-serif-4-latin-opsz-italic.woff2);font-weight:200 900}
@font-face{font-family:SS;font-style:italic;src:url(fonts/source-serif-4-greek-opsz-italic.woff2);font-weight:200 900;unicode-range:U+0370-03FF}
@font-face{font-family:AN;src:url(fonts/archivo-narrow-latin-wght-normal.woff2);font-weight:400 700}
:root{--p:#e6eae8;--t:#0f1f21;--d:#ef5439}body{margin:0;font-family:AN}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;background:var(--p);color:var(--t)}
.inv{background:var(--t);color:var(--p)}.slide>*{position:absolute;margin:0}
h2{font-family:SS;font-weight:500;font-size:100px;line-height:.98;letter-spacing:-.025em}
p{font-size:43px;line-height:1.3}.l{font-size:32px;line-height:1.2}sub{font-size:28px;line-height:0}svg{left:0;top:0}svg text{font-family:AN;font-size:32px}'''
def curva_vapor():
    T=np.linspace(0,100,201); return 'L'.join(f'{10.8*a:.1f} {1350-b*12:.1f}' for a,b in zip(T,psat(T)))
def tempo(cx,y0,H,W):   # silhueta: largura = diâmetro, altura = tempo
    t,x=rayleigh(1e-3,(101.325-psat(20))*1e3,998.2); s=t/t[-1]; k=np.unique(np.r_[np.arange(0,len(s),100),np.arange(len(s)-400,len(s),4),len(s)-1])
    R=[(cx+x[i]*W,y0+s[i]*H) for i in k]; E=[(cx-x[i]*W,y0+s[i]*H) for i in k[::-1]]
    return 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in R+E)+'Z'
