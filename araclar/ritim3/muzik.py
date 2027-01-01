# In the Hall of the Mountain King (E. Grieg, 1875, kamu mali) - duzenleme ve butun sesler burada sentezlenir.
import numpy as np, wave
from scipy.signal import butter, sosfilt
SR=48000; rng=np.random.default_rng(3)
B1,B2=122,196; GIRIS=4; N1=GIRIS+32; SON=N1+32; KR=np.log(B2/B1)/SON
def T(b): return 60/B1*(1-np.exp(-KR*b))/KR   # surekli hizlanir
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
def tema(k):  # k: yari ton kaydirma (0 = si minor)
    a=[(71,.5),(73,.5),(74,.5),(76,.5),(78,.5),(74,.5),(78,1)]
    return [(m+k,u) for m,u in a+[(77,.5),(73,.5),(77,1),(76,.5),(72,.5),(76,1)]+a[:6]+[(78,.5),(83,.5),(81,.5),(78,.5),(74,.5),(78,.5),(81,2)]]
def tema2():
    a=[(78,.5),(80,.5),(82,.5),(83,.5),(85,.5),(82,.5),(85,1)];b=[(86,.5),(82,.5),(86,1),(85,.5),(82,.5),(85,1)]
    return a+b+a+[(86,.5),(82,.5),(86,1),(85,2)]
MEL=[(m-12,u) for m,u in tema(0)]+[(m-12,u) for m,u in tema2()]+tema(0)+tema(0)
ok=[]; b=GIRIS; sol=True; tek=[]
for m,u in MEL:
    s=T(b); v=1
    koy(can(m+12),s,.20,.15); koy(can(m),s,.17,-.15); koy(testere(m,min(T(b+u)-s,.5),3800,.22),s,.24)
    if b>=N1: koy(can(m+24,.7),s,.05,.4)
    b+=u
assert abs(b-SON)<1e-6,b
# ayak duzeni: her vurusta bir top; ayni ayak arka arkaya gelebilir, cumle sonlari iki ayak
DZ='1212 1123 2124 2183 1962 1238 2162 1903 2129 6213 1842 9623 1292 6138 9696 3303'.replace(' ','')
ok=[(1,1),(2,2),(3,3)]+[(GIRIS+i,int(x)) for i,x in enumerate(DZ) if x!='0']
AK=['b','b','b','D','F','F','F','F','b','b','b','D','b','b','b','b']
ACC={'b':(59,62,66),'D':(62,66,69),'F':(58,61,66)}; BAS={'b':35,'D':38,'F':42}
for i,a in enumerate(AK):
    b0=GIRIS+4*i
    for k in range(4):
        koy(testere(BAS[a],.28,700,.2),T(b0+k),.42); koy(testere(BAS[a]+12,.2,900,.12),T(b0+k+.5),.30)
        for m in ACC[a]: koy(testere(m,.2,2600,.09),T(b0+k+.5),.10,.3*((m%3)-1))
for b in range(0,SON):
    koy(KICK,T(b),.62)
    if b%2: koy(CLAP,T(b),.34)
    for q in range(4 if b>=N1 else 2): koy(zil(),T(b+q/(4 if b>=N1 else 2)),.20 if q==0 else .11,.25*(-1)**q)
for k,m in enumerate((59,62,66,71)): koy(can(m+12),T(k),.16); koy(testere(35,.25,800,.2),T(k),.4)
for q in range(8): koy(CLAP,T(N1-2+q/4),.08+.03*q)     # hizlanma oncesi trampet
n=int((T(N1)-T(N1-4))*SR); x=sosfilt(butter(2,[1500,9000],btype='band',fs=SR,output='sos'),rng.standard_normal(n))*np.linspace(0,1,n)**2; koy(x,T(N1-4),.07)
for m in(47,59,62,66,71,74): koy(testere(m,1.6,3000,.7),T(SON),.13); koy(can(m+12,1.8),T(SON),.07)
koy(KICK,T(SON),.7); koy(gurultu(1.7,.5,4000,15000),T(SON),.12)
for q in range(10): koy(zil(),T(SON)+q*.09,.16*(1-q/11),.3*(-1)**q)
for d,g in((.17,.14),(.29,.09)): k=int(d*SR); buf[k:]+=buf[:-k][:,::-1]*g*.6
buf=buf[:int(SURE*SR)]; k=int(.25*SR); buf[-k:]*=np.linspace(1,0,k)[:,None]
buf=np.tanh(buf/np.percentile(np.abs(buf),99.7)*.95)*.89
w=wave.open('muzik.wav','wb'); w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((buf*32767).astype('<i2').tobytes());w.close()
ok.append((SON,3))
open('nota.txt','w').write(f"{SURE} {B1} {B2} {N1} {SON} {len(ok)}\n"+''.join(f"{b} {T(b):.5f} {m}\n" for b,m in ok))
print(SURE,len(ok),'nota, en sik aralik',min(T(y[0])-T(x[0]) for x,y in zip(ok,ok[1:])))
