import cv2,numpy as np,math,sys,random
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920;TUR=4.1;N=7;SON=TUR*N;SURE=SON+4.2;P='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
h=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
def bayrak(ad):   # resmi oran ve renkler, 4x cizilip kucultulur
    R={'jp':2/3,'th':2/3,'bd':3/5,'ae':1/2,'ro':2/3,'pl':5/8,'jm':1/2}[ad];w=3200;y=int(w*R);im=Image.new('RGB',(w,y),'white');d=ImageDraw.Draw(im)
    if ad=='jp': r=y*.3;d.ellipse((w/2-r,y/2-r,w/2+r,y/2+r),fill=h('BC002D'))
    if ad=='th':
        for a,b,c in((0,1,'A51931'),(1,2,'F4F5F8'),(2,4,'2D2A4A'),(4,5,'F4F5F8'),(5,6,'A51931')): d.rectangle((0,y*a/6,w,y*b/6),fill=h(c))
    if ad=='bd': d.rectangle((0,0,w,y),fill=h('006A4E'));r=w/5;x=w*9/20;d.ellipse((x-r,y/2-r,x+r,y/2+r),fill=h('F42A41'))
    if ad=='ae':
        for i,c in enumerate(('009639','FFFFFF','000000')): d.rectangle((0,y*i/3,w,y*(i+1)/3),fill=h(c))
        d.rectangle((0,0,w/4,y),fill=h('C8102E'))
    if ad=='ro':
        for i,c in enumerate(('002B7F','FCD116','CE1126')): d.rectangle((w*i/3,0,w*(i+1)/3,y),fill=h(c))
    if ad=='pl': d.rectangle((0,y/2,w,y),fill=h('DC143C'))
    if ad=='jm':
        d.rectangle((0,0,w,y),fill=h('FED100'));k=y/6*.5;s=math.hypot(w,y);ox=k*s/y;oy=k*s/w
        d.polygon([(ox,0),(w-ox,0),(w/2,y/2-oy)],fill=h('009B3A'));d.polygon([(ox,y),(w-ox,y),(w/2,y/2+oy)],fill=h('009B3A'));d.polygon([(0,oy),(0,y-oy),(w/2-ox,y/2)],fill=(0,0,0));d.polygon([(w,oy),(w,y-oy),(w/2+ox,y/2)],fill=(0,0,0))
    return np.asarray(im.resize((800,int(800*R)),Image.LANCZOS))
S=[('jp','JAPONYA',18,0,'Güneş diskini herkes bilir'),('th','TAYLAND',20,0,'Ters çevirsen de aynı'),('bd','BANGLADEŞ',21,0,'Daire tam ortada değil'),('ae','BİRLEŞİK ARAP\nEMİRLİKLERİ',23,0,'Bizden 1 saat önce'),('ro','ROMANYA',1,0,"Çad'ınki neredeyse aynı!"),('pl','POLONYA',2,0,'Endonezya bunun tersi!'),('jm','JAMAİKA',8,0,'Bu 7 ülkenin sonuncusu')]
Z=[(255,94,58),(20,150,160),(236,64,122),(92,80,214),(245,150,20),(30,140,90),(210,50,60)]
def yaz(t,boy,renk=(255,255,255),kon=(24,14,44),kal=10,kutu=None,ara=1.08):
    f=ImageFont.truetype(P,boy);L=t.split('\n');bb=[f.getbbox(x,stroke_width=kal) for x in L];w=max(b[2]-b[0] for b in bb)+(90 if kutu else 30);q=int(boy*ara);hh=q*len(L)+(56 if kutu else 40)
    im=Image.new('RGBA',(w,hh),(0,0,0,0));d=ImageDraw.Draw(im)
    if kutu: d.rounded_rectangle((2,2,w-3,hh-3),26,fill=kutu)
    for i,x in enumerate(L): d.text((w/2,hh/2+(i-(len(L)-1)/2)*q),x,font=f,fill=renk,stroke_width=0 if kutu else kal,stroke_fill=kon,anchor='mm')
    assert w<=1060,(t,w);a=np.asarray(im).astype(np.float32);a[...,:3]*=a[...,3:]/255;return a
def bas(K,A,cx,cy,o=1,al=1):
    if o<=.02 or al<=0: return
    if abs(o-1)>.004: A=cv2.resize(A,None,fx=o,fy=o,interpolation=cv2.INTER_AREA if o<1 else cv2.INTER_LINEAR)
    y,x=A.shape[:2];x0=int(round(cx-x/2));y0=int(round(cy-y/2));a0=max(0,-x0);b0=max(0,-y0);x1=min(W,x0+x);y1=min(H,y0+y)
    if x1<=x0+a0 or y1<=y0+b0: return
    p=A[b0:y1-y0,a0:x1-x0];r=K[y0+b0:y1,x0+a0:x1];r[:]=np.clip(r*(1-p[...,3:]/255*al)+p[...,:3]*al,0,255).astype(np.uint8)
def zip_(t): return 0 if t<0 else .4+7.8*t if t<.1 else 1.18-1.8*(t-.1) if t<.2 else 1
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(max((x-a)/(b-a),0),1))
FL=[bayrak(s[0]) for s in S]
yy,xx=np.mgrid[0:H//2,0:W//2].astype(np.float32);ax=xx*2-540;ay=yy*2-960;ACI=np.arctan2(ay,ax);RR=np.sqrt(ax*ax+ay*ay)
def zemin(t,c):
    r=np.clip(np.sin(ACI*9+t*.7)*6*np.minimum(RR/300,1)+.5,0,1);par=(1.10-.55*np.clip(RR/1150,0,1))*(1-.17*r);k=par[...,None]*np.array(c,np.float32);return cv2.resize(np.clip(k,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)
def dalga(F,t,o):
    y,x=F.shape[:2];Y=y+90;X=x;u,v=np.meshgrid(np.arange(X,dtype=np.float32),np.arange(Y,dtype=np.float32));g=.35+.65*u/X;faz=u/X*7.5-t*5.2;dy=22*g*np.sin(faz)
    F4=np.dstack([F,np.full((y,x),255,np.uint8)]);F4=cv2.copyMakeBorder(F4,2,2,2,2,cv2.BORDER_CONSTANT,value=(0,0,0,0));w=cv2.remap(F4,u+2,v-45+dy+2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT).astype(np.float32);w[...,:3]=np.clip(w[...,:3]*(1+.20*g*np.cos(faz))[...,None],0,255);w[...,:3]*=w[...,3:]/255;return w
def saat(sa,dk):
    im=Image.new('RGBA',(840,840),(0,0,0,0));d=ImageDraw.Draw(im);d.ellipse((10,10,830,830),fill=(255,255,255,255),outline=(24,14,44,255),width=44)
    for i in range(12): a=i*math.pi/6;r=300 if i%3 else 280;d.line([(420+r*math.sin(a),420-r*math.cos(a)),(420+345*math.sin(a),420-345*math.cos(a))],fill=(24,14,44,255),width=18 if i%3 else 30)
    for a,r,k in(((sa%12+dk/60)*math.pi/6,190,44),(dk*math.pi/30,275,30)): d.line([(420,420),(420+r*math.sin(a),420-r*math.cos(a))],fill=(226,32,38,255) if r>200 else (24,14,44,255),width=k)
    d.ellipse((385,385,455,455),fill=(24,14,44,255));a=np.asarray(im.resize((210,210),Image.LANCZOS)).astype(np.float32).copy();a[...,:3]*=a[...,3:]/255;return a
SA=[saat(s[2],s[3]) for s in S];AD=[yaz(s[1],104 if '\n' not in s[1] else 84,(255,226,80),kal=13) for s in S];NOT=[yaz(s[4],50,kal=8) for s in S];SY=[yaz(f"2027'ye giriş\n{s[2]:02d}:{s[3]:02d}",58,kal=8) for s in S]
RK=[yaz(str(i),230,kal=16) for i in(1,2,3)];BA=yaz("2027'YE GİRİŞ SIRASIYLA",58,(24,14,44),kutu=(255,226,80,255));SO=yaz('BU HANGİ ÜLKE?',96,kal=13);DI=yaz('3 saniyen var!',58,(255,226,80),kal=9);TRS=yaz('Türkiye saatiyle',36,kal=6)
KAC=yaz('KAÇ TANE\nBİLDİN?',150,(255,226,80),kal=17);YED=yaz("7'de 7 yapan var mı?",70,kal=10);KU=yaz('YORUMA YAZ, ABONE OL!',64,kutu=(226,32,38,255))
random.seed(5);KF=[(random.random()*W,random.random()*2600,170+random.random()*260,random.random()*6.28,random.choice(((255,226,80),(255,255,255),(90,235,220),(255,120,170))),7+random.random()*9) for _ in range(120)]
def kare(fr):
    t=fr/30;bit=t>=SON;r=min(int(t/TUR+1e-6),N-1);z=t-r*TUR;c=np.array(Z[r],float)
    if not bit and r and z<.25: c=np.array(Z[r-1],float)*(1-z/.25)+c*z/.25
    if bit: c=np.array((46,30,110),float)
    K=zemin(t,c)
    if bit or (3.0<=z<3.9):
        q=t-SON if bit else z-3.0
        for x,y,v,a,cc,s in KF:
            yk=((y+v*(t-SON))%2600-300) if bit else y*.75-500+v*2.2*q
            pts=cv2.boxPoints(((x+30*math.sin(t*3+a),yk),(s*2,s*(.4+abs(math.sin(t*5+a)))),math.degrees(a+t*3)));cv2.fillPoly(K,[(pts*16).astype(np.int32)],cc,cv2.LINE_AA,4)
    if not bit:
        for i in range(N):
            x=540+(i-3)*92;cv2.circle(K,(x,150),30,(24,14,44),-1,cv2.LINE_AA);cv2.circle(K,(x,150),22,(255,226,80) if i<r or(i==r and z>=3) else (255,255,255) if i==r else (120,110,140),-1,cv2.LINE_AA)
        bas(K,BA,540,262);vur=1+.03*math.exp(-(t*8/3%1)*5)
        F=dalga(FL[r],t,1);gir=1 if fr<2 else zip_(z+.05) if z<.2 else 1;o=1.13*gir*(1+.05*math.exp(-max(z-3,0)*8)*(z>=3));cy=790;fy,fx=F.shape[:2]
        gl=np.zeros_like(F);gl[...,3]=F[...,3]*.38;bas(K,gl,540+16,cy+24,o);cv2.line(K,(int(540-fx*o/2-8),int(cy-fy*o/2-10)),(int(540-fx*o/2-8),int(cy+fy*o/2+150)),(24,14,44),26,cv2.LINE_AA);cv2.line(K,(int(540-fx*o/2-8),int(cy-fy*o/2-10)),(int(540-fx*o/2-8),int(cy+fy*o/2+150)),(240,215,150),14,cv2.LINE_AA);bas(K,F,540,cy,o)
        if z<3:
            if r==0: bas(K,DI,540,1240)
            bas(K,SO,540,410,vur);n=3-int(z);u=z%1;m=(540,1470);cv2.circle(K,m,170,(24,14,44),-1,cv2.LINE_AA);cv2.ellipse(K,m,(146,146),-90,0,360*(1-z/3),(255,226,80) if n>1 else (255,90,80),26,cv2.LINE_AA);bas(K,RK[n-1],540,1466,.78*(1+.25*math.exp(-u*9)))
        else:
            q=z-3;bas(K,AD[r],540,1250,zip_(q));bas(K,NOT[r],540,1360 if '\n' not in S[r][1] else 1385,zip_(q-.1));bas(K,SA[r],330,1540,zip_(q-.15));bas(K,SY[r],640,1525,zip_(q-.15));bas(K,TRS,640,1622,zip_(q-.2))
    else:
        q=t-SON;bas(K,KAC,540,560,zip_(q)*(1+.025*math.sin(q*7)));
        for i,Fx in enumerate(FL):
            a=dalga(Fx,t+i*.3,1);bas(K,a,(170,417,663,910,293,540,787)[i],(930,1150)[i>3],.265*zip_(q-.15-i*.06))
        bas(K,YED,540,1360,zip_(q-.7));bas(K,KU,540,1540,zip_(q-1.0))
    return K
if __name__=='__main__':
    cv2.setNumThreads(2);L=[int(x) for x in sys.argv[1:]] or range(int(SURE*30))
    for fr in L: sys.stdout.buffer.write(kare(fr).tobytes())
