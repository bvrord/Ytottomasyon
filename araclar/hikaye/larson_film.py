import sys,json,os,importlib.util,math,random
import cv2,numpy as np
_d=os.getcwd();os.chdir('/home/claude/slava')
_s=importlib.util.spec_from_file_location('slava','/home/claude/slava/film.py');_m=importlib.util.module_from_spec(_s);_s.loader.exec_module(_m);os.chdir(_d)
globals().update({k:v for k,v in vars(_m).items() if not k.startswith('__')})
Z=json.load(open('sahne.json')) if os.path.exists('sahne.json') else [0,4,10,15,20,24.5,32,36,44]
AN=json.load(open('an.json')) if os.path.exists('an.json') else {}
an=lambda k,s,u:AN.get(k,Z[s]+u*(Z[s+1]-Z[s]))
SAHNE_=grad([(0,(24,8,48)),(.5,(70,20,92)),(1,(30,10,48))]);ALTIN=(255,206,70)
HU=[(c,0) for c in range(5)]+[(4,r) for r in range(1,5)]+[(c,5) for c in range(4,-1,-1)]+[(0,r) for r in range(4,0,-1)]   # cevre kareler
YZ=['1000 $','500 $','2000 $','TATİL','750 $','3000 $','✕','1500 $','500 $','4000 $','✕','1000 $','5000 $','750 $','TEKNE','✕','2000 $','1250 $']
RK=[(222,60,70),(60,120,220),(40,170,120),(230,150,40),(150,70,200),(220,80,150)]
_ph=np.random.RandomState(4).permutation(18)
def pano(K,x,y,o,yan,ort='',t=0,par=1,sira=None,ortc=ALTIN):   # yarisma panosu; yan: yanan kare
    a=170*o;W0=5*a;H0=6*a*.86;f=lambda c,r:(x-W0/2+c*a,y-H0/2+r*a*.86)
    poly(K,[f(-.16,-.18),f(5.16,-.18),f(5.16,6.18),f(-.16,6.18)],(26,16,44))
    for i in range(64):
        q=i/64*22;p=(q,0) if q<5 else (5,q-5) if q<11 else (16-q,6) if q<16 else (0,22-q);X,Y=f(p[0]+(-.09 if p[0]==0 else .09 if p[0]==5 else 0),p[1]+(-.1 if p[1]==0 else .1 if p[1]==6 else 0));b=(i+int(t*8))%3==0;cv2.circle(K,(int(X),int(Y)),max(2,int(8*o)),(255,232,150) if b else (120,84,40),-1,AA)
    for i,(c,r) in enumerate(HU[:18]):
        on=i==yan or (sira and i in sira);k=(1.15 if on else .38)*par;xx_='✕'==YZ[i];col=np.array((200,30,36) if xx_ else RK[(i*5)%6],float)*k;p=[f(c+.05,r+.06),f(c+.95,r+.06),f(c+.95,r+.94),f(c+.05,r+.94)];poly(K,p,tuple(col))
        X,Y=f(c+.5,r+.5)
        if on: isik(K,X,Y,a*1.25,(255,236,170),.5*par);cv2.polylines(K,[np.array(p,np.int32)],True,(255,250,220),max(3,int(9*o)),AA)
        if xx_: q=a*.2;[cv2.line(K,(int(X-s_*q),int(Y-q)),(int(X+s_*q),int(Y+q)),(255,255,255) if on else (150,110,110),max(3,int(15*o)),AA) for s_ in(-1,1)]
        else: yazi(K,YZ[i],X,Y,max(12,int(38*o)),(34,8,44) if on else (170,160,180),par)
    poly(K,[f(1.06,1.1),f(3.94,1.1),f(3.94,4.9),f(1.06,4.9)],tuple(np.array((14,10,30))*par+4))
    if ort: yazi(K,ort,*f(2.5,3),int((100 if len(ort)<9 else 82)*o),ortc,1,PB,.6)
def spot(K,t,g=.22):
    for i,c in enumerate(((255,120,220),(120,180,255),(255,220,140))): huzme(K,180+i*360,-60,math.pi/2+.35*math.sin(t*1.1+i*2),1700,.11,c,g)
def konfeti(K,t,n=90):
    for i in range(n): r=random.Random(i);y=(r.random()*2100+t*(420+300*r.random()))%2100-100;x=r.random()*W+40*math.sin(t*3+i);a=t*5+i;q=11;poly(K,[(x+q*math.cos(a),y+q*math.sin(a)*.5),(x-q*math.sin(a),y+q*math.cos(a)*.5),(x-q*math.cos(a),y-q*math.sin(a)*.5),(x+q*math.sin(a),y-q*math.cos(a)*.5)],RK[i%6])
def kamyon(K,x,y,o,t,c=(240,236,226)):
    f=lambda u,v:(x+u*o,y+v*o);poly(K,[f(-330,-360),f(150,-360),f(150,-40),f(-330,-40)],c);poly(K,[f(150,-270),f(250,-270),f(320,-150),f(330,-40),f(150,-40)],(230,110,150));poly(K,[f(175,-245),f(240,-245),f(292,-155),f(175,-155)],(120,170,200));poly(K,[f(-330,-120),f(150,-120),f(150,-90),f(-330,-90)],(230,110,150))
    poly(K,[f(-250,-310),f(30,-310),f(30,-170),f(-250,-170)],(60,50,70));[poly(K,[f(-270+i*46,-330),f(-224+i*46,-330),f(-228+i*46,-280),f(-266+i*46,-280)],((230,80,110),(250,246,240))[i%2]) for i in range(7)]
    for u in(-220,220): cv2.circle(K,tuple(map(int,f(u,-36))),int(58*o),(24,22,30),-1,AA);cv2.circle(K,tuple(map(int,f(u,-36))),int(24*o),(150,150,160),-1,AA)
    poly(K,[f(-130,-420),f(-50,-420),f(-90,-270-60)],(214,150,80));[cv2.circle(K,tuple(map(int,f(a,b))),int(46*o),q,-1,AA) for a,b,q in((-112,-440,(250,200,210)),(-68,-440,(250,240,210)),(-90,-486,(180,110,80)))]
def deste(K,x,y,o,n=4,c=(110,176,118)):
    for i in range(n): Y=y-i*30*o;poly(K,[(x-95*o,Y),(x+95*o,Y),(x+95*o,Y-26*o),(x-95*o,Y-26*o)],tuple(np.array(c)*(.8+.05*(i%3))));poly(K,[(x-18*o,Y),(x+18*o,Y),(x+18*o,Y-26*o),(x-18*o,Y-26*o)],(236,226,190))
def oda(K,isk=1.):
    K[:]=np.array((40,30,48),np.float32)*isk;poly(K,[(0,1420),(1080,1420),(1080,1920),(0,1920)],tuple(np.array((58,38,34))*isk));poly(K,[(0,1400),(1080,1400),(1080,1424),(0,1424)],tuple(np.array((86,60,54))*isk))
BES=[[0,5,9,13,3,16],[2,7,11,17,8,4],[1,12,6,14,9,3],[4,10,16,8,0,13],[12,3,17,5,14,9]]
def kare(fr):
    t=fr/FPS;s=max(i for i in range(len(Z)-1) if t>=Z[i]-1e-6);z=t-Z[s];D=Z[s+1]-Z[s];u=z/D;K=np.empty((H,W,3),np.float32);zoom=1;sar=[0,0];yan=int(_ph[int(t*7)%18])
    if s==0:
        K[:]=SAHNE_;spot(K,t);k=(an('panik',0,.6))
        if t<k:
            n=int(47000+z/(k-Z[0])*52000);pano(K,540,985,1.02,yan,f'{n:,} $'.replace(',','.'),t);kalabalik(K,1990,t,1,(10,6,20),11,420,1);poly(K,[(400,1640),(680,1640),(720,1920),(360,1920)],(60,24,84));kisi(K,540,2060,640,(8,6,16),kol=(1,(700,1440-60*abs(math.sin(t*7)))));zoom=1.03+.07*u
        else:
            q=t-k;K[:]=np.array((16,20,34),np.float32)
            for a in range(3):
                for b in range(3): x=200+a*340;y=460+b*270;K[y-110:y+110,x-150:x+150]=np.array(((60,20,80),(80,40,110))[(a+b+int(t*6))%2],np.float32);yazi(K,'$' if (a+b)%2 else '✕' if 0 else '99.000',x,y,76,ALTIN,1,PB,.4);cv2.rectangle(K,(x-156,y-116),(x+156,y+116),(90,96,120),10,AA)
            for x,h,f_ in((230,900,0),(560,960,2),(880,880,4)): y=2140-14*abs(math.sin(t*9+f_));kisi(K,x,y,h,(6,6,14),kol=(1 if f_!=2 else -1,(x+(70 if f_!=2 else -70),y-h*.95)))
            K+=np.array((90,6,6),np.float32)*(.5+.5*math.sin(t*16));sar=[7*math.sin(t*37),6*math.cos(t*31)];zoom=1.05
    elif s==1:
        k=(an('son',1,.60)-Z[1])/D
        if u<k:
            v=u/k;K[:]=TAN*.85;isik(K,820,900,700,(255,200,130),.7);sehir(K,1330,-80-v*40,.35,.55);poly(K,[(0,1320),(1080,1320),(1080,1920),(0,1920)],(70,62,80));[poly(K,[(x-v*60,1600),(x+130-v*60,1600),(x+110-v*60,1624),(x-20-v*60,1624)],(200,190,170)) for x in range(-40,1200,260)];kamyon(K,470,1430,1.12,t);kisi(K,900,1560,560,C0);poly(K,[(90,560),(700,560),(700,690),(90,690)],(250,246,236));yazi(K,'İŞ YOK',395,625,92,(200,40,60));zoom=1.02+.06*v
        else:
            v=(u-k)/(1-k);K[:]=ODA*.8;isik(K,540,820,900,(255,200,130),.55);f=lambda a,b:(540+a,900+b);poly(K,[f(-360,-190),f(360,-190),f(380,250),f(-380,250)],(110,66,40));poly(K,[f(-350,-150),f(350,-150),f(368,-60),f(-368,-60)],(50,28,20));para(K,540+0,900-215-120*ss(0,.4,v),-.12,1.5);poly(K,[f(-364,-70),f(364,-70),f(380,250),f(-380,250)],(134,82,50));cv2.line(K,tuple(map(int,f(-340,-50))),tuple(map(int,f(340,-50))),(196,140,90),5,AA);yazi(K,'SON PARA',540,1010,96,(250,226,180),ss(.2,.4,v));zoom=1.02+.08*v
    elif s==2:
        k1=(an('para',2,.55)-Z[2])/D;k2=(an('kayip',2,.75)-Z[2])/D;K[:]=SAHNE_;spot(K,t,.16)
        if u<k1:
            b=ss(k1*.55,k1*.72,u)-ss(k1*.80,k1*.95,u);isik(K,540,950,760,(255,60,60),.4+.5*b);cv2.ellipse(K,(540,1090),(360,150),0,0,360,(40,34,54),-1,AA);cv2.ellipse(K,(540,1050),(360,150),0,0,360,(80,72,100),-1,AA);y=960+60*b;poly(K,[(280,y),(800,y),(800,1040),(280,1040)],(130,16,22));cv2.ellipse(K,(540,1040),(260,104),0,0,360,(130,16,22),-1,AA);cv2.ellipse(K,(540,int(y)),(260,104),0,0,360,(236,40,44),-1,AA);cv2.ellipse(K,(490,int(y-26)),(120,34),-8,0,360,(255,130,130),-1,AA)
            hy=y-90-240*(1-ss(k1*.3,k1*.62,u));poly(K,[(560,hy-60),(640,hy-60),(760,hy-900),(560,hy-900)],(12,10,22));cv2.ellipse(K,(590,int(hy)),(84,70),0,0,360,(200,152,124),-1,AA);zoom=1.02+.08*u/k1
        elif u<k2: v=(u-k1)/(k2-k1);K+=np.array((10,60,24),np.float32);yazi(K,'+5.000 $',540,860,190,(130,255,150),1,PB,.8,1+.4*math.exp(-v*8));konfeti(K,t);[para(K,random.Random(i).random()*W,(random.Random(i+3).random()*1900+t*700)%1900,t*3+i,.8,math.cos(t*4+i)) for i in range(18)];zoom=1.05
        else:
            v=(u-k2)/(1-k2);K[:]=KIZIL*1.05;q=230*(1+.5*math.exp(-v*9));[cv2.line(K,(int(540-w_*q),int(860-q)),(int(540+w_*q),int(860+q)),(255,60,56),74,AA) for w_ in(-1,1)];yazi(K,'0 $',540,1240-30,150,(255,236,220));sar=[16*math.exp(-v*4)*math.sin(t*70),12*math.exp(-v*4)*math.cos(t*60)];zoom=1.05+.04*v
    elif s==3:
        k=(an('durmadi',3,.48)-Z[3])/D;K[:]=SAHNE_;spot(K,t,.26)
        if u<k: v=u/k;yazi(K,'DİĞERLERİ',540,480,84,(210,200,230));[ (poly(K,[(250+i*290-80,1250),(250+i*290+80,1250),(250+i*290+80,1250-(120+i*50)*ss(0,.4,v)),(250+i*290-80,1250-(120+i*50)*ss(0,.4,v))],RK[i+1]),kisi(K,250+i*290,1700,430,C0),yazi(K,('3','5','6')[i],250+i*290,1200-(120+i*50)*ss(0,.4,v)-60+10,110,(255,255,255))) for i in range(3)];zoom=1.02+.05*v
        else:
            v=(u-k)/(1-k);n=int(110237*ss(0,.72,v)**1.2);konfeti(K,t,120);pano(K,540,900,1.12,int(_ph[int(t*13)%18]),f'{n:,} $'.replace(',','.'),t);kalabalik(K,1930,t,1,(10,6,20),13,360,1);K+=np.array((60,46,10),np.float32)*(.5+.5*math.sin(t*20))*ss(.7,.8,v);sar=[4*math.sin(t*41),4*math.cos(t*37)];zoom=1.04+.08*v
    elif s==4:
        K[:]=np.array((14,18,32),np.float32);k=(an('kaydi',4,.46)-Z[4])/D;g=int(t*9)%2
        x0,y0,x1,y1=130,430,950,1010;E=np.zeros((y1-y0,x1-x0,3),np.float32);T=np.empty((H,W,3),np.float32);T[:]=SAHNE_;tt=(Z[4]+ (z if u<k else (.8+.7*math.sin(z*5)))) ;pano(T,540,700,.62,int(_ph[int(tt*7)%18]),'?',tt);kisi(T,540,1240,330,(6,5,14));E=T[420:1000,130:950].copy();E*=(1-.25*((np.arange(E.shape[0])//4)%2))[:,None,None]
        if u>=k: y=int((t*900)%560);E[y:y+26]=E[y:y+26]*.3+150
        K[y0:y1,x0:x1]=E;cv2.rectangle(K,(x0-10,y0-10),(x1+10,y1+10),(84,90,112),24,AA);isik(K,540,720,900,(120,90,220),.35)
        if u>=k: cv2.circle(K,(190,488),18,(255,50,50) if g else (90,20,20),-1,AA);poly(K,[(820,470),(820,520),(780,495)],(255,255,255));poly(K,[(870,470),(870,520),(830,495)],(255,255,255))
        for x,h,f_ in((210,840,0),(540,790,1),(870,850,2)): kisi(K,x,2070,h,(5,6,14),kol=((1,(x+190,1330)) if f_==0 else (-1,(x-190,1330)) if f_==2 else None))
        muhur(K,'HİLE Mİ?',540,1130,120,t-an('hile',4,.12),(255,70,60),-7) if u<k else None;zoom=1.02+.06*u
    elif s==5:
        k=(an('evde',5,.70)-Z[5])/D;a=(an('isiklar',5,.14)-Z[5])/D
        if u<a: K[:]=SAHNE_*.8+np.array((0,40,20),np.float32);muhur(K,'HİLE YOK',540,860,150,z,(130,255,160),-7);zoom=1.03
        elif u<k:
            v=(u-a)/(k-a);K[:]=np.array((12,10,30),np.float32);b=an('bes',5,.42);i5=min(4,int(max(0,t-b)*2.6)) if t>=b else -1
            P=BES[max(0,i5)];n=int((t*9)%len(P));pano(K,540,860,1.06,P[n],(f'DÜZEN {i5+1}' if i5>=0 else 'RASTGELE?'),t,1,P[:n+1] if i5>=0 else None,(130,255,170) if i5>=0 else (255,120,110))
            if i5>=0:
                Q=[]
                for i in P[:n+1]: c,r=HU[i];a_=170*1.06;Q.append((int(540-2.5*a_+(c+.5)*a_),int(860-3*a_*.86+(r+.5)*a_*.86)))
                for p,q in zip(Q,Q[1:]): cv2.line(K,p,q,(130,255,170),9,AA)
            zoom=1.02+.04*v
        else:
            v=(u-k)/(1-k);oda(K,.6);isik(K,540,960,1000,(120,150,255),.65*(.85+.15*math.sin(t*17)))
            def ic(E): h,w=E.shape[:2];[cv2.rectangle(E,(int(w*(.08+c*.17)),int(h*(.08+r*.145))),(int(w*(.08+c*.17+.15)),int(h*(.08+r*.145+.12))),tuple(float(q*(1.2 if i==yan else .4)) for q in RK[i%6]),-1) for i,(c,r) in enumerate(HU[:18])]
            ekran(K,540,900,.78,t,ic,(70,60,66),(140,150,255));kisi(K,540,1990,760,(8,8,18),kol=(-1,(400,1560)));poly(K,[(300,1500),(440,1480),(470,1640),(330,1660)],(236,230,214));[cv2.line(K,(326+i*4,1530+i*28),(424+i*4,1516+i*28),(90,90,120),5,AA) for i in range(4)]
            for i,(x,y) in enumerate(((130,520),(930,560),(150,820),(950,850),(120,1120))):
                poly(K,[(x-75,y-90),(x+75,y-84),(x+72,y+92),(x-78,y+86)],(236,230,180));yazi(K,str(i+1),x,y,96,(60,50,90)) if v>i*.12 else None
            zoom=1.02+.06*v
    elif s==6:
        k=(an('ama',6,.55)-Z[6])/D
        if u<k:
            v=u/k;K[:]=SAHNE_;spot(K,t,.3);dx=-300*(1-ss(0,.35,v));f=lambda a,b:(540+a+dx,900+b-a*.05);poly(K,[f(-420,-200),f(420,-200),f(420,200),f(-420,200)],(222,238,222));cv2.polylines(K,[np.array([f(-396,-176),f(396,-176),f(396,176),f(-396,176)],np.int32)],True,(70,130,90),7,AA);yazi(K,'ÇEK',540+dx-250,900-105,66,(50,100,70));yazi(K,'110.237 $',540+dx,910,140,(30,80,50));poly(K,[f(-640,40),f(-400,-20),f(-390,90),f(-640,220)],(14,12,26));kisi(K,900,2050,900,C0,kol=(-1,(800,1210)));zoom=1.02+.06*v
        else:
            v=(u-k)/(1-k);K[:]=GECE*(.9-.3*v);yildiz(K,t);isik(K,800,320,330,(150,170,215),.6);cv2.circle(K,(800,320),70,(224,230,240),-1,AA);poly(K,[(0,1420),(1080,1400),(1080,1920),(0,1920)],C0);poly(K,[(250,1430),(250,960),(540,740),(830,960),(830,1430)],(34,28,44));poly(K,[(210,975),(540,715),(870,975),(840,1000),(540,765),(240,1000)],(58,44,60));poly(K,[(330,1060),(470,1060),(470,1210),(330,1210)],(255,208,120));poly(K,[(600,1090),(730,1090),(730,1425),(600,1425)],(70,46,40));isik(K,400,1135,280,(255,190,100),.6);agac(K,[(60,620),(1010,560)],1430,(10,12,24));zoom=1.02+.16*v
    else:
        k1=(an('gece',7,.45)-Z[7])/D;k2=(an('hirsiz',7,.70)-Z[7])/D
        if u<k1:
            v=u/k1;oda(K,.95);isik(K,540,700,900,(255,210,140),.75);poly(K,[(120,1260),(960,1260),(1010,1330),(70,1330)],(120,76,52));poly(K,[(150,1330),(210,1330),(210,1700),(150,1700)],(84,52,38));poly(K,[(870,1330),(930,1330),(930,1700),(870,1700)],(84,52,38));n=int(9*min(1,v*1.5))+1;[deste(K,250+(i%3)*290,1258-(i//3)*124,1.25,4) for i in range(min(n,9))];yazi(K,'40.000 $',540,775,105,ALTIN,ss(.35,.5,v),PB,.7);zoom=1.02+.08*v
        elif u<k2:
            v=(u-k1)/(k2-k1);oda(K,.35);poly(K,[(330,560),(750,560),(750,1420),(330,1420)],(20,26,50));cv2.rectangle(K,(320,550),(760,1420),(70,50,50),18,AA);isik(K,540,900,700,(120,150,220),.6);poly(K,[(330,1420),(750,1420),(1000,1920),(80,1920)],(70,74,100));kisi(K,540,1440,700,C0,kol=(1,(690,1120)));zoom=1.02+.08*v
        else:
            v=(u-k2)/(1-k2);oda(K,.42);isik(K,300,700,620,(120,150,220),.5);poly(K,[(120,1260),(960,1260),(1010,1330),(70,1330)],(100,64,46));poly(K,[(150,1330),(210,1330),(210,1700),(150,1700)],(70,44,34));poly(K,[(870,1330),(930,1330),(930,1700),(870,1700)],(70,44,34));poly(K,[(760,520),(1010,520),(1010,1040),(760,1040)],(28,40,76));cv2.rectangle(K,(755,515),(1015,1045),(80,60,58),14,AA);cv2.circle(K,(930,620),34,(224,230,240),-1,AA)
            q=ss(0,.5,v);[(kisi(K,840+i*95+240*q,1060-6*abs(math.sin(t*8+i)),330,C0,yur=t*8+i),cv2.circle(K,(int(800+i*95+240*q),900),62,(54,46,52),-1,AA)) for i in range(2)] if q<.98 else None;K[:, :755]=K[:, :755]
            cv2.ellipse(K,(540,1255),(120,20),0,0,360,(60,40,34),-1,AA);para(K,640,1246,.2,.7,.4);kisi(K,300,1960,900,(6,6,14),kol=(1,(330,1200)));yazi(K,'0 $',540,1120,150,(255,70,60),ss(.3,.42,v),PB,.6);zoom=1.02+.07*v
    if zoom!=1 or sar!=[0,0]: K=cv2.warpAffine(K,np.float32([[zoom,0,540*(1-zoom)+sar[0]],[0,zoom,1000*(1-zoom)+sar[1]]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return np.clip(K*VIG+GR[fr%5],0,255).astype(np.uint8)
if __name__=='__main__':
    cv2.setNumThreads(1)
    if sys.argv[1]=='x':
        for f in map(int,sys.argv[2:]): cv2.imwrite(f'x{f:04d}.jpg',cv2.resize(kare(f)[...,::-1],(360,640),interpolation=cv2.INTER_AREA))
    else:
        for f in range(int(sys.argv[1]),int(sys.argv[2])): sys.stdout.buffer.write(kare(f).tobytes())
