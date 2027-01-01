import numpy as np,wave,math
from scipy.signal import butter,sosfilt,sosfiltfilt
from yol import *
SR=48000;N=int(SURE*SR);T=np.arange(N)/SR;rng=np.random.default_rng(5)
st=np.arange(0,SURE,.01);D=[durum(t) for t in st];h=np.array([d['h'] for d in D]);hz=np.array([abs(d['w']*d['R']) for d in D]);I=lambda a:np.interp(T,st,a)
S=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
bp=lambda x,a,b:sosfilt(butter(2,[a,b],btype='band',fs=SR,output='sos'),x)
L=np.zeros(N);R=np.zeros(N)
def koy(x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0: x=x[-i:];i=0
    x=x[:max(0,N-i)];L[i:i+len(x)]+=x*g*math.sqrt((1-pan)/2);R[i:i+len(x)]+=x*g*math.sqrt((1+pan)/2)
# ruzgar
sp=np.clip(np.log10(1+hz)/3.2,0,1);hava=1-.85*S(7000,15000,h)
for k,Y in((0,L),(1,R)):
    n=rng.standard_normal(N);a=bp(n,120,500);b=bp(n,500,1800);c=bp(n,1800,6500)
    Y+=a*I(.10+.55*sp)*I(hava+.15)*.30+b*I(sp**1.5*hava)*.34+c*I(sp**3*hava)*.30
# gecis ugultusu
alt=[(a[0]+b[0])/2 for a,b in zip(U,U[1:])]
for i,t in enumerate(alt):
    if not -.2<t<SURE+.5: continue
    b=U[i+1][2];g=.10+.16*min(1,math.log10(max(b,4))/4);n=int(1.5*SR);x=rng.standard_normal(n);q=np.arange(n)/SR-.75;e=np.exp(-(q/.20)**2)
    koy((bp(x,90,700)*1.3+bp(x,700,5000)*.7)*e,t-.75,g*2.0);z=np.sin(2*np.pi*np.cumsum(140-70*np.tanh(q*7))/SR)*e;koy(z,t-.75,g*.9)
# zincir gicirtisi
def gicir(f0,s,yon):
    n=int(s*SR);t=np.arange(n)/SR;f=f0*(1+yon*.28*np.sin(np.pi*t/s)+.02*np.sin(2*np.pi*23*t));ph=2*np.pi*np.cumsum(f)/SR;x=np.sin(ph+2.2*np.sin(ph*1.5))+.5*np.sin(ph*2.76);return x*np.sin(np.pi*t/s)**2*(.6+.4*np.sign(np.sin(2*np.pi*38*t)))
for i,(t,y,hh,a) in enumerate(U):
    koy(bp(gicir(520 if y>0 else 430,.55,1),300,6000),t-.35,.045,-.5*y);koy(bp(gicir(610 if y>0 else 480,.35,-1),300,6000),t+.22,.032,.5*y)
    for k in range(3): c=rng.standard_normal(int(.05*SR))*np.exp(-np.arange(int(.05*SR))/SR/.008);koy(bp(c,1800,7000),t-.1+k*.13+.05*rng.random(),.05,.6*(-1)**k)
# zemin ortami: dalga+marti
al=1-S(60,500,h);w=bp(rng.standard_normal(N),250,2200);e=I(al)*(.55+.45*np.sin(2*np.pi*T/3.7));L+=w*e*.05;R+=np.roll(w,900)*e*.05
def marti(t,g,p):
    for k in range(3):
        n=int(.22*SR);q=np.arange(n)/SR;f=1500+700*np.sin(np.pi*q/.22)-900*q;ph=2*np.pi*np.cumsum(f)/SR;koy((np.sin(ph)+.5*np.sin(2*ph)+.25*np.sin(3*ph))*np.sin(np.pi*q/.22)**.7,t+k*.30,g,p)
marti(.5,.022,-.6);marti(4.6,.022,.6);marti(8.7,.014,-.2)
# kalp
t=8.2
while t<26.2:
    u=(t-8.2)/18
    for dd,g in((0,1),(.20,.7)):
        n=int(.2*SR);q=np.arange(n)/SR;koy(np.sin(2*np.pi*(62*q-60*q*q))*np.exp(-q/.05),t+dd,(.10+.22*u)*g)
    t+=1.05-.50*u
# muzik
f=lambda m:440*2**((m-69)/12)
def pluk(m,s=.45): n=int(s*SR);q=np.arange(n)/SR;F=f(m);return (np.sin(2*np.pi*F*q)+.5*np.sin(4*np.pi*F*q)*np.exp(-q*9)+.25*np.sin(6*np.pi*F*q)*np.exp(-q*16))*np.exp(-q/.13)*np.minimum(q/.003,1)
def ped(ms,t,s,g):
    n=int(s*SR);q=np.arange(n)/SR;x=0
    for m in ms:
        for d in(-.06,.06): x=x+np.sin(2*np.pi*f(m+d)*q+rng.random()*6)+.3*np.sin(4*np.pi*f(m+d)*q)
    koy(x/len(ms)*np.sin(np.pi*q/s)**.8,t,g)
AK=[(57,60,64),(57,60,64),(53,57,60),(55,59,62),(57,60,64),(58,62,65),(60,63,67),(61,65,68),(63,67,70),(64,68,71),(65,69,72),(60,64,67),(57,60,64)]
for i,(a,b) in enumerate(zip(U,U[1:])):
    A=AK[min(i,len(AK)-1)];s=b[0]-a[0];ped([m-12 for m in A],a[0]-.2,s+.5,.055+.006*i);koy(np.sin(2*np.pi*f(A[0]-24)*np.arange(int(s*SR))/SR)*np.sin(np.pi*np.arange(int(s*SR))/SR/s)**.5,a[0],.12)
    st_=s/(8 if i<5 else 12 if i<9 else 16);k=0;q=a[0]
    while q<b[0]-.02:
        m=A[(0,1,2,1)[k%4]]+12*(k//4%2)+(12 if i>=8 else 0);koy(pluk(m),q,.055,.4*(-1)**k);q+=st_;k+=1
for t,e in ETIKET:
    for k,m in enumerate((76,83)): koy(pluk(m,.9)*1.,t-.60+k*.09,.10)
    n=int(.25*SR);q=np.arange(n)/SR;koy(np.sin(2*np.pi*(70*q+8*(1-np.exp(-q*30))))*np.exp(-q/.07),t-.6,.20)
# son dusus
n=int(2.0*SR);q=np.arange(n)/SR;koy(np.sin(2*np.pi*np.cumsum(1300*np.exp(-q*1.35))/SR)*np.sin(np.pi*q/2)**1.5,25.55,.05);koy(bp(rng.standard_normal(n),300,7000)*(q/2)**2,25.0,.28)
B=np.stack([L,R],1)
for d,g in((.11,.20),(.23,.13),(.37,.08)): k=int(d*SR);B[k:]+=B[:-k][:,::-1]*g
B=np.tanh(B/np.percentile(np.abs(B),99.6)*.95)*.86;k=int(.03*SR);B[:k]*=np.linspace(0,1,k)[:,None];B[-k:]*=np.linspace(1,0,k)[:,None]
w=wave.open('ses.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((B*32767).astype('<i2').tobytes());w.close()
for i in range(0,29,3): print(i,'%.1f'%(20*np.log10(B[i*SR:(i+3)*SR].std()+1e-6)),end=' | ')
