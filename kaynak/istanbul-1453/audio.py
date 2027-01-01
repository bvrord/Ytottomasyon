import numpy as np,json
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
Z=json.load(open('zaman.json'));SR=48000;D=Z['D'];N=int(SR*D);rng=np.random.default_rng(11)
s,e,k=Z['s'],Z['e'],Z['k'];T1=e[0]+.08;TK=s[2]-.05;TC=e[2]+.05;TA=TC+3.05;TB=s[4]-.15;TS=s[5]-.12;TF=s[6]-.1
dry=np.zeros((N,2));wet=np.zeros((N,2))
def add(x,t,g=1,pan=0,rv=.25):
    i=int(t*SR)
    if i<0 or i>=N:return
    x=x[:N-i];L=np.cos((pan+1)*np.pi/4)*1.2;R=np.sin((pan+1)*np.pi/4)*1.2
    st=np.stack([x*L,x*R],1)*g;dry[i:i+len(x)]+=st;wet[i:i+len(x)]+=st*rv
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

def hoof():
    t=tt(.09);return (np.sin(2*np.pi*(150*np.exp(-t*30)+70)*t)+lp(rng.normal(size=len(t)),1500)*.7)*np.exp(-t*48)
def gallop(a,b,g,bpm=108):
    x=a;u=60/bpm
    while x<b:
        for q,h in((0,1),(.17,.75),(.33,1.05)):
            f=min(1,(x-a)/.3+.4)*min(1,(b-x)/.6+.1);add(hoof(),x+q*u,.75*g*h*f,rng.uniform(-.5,.5),.12)
        x+=u
def ney(f,d):
    t=tt(d);v=1+.006*np.sin(2*np.pi*4.8*t)*np.clip(t*2-.3,0,1);ph=2*np.pi*np.cumsum(f*v*(1-.03*np.exp(-t*20)))/SR
    x=np.sin(ph)+.32*np.sin(2*ph)+.14*np.sin(3*ph)+bp(rng.normal(size=len(t)),f*1.5,min(f*6,15000))*.22
    return x*np.interp(t,[0,.09,max(d-.18,.1),d],[0,1,.8,0])*.3
def drum(a,b,bpm,g,pat):
    x=a;i=0;u=60/bpm/2
    while x<b-.03:
        p=pat[i%len(pat)]
        if p==1:add(davul(58),x,.75*g,0,.28)
        elif p==2:add(tek(),x,.36*g,.3,.25)
        elif p==3:add(davul(82,.35),x,.45*g,-.2,.25)
        x+=u;i+=1
def swordring():
    t=tt(1.3);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,d in((2310,5),(3720,6),(5480,8),(7150,11)))*.3+bp(rng.normal(size=len(t)),3000,11000)*np.exp(-t*24)

def roll(a,b,g):
    n=int((b-a)*SR);x=lp(rng.normal(size=n),190)*3;t=np.arange(n)/SR;x*=(1+.7*np.sin(2*np.pi*9*t))*np.minimum(1,np.minimum(t/.05,(b-a-t)/.3).clip(0));add(x,a,g,0,.15)
def creak(d=.6,f=170):
    t=tt(d);ph=np.cumsum(f*(1+.35*np.sin(2*np.pi*1.3*t)+.05*lp(rng.normal(size=len(t)),30)*40))/SR;x=(ph%1)**6;return bp(x-x.mean(),300,2600)*np.sin(np.pi*t/d)*1.6
def clank():
    t=tt(1.1);return sum(np.sin(2*np.pi*f*t+f)*np.exp(-t*d) for f,d in((410,6),(873,8),(1390,9),(2240,13),(3310,16)))*.35+lp(rng.normal(size=len(t)),2500)*np.exp(-t*30)*1.3
def sea(a,b,g):
    n=int((b-a)*SR);t=np.arange(n)/SR;add(bp(rng.normal(size=n),250,1500)*(1+.6*np.sin(2*np.pi*.33*t))*np.minimum(1,np.minimum(t/.3,(b-a-t)/.3).clip(0)),a,g,0,.1)
def splash():
    t=tt(1);return bp(rng.normal(size=len(t)),500,5000)*np.exp(-t*4.5)*np.minimum(1,t/.02)
n_=lambda n:261.63*2**(n/12)
tr=tt(D);td=s[4]+k[4][1]-.1
dr=sum(np.sin(2*np.pi*f*tr+p)*a for f,p,a in((58.3,0,1),(58.7,1,.8),(87.3,2,.5),(116.5,.4,.28)))
dr=lp(np.tanh(dr*.9),420)*np.interp(tr,[0,.1,TK-.1,TK+.2,TA,TB,td,td+.3,TS,TS+.4,D],[.8,.8,.7,.45,.9,.7,.6,1.1,.9,.3,0]);add(dr,0,.17,0,.1)
# 1
roll(0,T1,.5);add(boom(1.6),0,1,0,.3);add(whoosh(.9),0,.7);add(creak(.9),.3,.4,-.3);add(creak(.7,130),1.1,.4,.3);drum(0,T1,150,.9,[1,0,3,2,1,3,2,2]);add(crowd(T1),0,.35)
# 2
add(boom(),T1,.9,0,.4);add(clank(),T1+.05,.5,0,.4);sea(T1,TB,.13)
for i in range(5):add(clank(),T1+.7+i*.75,.13,(-1)**i*.5,.4)
drum(T1+.3,TK,104,.7,[1,0,0,2,3,0,2,0])
for i,(q,d) in enumerate(((0,.4),(1,.4),(4,.5),(1,.4),(0,.8))):add(zurna(n_(q),d),T1+.5+i*.45,.11,-.3,.6)
add(boom(1.2),TK,.5)
for i in range(3):add(tick(i==2),TC+i,.75,0,.3);add(davul(52,.6),TC+i,.6,0,.3);add(davul(52,.5),TC+i+.25,.35,0,.3)
r=whoosh(2.9);add(r*np.linspace(.1,1,len(r)),TC+.1,.5)
# 3
th=s[3]+k[3][0]+.45;f2=s[3]+k[3][1]
add(boom(),TA,.8,0,.35);drum(TA,th,156,.95,[1,2,3,2]);add(crowd(TB-TA-.2),TA,.35)
add(boom(),th,1.2,0,.5);add(clank(),th,1.0,0,.5);add(splash(),th,.7);add(creak(1.1,110),th+.2,.6)
drum(f2-.2,TB,150,.85,[1,3,2,2,1,2,3,2])
for i in range(36):x=f2-.3+rng.random()*(TB-f2-.2);add(arrow(),x,.22,rng.uniform(-.9,.9),.2);add(thud(),x+.5,.2,rng.uniform(-.8,.8),.2)
fl=rng.normal(size=int((TB-f2)*SR));add(bp(fl,300,2400)*np.minimum(1,np.arange(len(fl))/SR/.6)*(1+.5*lp(rng.normal(size=len(fl)),12)*30),f2,.16)
add(whoosh(.35),TB-.1,.8);add(swordring(),TB+.1,.3,.2,.6)
# 4 gece
ng=int((TS-TB)*SR);tn=np.arange(ng)/SR;cr=np.sin(2*np.pi*4300*tn)*(np.sin(2*np.pi*23*tn)>.2)*(np.sin(2*np.pi*.9*tn)>.1);add(cr*np.interp(tn,[0,.6,td-TB,td-TB+.2],[0,1,1,0]),TB,.022,.6,.1)
x=TB+.7
while x<td-.2:add(davul(50,.8),x,.55,0,.3);add(creak(.55,120),x+.15,.3,-.3);x+=.92
for o,q,d in((.6,0,.9),(1.7,1,.8),(2.6,4,1.0),(3.7,1,1.1)):
    if TB+o+d<td+.3:add(ney(n_(q+7),d),TB+o,.18,-.3,.9)
add(boom(1.6),td,.6,0,.5);x=td+.2
while x<TS-.25:add(davul(44,.35),x,1,0,.15);add(davul(40,.35),x+.2,.7,0,.15);x+=.8
# 5 sabah
cu=s[5]+k[5][0];add(ney(n_(7),1.0),TS+.05,.2,-.2,.9);sea(TS,D-.3,.12)
for i in range(4):
    t=tt(.25);add(np.sin(2*np.pi*np.cumsum(2400+900*np.sin(2*np.pi*14*t))/SR)*np.sin(np.pi*t/.25),TS+.25+i*.33,.05,.5,.5)
add(whoosh(.6),cu-.4,.6);add(boom(),cu+.1,1,0,.45)
for i,q in enumerate((0,4,7,12)):add(zurna(n_(q),1.5),cu+.15+i*.06,.13,(-.4,.4,-.2,.2)[i],.6)
drum(cu+.3,TF,140,.9,[1,2,3,2]);add(crowd(1.6),cu+.3,.25)
# 6
add(boom(1.8),TF,.8);drum(TF,D-.7,120,.8,[1,0,2,2,3,0,2,0]);c=s[6]+k[6][0]
for i,(q,d) in enumerate(((0,.3),(4,.3),(7,.3),(12,1.1))):add(zurna(n_(q),d),TF+.3+i*.3,.1,-.2,.6)
add(tick(True),c+.3,.4);add(tick(True),c+.5,.4);add(boom(1.2),c,.5)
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
