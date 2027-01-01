# secim.json: [klasor,...] her sahne icin p*.wav + zaman*.json
import json,subprocess,glob,numpy as np
from scipy.io import wavfile
SR=48000;T=1.12
def oku(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],stdout=subprocess.PIPE,check=True).stdout,np.float32).copy()
h=next(h for h in json.load(open('/home/claude/ytottomasyon/hazir.json')) if h['madde'].startswith('Monroe'));out=[];bas=[];t=0;son=len(h['sahneler'])-1
for i,k in enumerate(json.load(open('secim.json'))):
    w=oku(glob.glob(k+'/p*.wav')[0]);b=list(json.load(open(glob.glob(k+'/zaman*.json')[0])).values())[0]['bas'];assert len(b)==len(h['sahneler'][i]['metin'].split()),(i,len(b))
    w=w*(.08/np.sqrt((w**2).mean()));f=SR//200;w[:f]*=np.linspace(0,1,f);w[-f:]*=np.linspace(1,0,f)
    w=np.concatenate([w,np.zeros(int((.9 if i==son else .2)*SR),np.float32)]);bas+=[(t+max(0,x))/T for x in b];out.append(w);t+=len(w)/SR
bas[0]=0.0;y=np.concatenate(out);y=y/max(1,abs(y).max()/.97);wavfile.write('ham0.wav',SR,y.astype(np.float32))
subprocess.run(['ffmpeg','-v','error','-y','-i','ham0.wav','-af',f'atempo={T}','-c:a','pcm_s16le','ham_ses.wav'],check=True)
b=[float(x) for x in np.maximum.accumulate(bas)]+[t/T]
for i in range(1,len(b)-1):
    if b[i]-b[i-1]<.05: b[i-1]=max(b[i]-.13,(b[i-2]+.05) if i>1 else 0)
json.dump({'bas':b},open('ham_zaman.json','w'));print('sure',t/T)
