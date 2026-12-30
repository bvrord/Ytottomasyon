"""python3 kur.py <ses klasoru>  -> zaman.json + voice.npy   (dosyalar: <id>.wav)"""
import json,sys,numpy as np,re
src=open('../kur.py',encoding='utf-8').read()
exec(src[src.index('import json'):src.index('L={};')].replace("ids=[","ids_=[").replace("ses_is/metin.json","../ses_is/metin.json"))
M=json.load(open('/home/claude/ytottomasyon/komutan/malazgirt.json',encoding='utf-8'));D_=sys.argv[2]
gap=[.12,.18,.12,.15,.3,.22,.35,.25,.35];s=[];e=[];k=[];L=[];t=0
for i,m in enumerate(M):
    w=oku(f"{D_}/{m['id']}.wav");w=w/np.sqrt((w[np.abs(w)>.02]**2).mean())*.13;d=len(w)/SR
    a=t+gap[i];s.append(round(a,3));e.append(round(a+d,3));k.append([round(x,3) for x in bosluk(w,m['m'])]);L.append(w)
    t=a+d+{1:3.25,2:.75,7:.6}.get(i,0)
D=round(t+1.1,2);json.dump({'s':s,'e':e,'k':k,'D':D},open('zaman.json','w'))
v=np.zeros(int(SR*D)+SR,np.float32)
for a,w in zip(s,L):v[int(a*SR):int(a*SR)+len(w)]+=w
so=lambda *a,**q:butter(*a,**q,fs=SR,output='sos')
v=sosfilt(so(2,85,'high'),v);v=v+.28*sosfilt(so(2,[2600,6500],'band'),v)
env=np.sqrt(sosfilt(so(1,12,'low'),v**2).clip(0));v=v*np.where(env>.09,(np.maximum(env,1e-6)/.09)**-.45,1)
np.save('voice.npy',v[:int(SR*D)]);print('sure',D);[print(m['id'],a,b,c) for m,a,b,c in zip(M,s,e,k)]
