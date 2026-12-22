import numpy as np
def psat(T):  # IAPWS (Wagner & Pruss), T em °C -> kPa
    Tc,pc=647.096,22064.; K=np.asarray(T)+273.15; v=1-K/Tc
    return pc*np.exp(Tc/K*(-7.85951783*v+1.84408259*v**1.5-11.7866497*v**3+22.6807411*v**3.5-15.9618719*v**4+1.80122502*v**7.5))
def rayleigh(R0,dp,rho):
    # t(x)=sqrt(3rho/2dp) R0 ∫_x^1 dx' x'^1.5/sqrt(1-x'^3);  x=sin^(2/3) regulariza
    u=np.linspace(0,np.pi/2,20001); x=np.sin(u)**(2/3)         # x^3=sin²u ; dx x^1.5/sqrt(1-x^3)=(2/3) x du... 
    g=(2/3)*np.sin(u)**(2/3); I=np.concatenate([[0],np.cumsum((g[1:]+g[:-1])/2*np.diff(u))])
    t=np.sqrt(3*rho/(2*dp))*R0*(I[-1]-I); return t[::-1],x[::-1]
if __name__=='__main__':
    print(psat(20),psat(100),psat(20)/101.325)
    dp=(101.325-psat(20))*1e3; t,x=rayleigh(1e-3,dp,998.2)
    print(t[-1]*1e6, .91468*1e-3*np.sqrt(998.2/dp)*1e6)
    for f in np.arange(0,1.01,1/7): print(round(f,3),np.interp(f*t[-1],t,x))
