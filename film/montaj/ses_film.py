import json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
sr=48000;r=np.random.RandomState(3);J=json.load(open('zaman.json'));S=J['sure'];B=np.r_[0,np.cumsum(S)];T=B[-1];n=int(T*sr);KN={k['no']:k for k in J['kon']}
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=sr,output='sos'),x);lp=lambda x,a:sosfilt(butter(2,a,'low',fs=sr,output='sos'),x);hp=lambda x,a:sosfilt(butter(2,a,'high',fs=sr,output='sos'),x)
nm=lambda x:x/np.sqrt((x**2).mean()+1e-12);tt=np.arange(n)/sr
ses=np.zeros(n);muz=np.zeros((n,2));fx=np.zeros((n,2));yank=np.zeros(n)
def ek(h,a,x,pan=0):
    i=int(a*sr)
    if i<0 or i>=n: return
    k=min(len(x),n-i);h[i:i+k]+=x[:k,None]*np.array([1-max(0,pan),1+min(0,pan)]) if h.ndim==2 else x[:k]
def zarf(*p): return np.interp(tt,[q[0] for q in p],[q[1] for q in p])
ke=lambda no,w,y=0:B[no]+KN[no]['bas'][[i for i,x in enumerate(KN[no]['kel']) if x.startswith(w)][0]]+y
# --- konusma
for k in J['kon']:
    w,hz=sf.read(f"sesy/s{k['no']:02d}.wav");w=w if w.ndim==1 else w.mean(1);w=w[int(k['kes'][0]*hz):int(k['kes'][1]*hz)];w=resample_poly(w,sr,hz) if hz!=sr else w
    w=hp(w,70);m=np.abs(w)>.02*np.abs(w).max();w=w/np.sqrt((w[m]**2).mean())*.105;f=int(.02*sr);w[:f]*=np.linspace(0,1,f);w[-f:]*=np.linspace(1,0,f)
    w=np.tanh(w*1.25/.5)*.5/1.25*1.0;g={'ANNE':1.12,'DEDE':1.05,'DENIZ':1.05}.get(k['kim'],1.0);ek(ses,B[k['no']]+k['on'],w*g)
    if k['kim']!='N': ek(yank,B[k['no']]+k['on'],w*(.34 if k['no'] in(28,30,31) else .13))
# --- enstruman
fr=lambda m:440*2**((m-69)/12)
def piyano(a,m,g=.1,sn=4.5,pan=0):
    u=np.arange(int(sn*sr))/sr;f=fr(m);x=sum(q*np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*u)*np.exp(-u*(.55+.42*h)*(f/300)**.4) for h,q in enumerate((1,.52,.28,.17,.09,.05),1));x*=np.minimum(1,u/.006)*np.minimum(1,(sn-u)/.3);k=bp(r.randn(1800),200,1800)*np.exp(-np.arange(1800)/250)*.25;x[:1800]+=k;ek(muz,a,g*x,pan)
def yayli(a,b,ms,g,gir=1.5,cik=1.8,pr=1800):
    sn=b-a;u=np.arange(int(sn*sr))/sr
    for j,m in enumerate(ms):
        x=0
        for d in(-.07,0,.06):
            f=fr(m+d);ph=2*np.pi*f*u+.25*np.sin(2*np.pi*(4.9+.2*j)*u+j)*min(1,f/250)+j*2+d*40;x=x+sum(np.sin(h*ph)/h**1.35 for h in range(1,9))
        x=lp(x,pr);x*=np.clip(u/gir,0,1)**1.3*np.clip((sn-u)/cik,0,1);ek(muz,a,g*.33*x,(-.35,.3,-.1,.4,0)[j%5])
def titre(a,b,m,g):  # gerilim
    u=np.arange(int((b-a)*sr))/sr;x=sum(np.sin(2*np.pi*fr(q)*h*u+q)/h**1.5 for q in m for h in range(1,7));ek(muz,a,g*lp(x,1500)*(.6+.4*np.abs(np.sin(2*np.pi*6.3*u)))*np.minimum(1,u/1.2)*np.clip((b-a-u)/.5,0,1))
def nabiz(a,b,g,h=1.0):
    q=a
    while q<b-.2:
        for d,k in((0,1),(.26,.6)): u=np.arange(int(.4*sr))/sr;ek(muz,q+d,g*k*np.sin(2*np.pi*(52*u+2.2*(1-np.exp(-u*22))))*np.exp(-u*11))
        q+=h
AK={'Am':(45,57,60,64),'F':(41,53,57,60),'C':(48,55,60,64),'G':(43,55,59,62),'Dm':(38,50,57,65),'E':(40,52,56,64),'Em':(40,52,55,59),'Fm':(41,53,56,60)}
def parca(a,b,dizi,bar,g,yg=0,mel=None,arp=True):
    i=0;q=a
    while q<b-.4:
        A=AK[dizi[i%len(dizi)]];piyano(q,A[0],g*.9,bar+1.5,-.3)
        if arp:
            for j,s in enumerate((1,2,3,2)):
                if q+bar*(j+1)/5<b: piyano(q+bar*(j+1)/5,A[s],g*(.42+.1*r.rand()),3,(-.1,.1,.25,.1)[j])
        if mel:
            for p,m in mel[i%len(mel)]:
                if q+p*bar<b: piyano(q+p*bar,m,g*.95,4,.2)
        if yg: yayli(q-.3,min(b+1,q+bar+1.0),[A[0]+12,*A[1:]],yg,1.0,1.2)
        q+=bar;i+=1
M1=[((0,76),(.5,74)),((0,72),(.6,69)),((0,71),(.5,67)),((0,69),)];M2=[((0,69),(.35,72),(.7,76)),((0,77),(.5,76)),((0,72),(.4,74),(.75,76)),((0,74),(.5,71))]
# --- muzik
yayli(0,B[4]+1,(33,45,52),.030,2,3,500);[piyano(t,m,.060,5,.2) for t,m in((.3,76),(1.1,72),(1.9,71),(3.2,69))];i=0;q=B[1]
while q<B[4]-.5: piyano(q,(69,64,60,64,68,64)[i%6],.040,4,.15*(-1)**i);q+=1.15;i+=1
titre(ke(4,'Elindeki')-.6,B[6]+.8,(57,58,64),.010);nabiz(B[6]+.3,B[7],.16,.85)
titre(B[7],B[8]+.5,(45,52,57),.008);yayli(B[7],B[9],(45,52,60),.018);titre(ke(8,'Kendi')-.1,B[9],(69,70,76),.012);ek(muz,ke(8,'Kendi'),.30*np.sin(2*np.pi*46*np.arange(sr*2)/sr)*np.exp(-np.arange(sr*2)/sr*2.4))
nabiz(B[9],B[10],.13,1.05);yayli(B[9],B[10]+.5,(40,47,52),.030);nabiz(B[10],B[11]+.3,.20,.62);titre(B[10],B[11],(52,53,59),.012);titre(B[11],B[12]+.3,(45,46,52),.011);nabiz(B[11],B[12],.16,.9);yayli(B[12],B[13]+1,(45,52,57),.022)
parca(B[13]+.2,B[16]+.2,['Am','F','C','G'],3.3,.050,.010);parca(B[16]+.4,B[19],['Am','Em','F','E'],3.4,.045,.014,None,False);yayli(B[18],B[19]+.3,(45,57,60,64),.016)
parca(B[20]+.2,B[22],['F','C'],3.2,.052,.016,M1);parca(B[22],B[25]-.3,['Am','F','C','G'],3.3,.056,.018,M1)
[piyano(B[25]+t,m,.055,5,0) for t,m in((.8,76),(2.6,72),(4.3,69))];yayli(B[26],B[28],(45,52,60),.018);titre(ke(27,'hiç')-.3 if any(x.startswith('hiç') for x in KN[27]['kel']) else B[27],B[28],(64,65),.008)
parca(B[28]+.3,B[30],['F','G','Am','C'],3.3,.056,.020,M2);parca(B[30],B[32],['F','C','G','Am'],3.3,.062,.027,M2);w3=ke(32,'Masada')
parca(B[32],w3-.2,['Dm','E'],3.0,.055,.022,M1);[piyano(w3+.15+i*.16,m,.085,6,-.3+.15*i) for i,m in enumerate((41,53,57,60,64,69,72))];yayli(w3-.4,B[33]+.2,(41,53,57,60,65),.036,1.0,1.3)
yayli(B[34]-.6,B[36]+.5,(38,50,57,62,65),.026,1.5,1.5);nabiz(B[34]+.3,B[35],.14,1.1);[piyano(t,m,.07,5,.1) for t,m in((ke(34,'kendisi'),74),(ke(34,'kendisi')+.5,69))]
parca(B[36]+.1,T-.6,['F','G','Am'],2.9,.064,.026,M2);yayli(T-4.2,T,(45,57,60,64,69),.030,1,1.6)
# --- efektler
W=nm(bp(r.randn(n),160,750))*(.62+.38*np.sin(tt*.55)*np.sin(tt*.23+1));W2=nm(bp(r.randn(n),500,1500))*(.5+.5*np.sin(tt*.8+2))
dis=zarf((0,.6),(B[1]-.1,.6),(B[1],1.3),(B[4],1.0),(B[5],.6),(B[7]-.05,.6),(B[7],.10),(B[10]-.05,.10),(B[10],1),(B[14]-.1,.9),(B[14],.13),(B[22]-.05,.13),(B[22],.05),(B[23],.12),(B[25]-.05,.12),(B[25],.02),(B[30]-.1,.02),(B[30],.9),(B[31]-.05,.9),(B[31],.08),(B[32],.02),(ke(33,'Deniz')+.2,.03),(ke(33,'Deniz')+.9,.35),(T,.35))
fx+=(.021*W*dis)[:,None];fx[:,0]+=.006*W2*dis;fx[:,1]+=.006*np.roll(W2,9000)*dis
ates=np.zeros(n);k=np.where(r.rand(n)<9/sr)[0]
for i in k: u=np.exp(-np.arange(700)/r.uniform(30,140));x=u*r.randn(700)*r.rand()**2;j=min(700,n-i);ates[i:i+j]+=x[:j]
ic=zarf((0,0),(B[7]-.1,0),(B[7],1),(B[10]-.1,1),(B[10],0),(B[14]-.1,0),(B[14],.9),(B[22]-.1,.9),(B[22],0),(B[23]-.05,0),(B[23],.9),(B[25]-.05,.9),(B[25],.15),(B[28],.15),(B[30]-.05,.15),(B[30],0),(B[31]-.1,0),(B[31],.8),(B[32],.2),(B[33],0),(T,0));fx+=(.05*bp(ates,300,6000)*ic+.004*nm(lp(r.randn(n),180))*ic)[:,None]
def adim(a,b,h,g,kar=1,pan=0):
    q=a
    while q<b-.1:
        m=int(.20*sr);e=np.sin(np.pi*np.linspace(0,1,m)**.5)**2
        ek(fx,q,g*(nm(bp(r.randn(m),600,4200))*e*.55+nm(bp(r.randn(m),90,300))*e**3*.5) if kar else g*1.3*nm(bp(r.randn(m),70,420))*np.exp(-np.arange(m)/sr*26),pan);q+=h*(1+.05*r.randn())
adim(.2,B[1]-.2,.63,.018);adim(B[3],B[4]-.2,.70,.022);adim(B[10],B[10]+.60*S[10],.35,.030);adim(B[11]+.1,B[11]+.85*S[11],.57,.034,1,-.3);adim(B[13],B[14]-.1,.63,.026);adim(B[13]+.25,B[14]-.1,.66,.020,1,.3);adim(B[30]+.62*S[30],B[31]-.2,.6,.018);adim(B[33]+.9,ke(33,'Deniz')-.1,.62,.05,0)
def gicir(a,sn,g):
    u=np.arange(int(sn*sr))/sr;f=230+140*np.sin(u*2.1/sn)+30*np.sin(u*17);p=np.cumsum(f)/sr;x=np.sign(np.sin(2*np.pi*p))*(np.sin(2*np.pi*p*.25)>.2);ek(fx,a,g*bp(x,500,2600)*np.sin(np.pi*u/sn)**.7)
gicir(B[4]+.5,1.1,.030);gicir(ke(33,'Deniz')+.1,1.0,.030)
def tak(a,g,f0=150): u=np.arange(int(.25*sr))/sr;ek(fx,a,g*(np.sin(2*np.pi*(f0*u+1.5*(1-np.exp(-u*60))))*np.exp(-u*26)+.5*bp(r.randn(len(u)),300,1800)*np.exp(-u*70)))
tak(B[4]+.45,.15,110)
d0=KN[4]['bas'][KN[4]['kel'].index('Elindeki')]+.35+.62
for i in range(26): u=np.arange(int(.5*sr))/sr;f0=r.uniform(2400,8200);ek(fx,B[4]+d0+r.exponential(.07),r.uniform(.01,.045)*np.sin(2*np.pi*f0*u)*np.exp(-u*r.uniform(12,45)),r.uniform(-.4,.4))
ek(fx,B[4]+d0,.16*hp(r.randn(int(.2*sr)),1800)*np.exp(-np.arange(int(.2*sr))/sr*38))
kp=B[33]+.45
for d in(0,.34,.68): tak(kp+d,.34,135)
tak(B[3]+.1,.0);tak(B[14]+.25,.10,120)
for a,sn,g in((ke(26,'Üstünde')-.9,.5,.018),(B[28]+.1,.6,.022),(B[29]+.1,.45,.02)): m=int(sn*sr);ek(fx,a,g*nm(hp(r.randn(m),2200))*np.abs(np.sin(np.linspace(0,9,m)))*np.sin(np.pi*np.linspace(0,1,m)))
for a in(w3-.55,): ek(fx,a,.03*np.sin(2*np.pi*2300*np.arange(sr)/sr)*np.exp(-np.arange(sr)/sr*9))
# sabah kuslari
for i in range(7):
    a=B[25]+.6+i*.95+r.rand()*.5
    for j in range(r.randint(2,5)): u=np.arange(int(.09*sr))/sr;ek(fx,a+j*.13,.006*np.sin(2*np.pi*(3300+r.rand()*900+900*np.sin(u*40))*u)*np.sin(np.pi*u/.09),.6)
# kahve ugultusu
u0,u1=int(B[7]*sr),int(B[9]*sr);ug=sum(nm(bp(r.randn(u1-u0),f0,f0*1.5))*np.clip(np.sin(np.arange(u1-u0)/sr*(3+i*.7)+i*2),0,1) for i,f0 in enumerate((180,260,400,620,900)));ug*=np.interp(np.arange(u1-u0)/sr,[0,.4,ke(8,'Kendi')-B[7]-.4,ke(8,'Kendi')-B[7]],[0,1,.8,.05]);fx[u0:u1]+=(.010*ug)[:,None]
# --- yanki, kisma
m=int(2.8*sr);ir=np.stack([lp(r.randn(m),5200)*np.exp(-np.arange(m)/sr*2.3) for _ in(0,1)],1);ir[:int(.012*sr)]=0;ir/=np.sqrt((ir**2).sum(0))
yk=lambda x,k:np.stack([fftconvolve(x if x.ndim==1 else x[:,c],ir[:,c])[:n]*k for c in(0,1)],1)
muz=muz*.8+yk(muz,.55);fx=fx+yk(fx,.10);ky=yk(yank,1.0)
e=np.sqrt(np.convolve(ses**2,np.ones(9600)/9600,'same'));kis=1-.42*np.clip(e/.05,0,1);kis=np.convolve(kis,np.ones(14400)/14400,'same')[:,None]
x=ses[:,None]*1.0+ky+muz*kis*1.15+fx*(.45+.55*kis);so=np.interp(tt,[0,.05,T-1.2,T],[0,1,1,0])[:,None];x*=so
print('konusma %.1f muzik %.1f efekt %.1f dB'%tuple(20*np.log10(np.sqrt((q**2).mean())) for q in(ses,muz*kis*1.15,fx)))
for a in range(0,int(T),10): print(a,*('%.0f'%(20*np.log10(np.sqrt((q[a*sr:(a+10)*sr]**2).mean())+1e-6)) for q in(ses,muz*kis*1.15,fx)),end=' | ')
x/=max(1,np.abs(x).max()/.95);sf.write('film.wav',x.astype(np.float32),sr)
