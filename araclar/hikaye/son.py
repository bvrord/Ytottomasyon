"""kullanim: son.py <klasor> <madde on eki> ; short.mp4'ten ses ve zaman -> zaman.json, sahne.json, altyazi.ass"""
import sys,subprocess,numpy as np,json,os
from pathlib import Path
sys.path.insert(0,'/home/claude/ytottomasyon');import shorts
kl,ad=sys.argv[1:3];os.chdir(kl)
h=next(h for h in json.load(open('/home/claude/ytottomasyon/hazir.json')) if h['madde'].startswith(ad))
w=[];sb=[]
for x in h['sahneler']: sb.append(len(w));w+=x['metin'].split()
n=len(w);t=shorts.tema(h)
if os.path.exists('ham_zaman.json'): bas=json.load(open('ham_zaman.json'))['bas']
else:
    shorts.altyazi(w,[float(i) for i in range(n+1)],set(sb),Path('sab.ass'),t)
    def oku(g,vf):
        b=subprocess.run(['ffmpeg','-v','error',*g,'-vf',vf+f'crop=1080:170:0:{t[3]-85},scale=540:85','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
        return np.frombuffer(b,np.uint8).reshape(-1,85,540,3).astype(int)
    R=[int(t[2][i:i+2],16) for i in(4,2,0)]
    m=lambda F:abs(F-np.array(R)).max(-1)<45
    ak=lambda F:F.min(-1)>225
    T=oku(['-f','lavfi','-i',f'color=black:s=1080x1920:r=1:d={n}'],"setpts=PTS+0.5/TB,ass=sab.ass,setpts=PTS-0.5/TB,");F=oku(['-i','short.mp4'],'')
    sab=m(F).mean(0)+0  # hep ayni kalan arka plani zayiflat
    oz=lambda X:np.concatenate([(m(X)*(1-np.minimum(sab*2,1))).reshape(len(X),-1),.6*(ak(X)).reshape(len(X),-1)],1).astype(np.float32)
    A=oz(T);B=oz(F);C=(B@A.T)/np.sqrt(((A**2).sum(1)[None]+1)*((B**2).sum(1)[:,None]+1))
    N=len(B);D=np.full((N,n),-1e9);P=np.zeros((N,n),int);D[0,0]=C[0,0]
    for i in range(1,N):
        for j in range(n):
            v,k=max((D[i-1,k],k) for k in(j,j-1) if k>=0);D[i,j]=v+C[i,j];P[i,j]=k
    j=n-1;y=[j]
    for i in range(N-1,0,-1): j=P[i,j];y.append(j)
    y=y[::-1];bas=[y.index(k)/30 for k in range(n)]+[N/30];print('skor',np.mean([C[i,y[i]] for i in range(N)]).round(2),'zayif',[w[k] for k in range(n) if np.mean([C[i,k] for i in range(N) if y[i]==k])<.35])
top=bas[-1]
print([(a,round(b,2)) for a,b in zip(w,bas)],top)
json.dump({"bas":bas,"w":w,"sb":sb},open('zaman.json','w'));json.dump([0]+[bas[i] for i in sb[1:]]+[top],open('sahne.json','w'))
shorts.altyazi(w,bas,set(sb),Path('altyazi.ass'),t,h['kanca'],h['sabit_yorum'])

