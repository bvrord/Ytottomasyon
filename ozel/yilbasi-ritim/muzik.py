# Jingle Bells (J. Pierpont, 1857, kamu mali) - duzenleme ve butun sesler burada sentezlenir.
import numpy as np, wave
from scipy.signal import butter, sosfilt
SR=48000; rng=np.random.default_rng(3)
B1,B2=132,160; GIRIS=4; N1=GIRIS+32; SON=N1+32
def T(b): return b*60/B1 if b<=N1 else N1*60/B1+(b-N1)*60/B2
SURE=T(SON)+1.9
buf=np.zeros((int(SURE*SR)+SR,2))
def koy(x,t,g=1,pan=0):
    i=int(t*SR)
    if i>=len(buf): return
    x=x[:len(buf)-i]; buf[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2); buf[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)
f=lambda m:440*2**((m-69)/12)
def zar(n,a,d): t=np.arange(n)/SR; return np.minimum(t/a,1)*np.exp(-t/d)
def can(m,s=1.3):
    n=int(s*SR); t=np.arange(n)/SR; F=f(m)
    return (np.sin(2*np.pi*F*t+1.6*np.exp(-t*9)*np.sin(2*np.pi*F*3.5*t))*np.exp(-t*3.2)+.35*np.sin(2*np.pi*F*2.76*t)*np.exp(-t*8)+.2*np.sin(2*np.pi*F*5.4*t)*np.exp(-t*16))*np.minimum(t/.002,1)
def testere(m,s,lp,d):
    n=int(s*SR); t=np.arange(n)/SR; x=0
    for det in(-.07,0,.07): 
        F=f(m+det); x=x+2*((F*t+rng.random())%1)-1
    x=sosfilt(butter(2,min(lp,20000),fs=SR,output='sos'),x/3); e=np.minimum(t/.004,1)*np.exp(-t/d)*np.minimum((s-t)/.01,1); return x*e
def gurultu(s,d,lo,hi):
    n=int(s*SR); return sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),rng.standard_normal(n))*np.exp(-np.arange(n)/SR/d)
t=np.arange(int(.35*SR))/SR; KICK=np.sin(2*np.pi*(48*t+110*.035*(1-np.exp(-t/.035))))*np.exp(-t/.13)
CLAP=gurultu(.25,.07,900,6500); 
def zil():
    n=int(.16*SR);t=np.arange(n)/SR; x=sum(np.sin(2*np.pi*F*t+rng.random()*6) for F in(5200,6350,7480,8900,10300))/5
    return (x*.6+.5*gurultu(.16,.04,6000,14000))*np.exp(-t/.045)
C,D,E_,F_,G,A,H,c=72,74,76,77,79,81,83,84
def yarim(son): return [(E_,1),(E_,1),(E_,2),(E_,1),(E_,1),(E_,2),(E_,1),(G,1),(C,1.5),(D,.5),(E_,4),(F_,1),(F_,1),(F_,1.5),(F_,.5),(F_,1),(E_,1),(E_,1),(E_,.5),(E_,.5)]+son
MEL=yarim([(E_,1),(D,1),(D,1),(E_,1),(D,2),(G,2)])+yarim([(G,1),(G,1),(F_,1),(D,1),(C,4)])
ok=[]; b=GIRIS; sol=True; tek=[]
for m,u in MEL:
    s=T(b); v=1
    koy(can(m+12),s,.20,.15); koy(can(m),s,.17,-.15); koy(testere(m,min(T(b+u)-s,.5),3800,.22),s,.24)
    if b>=N1: koy(can(m+24,.7),s,.05,.4)
    # iki ayak: uzun notalar; tek ayak: kisa notalar sirayla
    if u>=2: ok.append((b,3)); sol=True
    else: ok.append((b,1 if sol else 2)); sol=not sol
    b+=u
assert abs(b-SON)<1e-6,b
AK=['C','C','C','C','F','C','G','G']*1+['C','C','C','C','F','C','G','C']
ACC={'C':(60,64,67),'F':(60,65,69),'G':(59,62,67)}; BAS={'C':36,'F':41,'G':43}
for i,a in enumerate(AK):
    b0=GIRIS+4*i
    for k in range(4):
        koy(testere(BAS[a],.28,700,.2),T(b0+k),.42); koy(testere(BAS[a]+12,.2,900,.12),T(b0+k+.5),.30)
        for m in ACC[a]: koy(testere(m,.2,2600,.09),T(b0+k+.5),.10,.3*((m%3)-1))
        if a=='G' and k==3: koy(testere(65,.2,2600,.09),T(b0+k+.5),.1)
for b in range(0,SON):
    koy(KICK,T(b),.62)
    if b%2: koy(CLAP,T(b),.34)
    for q in range(4 if b>=N1 else 2): koy(zil(),T(b+q/(4 if b>=N1 else 2)),.20 if q==0 else .11,.25*(-1)**q)
for k,m in enumerate((67,71,74,79)): koy(can(m+12),T(k),.16); koy(testere(43,.25,800,.2),T(k),.4)
for q in range(8): koy(CLAP,T(N1-2+q/4),.08+.03*q)     # hizlanma oncesi trampet
n=int((T(N1)-T(N1-4))*SR); x=sosfilt(butter(2,[1500,9000],btype='band',fs=SR,output='sos'),rng.standard_normal(n))*np.linspace(0,1,n)**2; koy(x,T(N1-4),.07)
for m in(48,60,64,67,72,76): koy(testere(m,1.6,3000,.7),T(SON),.13); koy(can(m+12,1.8),T(SON),.07)
koy(KICK,T(SON),.7); koy(gurultu(1.7,.5,4000,15000),T(SON),.12)
for q in range(10): koy(zil(),T(SON)+q*.09,.16*(1-q/11),.3*(-1)**q)
for d,g in((.17,.14),(.29,.09)): k=int(d*SR); buf[k:]+=buf[:-k][:,::-1]*g*.6
buf=buf[:int(SURE*SR)]; k=int(.25*SR); buf[-k:]*=np.linspace(1,0,k)[:,None]
buf=np.tanh(buf/np.percentile(np.abs(buf),99.7)*.95)*.89
w=wave.open('muzik.wav','wb'); w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((buf*32767).astype('<i2').tobytes());w.close()
ok.append((SON,3))
open('nota.txt','w').write(f"{SURE} {B1} {B2} {N1} {SON} {len(ok)}\n"+''.join(f"{b} {T(b):.5f} {m}\n" for b,m in ok))
print(SURE,len(ok),'nota, en sik aralik',min(T(y[0])-T(x[0]) for x,y in zip(ok,ok[1:])))
