# Beethoven, Neseye Ovgu (1824, kamu mali): her carpma siradaki notayi calar. Butun sesler sentez.
import numpy as np,wave
from scipy.signal import butter,sosfilt
SR=48000;rng=np.random.default_rng(5)
O=[l.split() for l in open('olay.txt')];O=[(int(a),float(b),int(c),float(d)) for a,b,c,d in O];K=O[-1][1];SURE=K+3.4
buf=np.zeros((int(SURE*SR)+SR*2,2));f=lambda m:440*2**((m-69)/12)
def koy(x,t,g=1,p=0):
    i=int(t*SR);p=np.clip(p,-1,1);x=x[:len(buf)-i];buf[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2);buf[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)
def T(s): return np.arange(int(s*SR))/SR
def marimba(m,s=.9):
    t=T(s);F=f(m);return (np.sin(2*np.pi*F*t)*np.exp(-t*5.5)+.42*np.sin(2*np.pi*F*3.98*t)*np.exp(-t*17)+.16*np.sin(2*np.pi*F*9.9*t)*np.exp(-t*45)+.18*np.sin(2*np.pi*F*2*t)*np.exp(-t*8))*np.minimum(t/.0015,1)
def can(m,s=1.4):
    t=T(s);F=f(m);return (np.sin(2*np.pi*F*t+1.4*np.exp(-t*8)*np.sin(2*np.pi*F*3.5*t))*np.exp(-t*3))*np.minimum(t/.002,1)
def gur(s,d,lo,hi): return sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),rng.standard_normal(int(s*SR)))*np.exp(-T(s)/d)
def pad(ms,s,lp=900):
    t=T(s);x=0
    for m in ms:
        for d in(-.06,.06): x=x+2*((f(m+d)*t+rng.random())%1)-1
    return sosfilt(butter(2,lp,fs=SR,output='sos'),x/len(ms)/2)*np.minimum(t/.25,1)*np.minimum((s-t)/.25,1)
E4,F4,G4,A4,B4,C5,D5=78,79,81,83,76,74,69   # Re majorde: fa#=78 sol=79 la=81 mi=76 re=74 la(pes)=69
M=[78,78,79,81,81,79,78,76,74,74,76,78,78,76,76, 78,78,79,81,81,79,78,76,74,74,76,78,76,74,74,
   76,76,78,74,76,78,79,78,74,76,78,79,78,76,74,76,69, 78,78,79,81,81,79,78,76,74,74,76,78,76,74,74]
n=0
for tip,t,i,x in O:
    if tip==1: koy(marimba(M[n%len(M)]),t,.36,x*.6);koy(can(M[n%len(M)]+12,.6),t,.05,-x*.6);n+=1
    else:
        koy(gur(.5,.10,2500,12000),t,.20,x);tt=T(.3);koy(np.sin(2*np.pi*(52*tt+90*.03*(1-np.exp(-tt/.03))))*np.exp(-tt/.10),t,.62)
        for j,m in enumerate((86,90,93)): koy(can(m,.8),t+.035*j,.055,(j-1)*.5)
print('nota',n,'cikis',K)
AK=[(50,57,62,66),(45,57,61,64),(47,59,62,66),(43,55,59,62)];b=60/112;SONH=O[-2][1]
t=0;k=0
while t<K:                     # hafif zemin ve vurus
    d=min(4*b,K-t); 
    if d>.6: koy(pad(AK[k%4],d),t,.10)
    t+=4*b;k+=1
q=0;t=0
while t<K-.05:
    g=.16 if t<SONH else .30;tt=T(.16);koy(np.sin(2*np.pi*(50*tt+80*.025*(1-np.exp(-tt/.025))))*np.exp(-tt/.055),t,g);koy(gur(.05,.012,7000,15000),t+b/2,.05 if t<SONH else .09);t+=b;q+=1
s=K-SONH;tt=T(s);r=sosfilt(butter(2,[600,5000],btype='band',fs=SR,output='sos'),rng.standard_normal(len(tt)))*(tt/s)**2.5;koy(r,SONH,.09)
for z in range(25,30):         # son 5 saniye tik tak
    if z<K: koy(marimba(98,.12),z,.16)
for j,m in enumerate((62,66,69,74,78,81,86)): koy(can(m+(12 if j>3 else 0),2.4),K+.05*j,.11,(j-3)/4);koy(marimba(m,1.4),K+.05*j,.20)
koy(gur(1.8,.45,3000,14000),K,.20);tt=T(.5);koy(np.sin(2*np.pi*(44*tt+150*.04*(1-np.exp(-tt/.04))))*np.exp(-tt/.18),K,.8);koy(pad((50,57,62,66,69),3.2,1500),K,.17)
for j,m in enumerate((78,79,81,86)): koy(marimba(m,1.2),K+1.3+j*.16,.26)
for d,g in((.13,.16),(.23,.10)): i=int(d*SR);buf[i:]+=buf[:-i][:,::-1]*g*.7
buf=buf[:int(SURE*SR)];i=int(.3*SR);buf[-i:]*=np.linspace(1,0,i)[:,None];buf=np.tanh(buf/np.percentile(np.abs(buf),99.8)*.95)*.89
w=wave.open('ses.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((buf*32767).astype('<i2').tobytes())
