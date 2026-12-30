import numpy as np,glob,sys
from scipy.io import wavfile
from scipy.signal import resample_poly,lfilter
from math import gcd
def load(p,sr=11000):
    hz,w=wavfile.read(p);w=w.astype(np.float64)/(32768 if w.dtype==np.int16 else 1);w=w if w.ndim==1 else w.mean(1);g=gcd(hz,sr);return resample_poly(w,sr//g,hz//g)
def f0s(w,sr=11000):
    out=[];n=int(.04*sr);h=int(.01*sr);r0=np.sqrt((w**2).mean())
    for i in range(0,len(w)-n,h):
        x=w[i:i+n];
        if np.sqrt((x**2).mean())<r0*.7:continue
        x=(x-x.mean())*np.hanning(n);a=np.fft.irfft(np.abs(np.fft.rfft(x,4*n))**2)[:n];a/=a[0]+1e-12;a=a/np.maximum(1-np.arange(n)/n,.2)
        lo,hi=int(sr/400),int(sr/70);k=lo+np.argmax(a[lo:hi]);
        # oktav hatasina karsi en kisa guclu tepe
        for m in range(lo,k):
            if a[m]>.88*a[k] and a[m]>=a[m-1] and a[m]>=a[m+1]:k=m;break
        if a[k]>.6:out.append((i,sr/k))
    return out
def forms(w,fr,sr=11000,p=11):
    F=[];n=int(.04*sr);w=lfilter([1,-.95],1,w)
    for i,_ in fr:
        x=w[i:i+n]*np.hamming(n);r=np.correlate(x,x,'full')[n-1:n+p];R=np.array([[r[abs(a-b)] for b in range(p)] for a in range(p)])+np.eye(p)*r[0]*1e-6
        a=np.linalg.solve(R,r[1:]);z=np.roots(np.r_[1,-a]);z=z[z.imag>0];f=np.angle(z)*sr/2/np.pi;b=-np.log(np.abs(z))*sr/np.pi
        f=np.sort(f[(f>200)&(b<500)])
        if len(f)>=4:F.append(f[:4])
    return np.median(np.array(F),0) if F else None
if __name__=='__main__':
    C='/home/claude/ytottomasyon/komutan/cikti/'
    sets={'KADIN(perde60)':['/home/claude/ytottomasyon/ses_ornek.wav']}
    for k in 'ABC':
        g=sorted(glob.glob(C+k+'_*.wav'))
        if g:sets[k]=[x for x in g if 'ornek' not in x];sets[k+'_ornek']=[C+k+'_ornek.wav']
    for k,v in sets.items():
        P=[];FF=[]
        for p in v:
            w=load(p);fr=f0s(w);P+=[f for _,f in fr];q=forms(w,fr)
            if q is not None:FF.append(q)
        F=np.mean(FF,0);vtl=np.mean([(2*i-1)*34300/4/F[i-1] for i in(3,4)])
        print(f'{k:16s} f0 med {np.median(P):.0f} (10-90: {np.percentile(P,10):.0f}-{np.percentile(P,90):.0f})  formant {F.round()}  ses yolu ~{vtl:.1f} cm')
