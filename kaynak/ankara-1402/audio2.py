import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
import json
Z=json.load(open('zaman.json'));KK=np.array(Z['K']);M=lambda o:float(np.interp(o,KK[:,1],KK[:,0]))
SR=48000;D=Z['D'];RAW=False;N=int(SR*D);rng=np.random.default_rng(3)
T=dict(map=2.9,ask=5.5,A=9.0,rew=17.6,B=18.5,R=27.4,cta=31.6)
dry=np.zeros((N,2));wet=np.zeros((N,2))
def add(s,t,g=1,pan=0,rv=.25):
    i=int((t if RAW else M(t))*SR)
    if i<0 or i>=N:return
    s=s[:N-i]; L=np.cos((pan+1)*np.pi/4)*1.2;R=np.sin((pan+1)*np.pi/4)*1.2
    st=np.stack([s*L,s*R],1)*g; dry[i:i+len(s)]+=st; wet[i:i+len(s)]+=st*rv
tt=lambda d:np.arange(int(d*SR))/SR
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2): return sosfilt(butter(o,a,'low',fs=SR,output='sos'),x)
def hp(x,a,o=2): return sosfilt(butter(o,a,'high',fs=SR,output='sos'),x)
def davul(f=62,d=.7):
    t=tt(d);ph=2*np.pi*np.cumsum(f*(1+1.6*np.exp(-t*32)))/SR
    return np.tanh((np.sin(ph)*np.exp(-t*6.5)+.35*lp(rng.normal(size=len(t)),900)*np.exp(-t*45))*1.8)
def tek(d=.16):
    t=tt(d);return (bp(rng.normal(size=len(t)),900,3600)*1.4+np.sin(2*np.pi*330*t)*.5)*np.exp(-t*38)
def boom(d=2.2):
    t=tt(d);ph=2*np.pi*np.cumsum(34+70*np.exp(-t*9))/SR
    return np.tanh((np.sin(ph)*np.exp(-t*2.2)+lp(rng.normal(size=len(t)),500)*np.exp(-t*9)*.8)*1.7)
def tick(hi=False):
    t=tt(.12);f=1500 if hi else 1050;return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.7*t))*np.exp(-t*55)
def whoosh(d,up=True):
    t=tt(d);n=rng.normal(size=len(t));out=np.zeros(len(t));B=8
    for k in range(B):
        a=300*1.45**k; c=(k+.5)/B; pos=t/d if up else 1-t/d
        out+=bp(n,a,min(a*1.45,20000))*np.exp(-((pos-c)/.2)**2)
    return out*np.sin(np.pi*t/d)**.7
def trumpet(d=1.35):   # fil sesi
    t=tt(d);u=t/d
    f=np.interp(u,[0,.12,.45,.7,1],[330,620,790,700,380])*(1+.022*np.sin(2*np.pi*27*t)+.012*np.interp(np.arange(len(t)),np.arange(0,len(t),240),rng.normal(size=len(range(0,len(t),240)))))
    ph=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(ph*k)/k**.8 for k in range(1,12))
    x=np.tanh(x*1.5+.55*rng.normal(size=len(t)));x=bp(x,420,1500)*1.1+bp(x,2000,3600)*.6
    return x*np.interp(u,[0,.05,.75,1],[0,1,.8,0])
def zurna(f,d):
    t=tt(d);v=1+.007*np.sin(2*np.pi*5.6*t)*np.clip(t*4,0,1);g=1-.045*np.exp(-t*28)
    ph=2*np.pi*np.cumsum(f*v*g)/SR;x=sum(np.sin(ph*k)*a for k,a in((1,.6),(2,1),(3,.85),(4,.5),(5,.42),(6,.25),(7,.15)))
    return x*np.interp(t,[0,.025,max(d-.07,.03),d],[0,1,.75,0])*.32
def crowd(d):
    t=tt(d);n=rng.normal(size=len(t));m=1+.5*lp(rng.normal(size=len(t)),6)*60
    return (bp(n,300,800)+.6*bp(n,900,1700))*np.clip(m,.2,2)*np.minimum(1,np.minimum(t/.5,(d-t)/.6))
def arrow():
    d=.42;t=tt(d);return bp(rng.normal(size=len(t)),1800,6500)*np.interp(t,[0,.3,.36,d],[0,1,.6,0])**2
def thud():
    t=tt(.12);return lp(rng.normal(size=len(t)),1300)*np.exp(-t*50)*2.2
# alt drone
t=np.interp(tt(D),KK[:,0],KK[:,1]);tr=tt(D);dr=sum(np.sin(2*np.pi*f*tr+p)*a for f,p,a in((73.4,0,1),(73.9,1,.8),(110,2,.5),(146.8,.4,.28)))
dr=lp(np.tanh(dr*.9),420)*np.interp(t,[0,.3,5.4,5.7,8.9,9.1,17.5,17.7,18.6,27.2,27.6,31.6,34,35],[.6,.9,.9,.5,.8,1,.8,.35,.8,.8,.6,.55,.5,0])
add(dr,0,.17,0,.1)
# kanca: fil adimlari
RAW=True
k=0
while .24+k*.491<M(2.9)-.15:
    x=.24+k*.491;add(davul(46,.9),x,.8+.04*k,(-1)**k*.25,.35);add(thud(),x,.5);k+=1
RAW=False
add(trumpet(),.05,.5,-.1,.5);add(trumpet(1.0),1.75,.34,.45,.6)
add(whoosh(.5),2.55,.7)
add(boom(),2.9,.75,0,.3)
# ritim (dum tek) 
def groove(a,b,bpm=132,g=1,dense=True):
    global RAW
    a,b=M(a),M(b);RAW=True
    s=60/bpm/2;x=a;i=0;pat=[1,0,2,2,1,0,2,0] if dense else [1,0,0,0,2,0,0,0]
    while x<b-.03:
        p=pat[i%8]
        if p==1:add(davul(66),x,.72*g,0,.22)
        elif p==2:add(tek(),x,.42*g,.3,.25)
        elif dense:add(tek(.07),x,.13*g,-.3,.2)
        x+=s;i+=1
    RAW=False
groove(2.9,5.4,112,.75);groove(9.0,15.9,140,1);groove(20.9,25.5,126,.85);groove(18.5,20.9,126,.6,False)
groove(31.6,34.2,118,.8)
# geri sayim
add(boom(1.2),5.5,.5);
for k in range(3): add(tick(k==2),5.9+k,.75,0,.3);add(davul(52,.6),5.9+k,.6,0,.3);add(davul(52,.5),6.15+k,.35,0,.3)
r=whoosh(2.9);add(r*np.linspace(.1,1,len(r)),6.05,.55)
add(boom(),9.0,.9,0,.35);add(trumpet(1.1),9.15,.22,.4,.6)
add(crowd(M(16)-M(9)),9.0,.5,0,.3)
for v in range(3):
    for k in range(16):
        x=9.75+v*.75+rng.random()*.4;add(arrow(),x,.23,rng.uniform(-.8,.8),.2);add(thud(),x+.6,.2,rng.uniform(-.8,.8),.2)
# zurna hicaz ezgisi
Dn=293.66;h=lambda n:Dn*2**(n/12)
mel=[(0,1),(1,1),(4,1),(5,1),(4,2),(1,1),(4,1),(5,1),(7,1),(8,1),(7,1),(5,1),(4,1),(1,2),(0,2)]
def tune(a,b,unit,g,sh=0):
    global RAW
    a,b=M(a),M(b);RAW=True;g*=.7;x=a;i=0
    while x<b:
        n,l=mel[i%len(mel)];d=l*unit
        if x+d>b+.02:break
        add(zurna(h(n+sh),d*.96),x,g,-.2,.4);x+=d;i+=1
    RAW=False
tune(9.43,15.6,.2143,.20);tune(20.9,25.3,.238,.17,5);tune(31.85,34.1,.254,.14)
add(whoosh(.6),11.7,.45);add(boom(1.6),11.85,.6,.3,.4)   # taraf degistirme
add(trumpet(.9),13.9,.2,-.5,.6)
add(whoosh(.35),15.6,.7);add(boom(),15.95,1.05,0,.45)
# geri sarma
q=tt(.85);f=np.interp(q/.85,[0,.5,1],[500,2600,900]);sc=np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.3*np.sin(2*np.pi*17*q)))/SR))*.3+rng.normal(size=len(q))*.35
add(bp(sc,500,4500)*np.minimum(1,np.minimum(q/.03,(.85-q)/.06)),17.6,.42,0,.15)
# B sonu
add(boom(1.6),18.5,.6)
w=rng.normal(size=int(1.6*SR));wt=tt(1.6);add(bp(w,500,2400)*np.interp(wt,[0,.4,1.6],[.6,.8,0])*(1+.6*np.sin(2*np.pi*9*wt)),18.6,.35,-.6,.2)
for k in range(5):add(thud(),18.65+k*.09,.7,-.5,.3)
add(crowd(M(23.5)-M(20.9)),20.9,.2)
for v in range(3):
    for k in range(13):
        x=23.85+v*.7+rng.random()*.4;add(arrow(),x,.2,rng.uniform(-.8,.8),.2);add(thud(),x+.6,.18,rng.uniform(-.8,.8),.2)
add(trumpet(1.2),23.6,.16,.5,.8)
add(whoosh(.35),25.25,.7);add(boom(),25.6,.95,0,.45);
for i,n in enumerate((0,4,7,12)):add(zurna(h(n),1.1),25.62+i*.05,.11,(-.4,.4,-.2,.2)[i],.6)
# gercek
add(whoosh(.4),27.05,.5);add(boom(2.6),27.4,.9,0,.5)
for x in(28.5,29.3,30.2,31.0):add(davul(48,1),x,.5,0,.45)
add(zurna(h(1),.5),29.3,.1,0,.8);add(zurna(h(0),1.5),29.8,.12,0,.8)
add(boom(1.4),31.6,.7);add(tick(True),31.95,.3);add(davul(60),32.6,.8,0,.3)
# oda yankisi
it=tt(1.9);ir=np.stack([hp(lp(rng.normal(size=len(it)),5200),180)*np.exp(-it*3.4) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
rv=np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1)
m=dry+rv
v=np.load('voice.npy');v=np.pad(v,(0,max(0,N-len(v))))[:N]
e=np.abs(v);k=int(.04*SR);e=np.convolve(e,np.ones(k)/k,'same');a=(e>.012).astype(float);k=int(.14*SR);a=np.convolve(a,np.ones(k)/k,'same').clip(0,1)
m=np.tanh(m*1.1)*(1-.72*a)[:,None]*.62
vr=np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)*.035
m=m+v[:,None]*1.9+vr
m*=np.interp(np.arange(N)/SR,[0,.01,D-.6,D],[0,1,1,0])[:,None];m=np.tanh(m*.95);m*=.89/np.abs(m).max()
wavfile.write('mix.wav',SR,(m*32767).astype(np.int16))
b=(dry+rv);vm=np.sqrt((v[e>.012]**2).mean())*1.9;mu=np.sqrt(((np.tanh(b*1.1)*(1-.72*a)[:,None]*.62)[e>.012]**2).mean());print('ses/muzik farki dB',round(20*np.log10(vm/mu),1),'sure',D)
