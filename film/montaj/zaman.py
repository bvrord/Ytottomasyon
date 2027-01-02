# seslerden zaman cizelgesi: ses/sNN.wav + json
import json,numpy as np,soundfile as sf
F=json.load(open('/home/claude/ytottomasyon/film/koy.json'))['satir']
ON={0:1.0,4:.7,5:.5,8:.2,9:.6,12:.5,14:.3,16:.9,19:1.3,20:.6,21:1.0,22:.5,23:.5,24:.5,25:1.8,26:.4,27:.5,28:.9,29:.5,30:.8,31:.6,32:1.0,33:2.0,34:1.0,35:.9,36:.5}
AR={0:2.4,1:.5,3:.9,4:2.0,5:.9,6:.5,8:1.1,9:1.3,10:.9,12:.7,13:.8,14:1.4,15:.9,17:1.0,18:1.1,19:.9,20:1.0,21:2.0,22:1.3,23:1.5,24:1.9,25:1.8,26:.9,27:.9,28:1.2,29:1.8,30:1.4,31:1.8,32:2.6,33:.9,34:1.6,35:1.7,36:6.5}
DUR={4:[('Elindeki',None)],8:[('Kendi',.50)],10:[('Ama',.60)],11:[('Muhtar',.42)],14:[('masada',.50)],24:[('Ve',.64)],26:[('Üstünde',.52)],28:[('Bir',.38)],29:[('Genç',.26),('Birinin',.68)],30:[('Seni',.33),('adını',.62)],32:[('İlk',.45),('Masada',.70)],33:[('Deniz',.60)]}
EK17=json.load(open('zaman_eski.json'))['sure'][17];sure,agiz,cap,kon,kel=[],{},{},[],{};hz=None
for s in F:
    n=s['no'];w,hz=sf.read(f'sesy/s{n:02d}.wav');w=w if w.ndim==1 else w.mean(1);J=json.load(open(f'sesy/s{n:02d}.json'));
    e=np.abs(w);e=np.convolve(e,np.ones(480)/480,'same');k=np.where(e>.012*max(1e-3,e.max()/.1))[0];a=max(0,k[0]/hz-.06);b=min(len(w)/hz,k[-1]/hz+.16)
    on,ar=ON.get(n,.35),AR.get(n,.60)+(.3 if 13<=n<=35 else .1);d=on+(b-a)+ar;ks=s['metin'].split();B=[max(0,x-a)+on for x in J['bas']];kel[n]=B
    kon.append({'no':n,'kim':s['kim'],'kes':[a,b],'on':on,'kel':ks,'bas':B,'bit':on+b-a})
    if n in DUR: cap[n]=[[B[ks.index(x)],p] for x,p in DUR[n] if x in ks];assert len(cap[n])==len(DUR[n]),n
    if s['kim']!='N':
        h=int(hz/24);m=int((d)*24)+2;z=np.zeros(m)
        for i in range(m):
            t=i/24-on+a;q=w[max(0,int(t*hz)-h//2):max(0,int(t*hz)+h//2+1)];z[i]=np.sqrt((q**2).mean()) if len(q) and t<b else 0
        z=z/np.percentile(z[z>1e-4],92);z=np.clip(z,0,1.15)**.75;z[z<.12]=0;agiz[n]=[round(float(x),2) for x in z]
    if n==17: print('17',d)
    sure.append(round(d*24)/24 if n!=17 else EK17)
json.dump({'sure':sure,'kon':kon},open('zaman.json','w'),ensure_ascii=False)
open('film/zaman.js','w').write('window.ZAMAN='+json.dumps({'sure':sure,'agiz':agiz,'cap':cap})+';')
print('toplam %.1f sn'%sum(sure));print([round(x,1) for x in sure])
