# Ozgun yarisma ritmi; son: Auld Lang Syne (geleneksel, 1788, kamu mali). Hepsi sentez.
import numpy as np,wave
from scipy.signal import butter,sosfilt
SR=48000;TUR=4.1;N=7;SON=TUR*N;SURE=SON+4.2;rng=np.random.default_rng(4);buf=np.zeros((int(SURE*SR)+2*SR,2));f=lambda m:440*2**((m-69)/12);T=lambda s:np.arange(int(s*SR))/SR
def koy(x,t,g=1,p=0): i=int(t*SR);x=x[:len(buf)-i];buf[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2);buf[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)
def gur(s,d,lo,hi): t=T(s);return sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),rng.standard_normal(len(t)))*np.exp(-t/d)
def can(m,s=1.2): t=T(s);F=f(m);return (np.sin(2*np.pi*F*t+1.3*np.exp(-t*8)*np.sin(2*np.pi*F*3.5*t))*np.exp(-t*3.4)+.25*np.sin(4*np.pi*F*t)*np.exp(-t*7))*np.minimum(t/.002,1)
def bas(m,s=.24): t=T(s);x=2*((f(m)*t)%1)-1;return sosfilt(butter(2,650,fs=SR,output='sos'),x)*np.exp(-t/.13)*np.minimum(t/.004,1)
def tik(m): t=T(.12);return np.sin(2*np.pi*f(m)*t)*np.exp(-t/.025)
def kick(g,t0): t=T(.25);koy(np.sin(2*np.pi*(48*t+100*.03*(1-np.exp(-t/.03))))*np.exp(-t/.09),t0,g)
BAS=[45,45,48,43,41,41,43,47]
for r in range(N):
    z=r*TUR;d=3.0/8
    for i in range(8): 
        koy(bas(BAS[r%4*2]+(12 if i%2 else 0)),z+i*d,.34);koy(gur(.06,.015,7000,15000),z+i*d+d/2,.09)
        if i%2==0: kick(.6,z+i*d)
        else: koy(gur(.2,.05,1200,7000),z+i*d,.16)
        for m in (0,3,7): koy(can(57+m+(r%3)*2,.3),z+i*d+d/2,.035,(m-3)/6)
    for k in range(3): koy(tik(84+2*k),z+k,.34);koy(tik(84+2*k),z+k+.5,.13)
    v=z+3.0
    for j,m in enumerate((72,76,79,84)): koy(can(m+r%3),v+j*.055,.17,(j-1.5)/3)
    kick(.8,v);koy(gur(.7,.16,3000,14000),v,.15)
    if r<N-1: t=T(.3);koy(sosfilt(butter(2,[500,5000],btype='band',fs=SR,output='sos'),rng.standard_normal(len(t)))*(t/.3)**2,v+.78,.14)
b=.40;t=SON
for m,u in ((67,1),(72,1.5),(72,.5),(72,1),(76,1),(74,1.5),(72,.5),(74,1),(76,1)): 
    if t<SURE-.3: koy(can(m,1.6),t,.24);koy(can(m+12,1),t,.08,.3);koy(bas(m-24,.35),t,.16)
    t+=u*b
kick(1,SON);koy(gur(1.6,.45,3000,14000),SON,.2)
for i in (.7,1.4,2.2): koy(gur(.9,.22,600,6000),SON+i,.14,rng.random()-.5);kick(.5,SON+i)
buf=buf[:int(SURE*SR)];i=int(.3*SR);buf[-i:]*=np.linspace(1,0,i)[:,None];buf=np.tanh(buf/np.percentile(np.abs(buf),99.8))*.88
w=wave.open('ses.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((buf*32767).astype('<i2').tobytes());print(SURE)
