# film karelerini cizer: kare.py parca toplam  -> cikti/pNN.mp4
import sys,os,json,subprocess,time,numpy as np,cv2
from cek import ac,resim
P,N=int(sys.argv[1]),int(sys.argv[2]);W,H=int(os.environ.get('EN',1600)),int(os.environ.get('BOY',900));ORN=int(os.environ.get('ORNEK',9));FPS=24
g,p=ac(W,H);S,B=g.evaluate('[SURE,BAS]');T=round(B[-1]*FPS);sec=os.environ.get('SAHNE','').strip()
if sec:
    K=[f for i in map(int,sec.split(',')) for f in range(round(B[i]*FPS),round(B[i+1]*FPS))]
else: K=list(range(T))
K=K[len(K)*P//N:len(K)*(P+1)//N];print('kare',len(K),'/',T,flush=True)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);r=np.hypot((xx/W-.5)*1.05,(yy/H-.5)*.95);V=(1-.55*np.clip((r-.34)/.42,0,1)**1.6)[...,None]
SOLMA={0:('b',.8),22:('w',.35),23:('w',.35),25:('b',.9),30:('w',.35),31:('w',.35),32:('w',.35),34:('w',.5)}
os.makedirs('cikti',exist_ok=True);o=f'cikti/p{P:03d}.mp4'
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','13','-preset','fast','-pix_fmt','yuv420p','-g','48',o],stdin=subprocess.PIPE)
a=time.time()
for n,f in enumerate(K):
    t=f/FPS+1e-4;i=max(j for j in range(len(S)) if B[j]<=t);k=resim(g,p,t,ORN,W,H).astype(np.float32)/255
    q=cv2.resize(k,(W//4,H//4),interpolation=cv2.INTER_AREA);q=np.clip(q-.62,0,1)*1.5;q=cv2.GaussianBlur(q,(0,0),W/130)+.6*cv2.GaussianBlur(q,(0,0),W/45);k=k+.30*cv2.resize(q,(W,H))
    k=k*V;k=np.clip(k,0,1);k=k*.86+.14*(k*k*(3-2*k))*1.06
    for j in (i,i+1):
        if j in SOLMA:
            c,d=SOLMA[j];m=abs(t-B[j]);u=1-min(1,m/d) if (j==i or c=='b' or True) else 0
            if u>0: k=k*(1-u)+(0 if c=='b' else .93)*u
    if t>B[-1]-.6: k=k*max(0,(B[-1]-t)/.6)
    k+=np.random.default_rng(f).normal(0,.011,(H,W,1)).astype(np.float32)
    ff.stdin.write((np.clip(k,0,1)*255+.5).astype(np.uint8).tobytes())
    if n%20==0: print(n,len(K),'%.1f sn/kare'%((time.time()-a)/(n+1)),flush=True)
ff.stdin.close();ff.wait();print('bitti',ff.returncode);os._exit(ff.returncode)
