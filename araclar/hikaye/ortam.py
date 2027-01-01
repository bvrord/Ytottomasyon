import numpy as np,wave
from scipy.signal import butter,sosfilt
sr=48000;r=np.random.RandomState(1)
f=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
norm=lambda x:x/np.sqrt((x**2).mean()+1e-12)
class Ses:
    def __init__(s,yol,sure):
        w=wave.open(yol);assert w.getframerate()==sr;a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
        if w.getnchannels()==2:a=a.reshape(-1,2).mean(1)
        s.n=int(sure*sr);s.v=np.zeros(s.n);k=min(len(a),s.n);s.v[:k]=a[:k];s.t=np.arange(s.n)/sr;s.m=np.zeros(s.n)
    def z(s,*p): return np.interp(s.t,[q[0] for q in p],[q[1] for q in p])
    def ruzgar(s,g,*p): s.m+=g*norm(f(r.randn(s.n),180,900))*(.7+.3*np.sin(s.t*.9))*s.z(*p)
    def gurultu(s,a,b,g,*p): s.m+=g*norm(f(r.randn(s.n),a,b))*s.z(*p)
    def ton(s,fr,g,*p): s.m+=g*norm(sum(a*np.sin(2*np.pi*q*s.t+i) for i,(q,a) in enumerate(fr)))*s.z(*p)
    def karanlik(s,g,*p): s.ton(((55,.6),(55.4,.5),(82.4,.32),(110,.2),(130.8,.13),(164.8,.06)),g,*p)
    def heli(s,g,*p): s.m+=g*norm(f(r.randn(s.n),60,900))*(np.maximum(0,np.sin(2*np.pi*5.8*s.t))**3*2.2+.15)*s.z(*p)
    def ates(s,g,*p):
        x=norm(f(r.randn(s.n),70,600))*.6;k=np.where(r.rand(s.n)<18/sr,r.rand(s.n)*3,0);x+=norm(np.convolve(k,np.exp(-np.arange(500)/60)*r.randn(500),'same'))*.7;s.m+=g*x*s.z(*p)
    def ek(s,a,x):
        i=int(a*sr);k=min(len(x),s.n-i)
        if k>0:s.m[i:i+k]+=x[:k]
    def vur(s,a,g,fr,sn):u=np.arange(int(sn*sr))/sr;s.ek(a,g*np.exp(-u*7)*np.sin(2*np.pi*(fr*u+fr*.12*(1-np.exp(-u*18)))))
    def tik(s,a,g,lo=900,hi=4200,d=160):s.ek(a,g*f(r.randn(900),lo,hi)*np.exp(-np.arange(900)/d))
    def supur(s,a,sn,g,lo=400,hi=3000):k=int(sn*sr);s.ek(a,g*norm(f(r.randn(k),lo,hi))*np.sin(np.pi*np.linspace(0,1,k))**2)
    def bip(s,a,sn,g,fr):u=np.arange(int(sn*sr))/sr;s.ek(a,g*np.sign(np.sin(2*np.pi*fr*u))*np.minimum(1,np.minimum(u,sn-u)*200)*.6)
    def can(s,a,g,fr,sn=2.):u=np.arange(int(sn*sr))/sr;s.ek(a,g*sum(q*np.sin(2*np.pi*fr*h*u)*np.exp(-u*(2+h)) for h,q in((1,1),(2.0,.5),(2.76,.35),(5.4,.12))))
    def yaz(s,yol,kaz):
        x=s.v*10**(kaz/20)+s.m;b=np.sqrt((s.v**2).mean())*10**(kaz/20)/np.sqrt((s.m**2).mean());print('konusma/ortam %.1f dB tepe %.2f'%(20*np.log10(b),abs(x).max()));x*=.97/max(.97,abs(x).max())
        o=wave.open(yol,'wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());o.close()
