"""Seslendirmeyi yerlestirir, zaman haritasini ve miksi uretir."""
import json,sys,re,numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly,butter,sosfilt
from math import gcd
SR=48000;K_=sys.argv[1] if len(sys.argv)>1 else 'A';DIR=sys.argv[2]
ids=["1_kanca","2_ordu","3_soru","4_saldir","5_ihanet","6_geri","7_dere","8_dag","9_gercek","10_son"]
TXT={x['id']:x['m'] for x in json.load(open('ses_is/metin.json',encoding='utf-8'))}
def oku(p):
    hz,w=wavfile.read(p);w=w.astype(np.float32)/(32768 if w.dtype==np.int16 else 1)
    if w.ndim>1:w=w.mean(1)
    g=gcd(hz,SR);return resample_poly(w,SR//g,hz//g) if hz!=SR else w
def bosluk(w,metin):
    """cumle arasi nefes yerini bulur: harf oranina en yakin uzun sessizlik"""
    h=480;n=len(w)//h;e=np.sqrt((w[:n*h].reshape(n,h)**2).mean(1));q=e<max(e.max()*.045,1e-4)
    S=[];i=0
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]:j+=1
            if j-i>=5 and i>5 and j<n-5:S.append((i*.01,j*.01))
            i=j
        else:i+=1
    parts=re.split(r'(?<=[.?!])\s+',metin);cut=[];tot=sum(map(len,parts));c=0
    for p in parts[:-1]:
        c+=len(p);hed=c/tot*len(w)/SR
        cand=[(abs((a+b)/2-hed)-1.2*(b-a),b) for a,b in S if abs((a+b)/2-hed)<1.1]
        cut.append(min(cand)[1] if cand else hed)
    return cut
L={};
for i in ids:
    w=oku(f'{DIR}/{K_}_{i}.wav');w=w/np.sqrt((w[np.abs(w)>.02]**2).mean())*.13;L[i]=(w,len(w)/SR,bosluk(w,TXT[i]))
pre=dict(zip(ids,[.12,.15,.15,.2,.22,.15,.25,.25,.35,.3]));st={};K=[[0,0]];t=0
def k(n,o):K.append([round(n,4),o])
def go(i):
    global t
    s=t+pre[i];st[i]=s;t=s+L[i][1];return s,L[i][2],t
s,c,e=go(ids[0]);k(s+c[0]-.05,.75);k(e+.12,2.9);t=e+.12
s,c,e=go(ids[1]);k(s-.05,3.25);k(s+c[0]-.05,3.95);k(e+.1,5.5);t=e+.1
s,c,e=go(ids[2]);k(s+c[0]-.05,5.65);k(e+.1,5.9);t=e+3.2;k(t,9.0)
s,c,e=go(ids[3]);k(s+c[0]-.05,9.5);k(e+.12,11.6);t=e+.12
s,c,e=go(ids[4]);k(s-.05,11.65);k(s+c[0]-.05,13.85);k(s+c[0]+(e-s-c[0])*.52,15.95);k(e+.6,17.6);t=e+.6
s,c,e=go(ids[5]);k(e+.1,18.5);t=e+.1
s,c,e=go(ids[6]);k(s-.05,18.85);k(s+c[0]-.05,21.1);k(e+.15,23.2);t=e+.15
s,c,e=go(ids[7]);k(s-.05,23.3);k(s+c[0]-.02,25.6);k(e+.55,27.4);t=e+.55
s,c,e=go(ids[8]);k(s-.05,27.6);k(s+c[0]-.05,29.3);k(e+.25,31.6);t=e+.25
s,c,e=go(ids[9]);k(s+c[0]-.05,31.95);k(s+c[0]+(e-s-c[0])*.36,32.6);k(e+.9,35);D=e+.9
for a,b in zip(K,K[1:]):assert b[0]>a[0] and b[1]>a[1],(a,b)
json.dump({'K':K,'D':D,'st':st},open('zaman.json','w'))
v=np.zeros(int(SR*D)+SR,np.float32)
for i in ids:
    a=int(st[i]*SR);v[a:a+len(L[i][0])]+=L[i][0]
sos=lambda *a,**q:butter(*a,**q,fs=SR,output='sos')
v=sosfilt(sos(2,85,'high'),v);v=v+.28*sosfilt(sos(2,[2600,6500],'band'),v)
env=np.sqrt(sosfilt(sos(1,12,'low'),v**2).clip(0));g=np.where(env>.09,(np.maximum(env,1e-6)/.09)**-.45,1);v=v*g
np.save('voice.npy',v[:int(SR*D)])
print('sure',round(D,2));print({i:(round(L[i][1],2),[round(x,2) for x in L[i][2]]) for i in ids});print('hiz',[round((b[1]-a[1])/(b[0]-a[0]),2) for a,b in zip(K,K[1:])])
