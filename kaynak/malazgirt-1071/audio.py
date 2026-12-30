import numpy as np,json
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
Z=json.load(open('zaman.json'));SR=48000;D=Z['D'];N=int(SR*D);rng=np.random.default_rng(11)
s,e,k=Z['s'],Z['e'],Z['k'];TM=e[0]+.1;TASK=s[1]+k[1][0]-.05;TC=e[1]+.1;TA=TC+3.1;TB=s[3]-.1;TR=s[6]-.12;TF=s[7]-.1;TE=s[8]-.1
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
tr=tt(D);dr=sum(np.sin(2*np.pi*f*tr+p)*a for f,p,a in((65.4,0,1),(65.9,1,.8),(98,2,.5),(130.8,.4,.28)))
dr=lp(np.tanh(dr*.9),420)*np.interp(tr,[0,.3,TASK-.1,TASK+.2,TA,TB,TB+.3,TR,TR+.4,TF,D],[.5,.8,.8,.45,.8,.8,1,1,.7,.5,0]);add(dr,0,.17,0,.1)
n_=lambda n:261.63*2**(n/12)
gallop(0,TASK,.9);drum(0,TASK,150,.85,[1,0,3,2,1,0,2,2])
for i,q in enumerate((0,1,4,5,7,5,4,1,0)):add(zurna(n_(q+7),.3),.35+i*.2 if i<8 else 2.0,.16,-.2,.4)
for i in range(16):add(arrow(),.2+rng.random()*(TM-.4),.13,rng.uniform(-.8,.8),.2)
add(whoosh(.5),TM-.35,.6);add(boom(),TM,.7,0,.3)
add(boom(1.2),TASK,.5)
for i in range(3):add(tick(i==2),TC+i,.75,0,.3);add(davul(52,.6),TC+i,.6,0,.3);add(davul(52,.5),TC+i+.25,.35,0,.3)
r=whoosh(2.9);add(r*np.linspace(.1,1,len(r)),TC+.15,.5)
# tuzak
t1=s[2]+k[2][0];t2=s[2]+k[2][1]
add(boom(),TA,.9,0,.35);gallop(TA,e[2],.9,126);drum(TA,t2,160,.95,[1,2,3,2,1,3,2,2]);add(crowd(TB-TA-.4),TA,.4,0,.3)
add(whoosh(.5),t1-.35,.5);add(boom(1.6),t1,.8,0,.4)
for i in range(46):x=t1+.4+rng.random()*max(.5,e[2]-t1-.4);add(arrow(),x,.2,rng.uniform(-.9,.9),.2);add(thud(),x+.5,.17,rng.uniform(-.8,.8),.2)
add(boom(),t2+.05,1,0,.45);add(swordring(),t2+.05,.12,0,.5)
# kilic gecisi
add(whoosh(.35),TB-.1,.8);add(swordring(),TB+.1,.3,.2,.6)
# gece: ruzgar, ney, yavas davul
w=rng.normal(size=int((TR-TB)*SR));wt=tt((TR-TB))[:len(w)];w=w[:len(wt)];add(bp(w,250,900)*(1+.6*np.sin(2*np.pi*.31*wt))*np.interp(wt,[0,.6,wt[-1]-.4,wt[-1]],[0,1,1,0]),TB,.16,0,.2)
for x,q,d in((.5,0,.9),(1.5,1,.7),(2.3,4,.6),(3.0,1,1.2),(4.4,0,1.0),(5.6,-2,.6),(6.3,0,1.3)):
    if TB+x+d<TR:add(ney(n_(q+7),d),TB+x,.2,-.3,.9)
drum(TB+.7,s[5]+k[5][0]-.3,66,.7,[1,0,0,3])
add(crowd(3.2),s[4]+k[4][0]-.1,.33,.4,.4);add(boom(1.6),s[4]+k[4][0],.55)
gallop(s[4]+k[4][0]+.1,s[5],.45,132)
t3=s[5]+k[5][0];add(whoosh(.6),t3-.5,.5);add(boom(),t3,.9,0,.4);gallop(t3,TR,1.0,138);drum(t3,TR,160,.9,[1,2,3,2])
for i in range(20):x=t3+.7+rng.random()*max(.4,TR-t3-.8);add(arrow(),x,.18,rng.uniform(-.9,.9),.2)
# otag
add(boom(2.6),TR,.9,0,.5);fi=rng.random(int((D-TR)*SR));fi=(fi>.99985)*rng.uniform(.4,1,len(fi));add(bp(np.convolve(fi,np.exp(-np.arange(400)/70))[:len(fi)],900,6000)*5,TR,.32,0,.2)
for x,q,d in((.6,0,1.1),(1.9,1,.9)):add(ney(n_(q+7),d),TR+x,.17,0,.9)
for i,q in enumerate((0,4,7,12)):add(ney(n_(q),2.3),TF+.9+i*.07,.13,(-.4,.4,-.2,.2)[i],.8)
add(boom(1.4),TF+.9,.4);add(boom(1.4),TE,.7);drum(TE,D-.8,118,.75,[1,0,2,2,3,0,2,0])
for i in range(3):add(tick(True),TE+.35+i*.22,.4,0,.3)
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
