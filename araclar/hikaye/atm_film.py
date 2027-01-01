import sys,json,os,importlib.util,math,random
import cv2,numpy as np
_d=os.getcwd();os.chdir('/home/claude/larson2')
_s=importlib.util.spec_from_file_location('larson','/home/claude/larson2/film.py');_m=importlib.util.module_from_spec(_s);_s.loader.exec_module(_m);os.chdir(_d)
globals().update({k:v for k,v in vars(_m).items() if not k.startswith('__')})
Z=json.load(open('sahne.json')) if os.path.exists('sahne.json') else [0,3.2,7,11,13.8,18.5,21.2,25,30.5]
AN=json.load(open('an.json')) if os.path.exists('an.json') else {}
an=lambda k,s,u:AN.get(k,Z[s]+u*(Z[s+1]-Z[s]))
KOYU=(6,6,14);YES=(120,255,160);KIR=(255,70,60)
def dik(K,x0,y0,x1,y1,c): poly(K,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],c)
def tekerlek(K,x,y,r): cv2.circle(K,(int(x),int(y)),int(r),(14,14,20),-1,AA);cv2.circle(K,(int(x),int(y)),int(r*.45),(130,134,150),-1,AA)
def siren(K,x,y,t,g=.8):
    a=int(t*7)%2;isik(K,x,y,520,(255,40,50) if a else (60,90,255),g)
def polisarac(K,x,y,o,t):
    f=lambda u,v:(x+u*o,y+v*o);poly(K,[f(-300,-130),f(-190,-140),f(-120,-235),f(90,-235),f(180,-140),f(300,-115),f(310,-40),f(-310,-40)],(236,240,248));poly(K,[f(-300,-110),f(302,-100),f(306,-66),f(-306,-66)],(30,60,160));poly(K,[f(-170,-142),f(-110,-222),f(-20,-222),f(-20,-142)],(40,52,84));poly(K,[f(0,-142),f(0,-222),f(80,-222),f(155,-142)],(40,52,84))
    a=int(t*7)%2;poly(K,[f(-70,-262),f(-12,-262),f(-12,-236),f(-70,-236)],(255,50,50) if a else (90,20,24));poly(K,[f(-12,-262),f(46,-262),f(46,-236),f(-12,-236)],(30,40,110) if a else (80,120,255))
    for u in(-185,185): tekerlek(K,*f(u,-40),56*o)
    yazi(K,'POLİS',*f(0,-86),int(46*o),(255,255,255));siren(K,*f(-12,-250),t,.75)
def sokak(K,t,isk=1):
    K[:]=GECE*isk;yildiz(K,t);isik(K,860,250,260,(150,170,215),.45);cv2.circle(K,(860,250),52,(224,230,240),-1,AA);sehir(K,1330,-60,.30,.55);dik(K,0,1320,1080,1920,(34,36,52));dik(K,0,1320,1080,1338,(70,72,92))
    [poly(K,[(x,1650),(x+140,1650),(x+116,1676),(x-24,1676)],(150,146,120)) for x in range(-40,1200,280)]
def atm(K,t,yaz,renk,alt='',cikis=0,o=1.,x=540,y=860,ek=None):
    f=lambda u,v:(x+u*o,y+v*o);poly(K,[f(-400,-520),f(400,-520),f(430,560),f(-430,560)],(44,62,104));poly(K,[f(-400,-520),f(400,-520),f(400,-390),f(-400,-390)],(30,110,200));yazi(K,'ATM',*f(0,-455),int(104*o),(255,255,255),1,PB,.4)
    poly(K,[f(-330,-350),f(330,-350),f(330,70),f(-330,70)],(20,24,40));poly(K,[f(-300,-322),f(300,-322),f(300,42),f(-300,42)],tuple(np.array(renk)*.16+8));isik(K,*f(0,-140),420*o,renk,.33)
    if yaz:
        L=yaz.split('|');[yazi(K,q,*f(0,-140+(i-(len(L)-1)/2)*112-(26 if alt else 0)),int((96 if len(q)<9 else 74)*o),renk,1,PB,.6) for i,q in enumerate(L)]
    if alt: yazi(K,alt,*f(0,2-26),int(46*o),(210,220,235))
    [poly(K,[f(-300+(i%3)*96,130+(i//3)*78),f(-222+(i%3)*96,130+(i//3)*78),f(-222+(i%3)*96,192+(i//3)*78),f(-300+(i%3)*96,192+(i//3)*78)],(150,160,184)) for i in range(12)]
    poly(K,[f(40,150),f(350,150),f(350,196),f(40,196)],(10,12,20))
    if cikis>0: poly(K,[f(70,176),f(320,176),f(320,176+150*cikis),f(70,176+150*cikis)],(110,176,118));cv2.circle(K,tuple(map(int,f(195,176+75*cikis))),int(36*o*min(1,cikis)),(60,120,76),-1,AA)
def kapi(K,isk=.4,acik=0,x=540,y0=470,y1=1390,w=250):
    dik(K,x-w-34,y0-34,x+w+34,y1,tuple(np.array((104,78,66))*isk*1.4));dik(K,x-w,y0,x+w,y1,(12,14,24))
    if acik<1:
        s=w*2*(1-acik);d=60*acik;poly(K,[(x-w,y0),(x-w+s,y0-d),(x-w+s,y1+d),(x-w,y1)],tuple(np.array((140,84,58))*isk*1.5));q=np.array((112,64,46))*isk*1.5
        for a,b in((.08,.46),(.54,.92)): poly(K,[(x-w+s*.16,y0+(y1-y0)*a),(x-w+s*.84,y0+(y1-y0)*a-d*.6),(x-w+s*.84,y0+(y1-y0)*b+d*.2),(x-w+s*.16,y0+(y1-y0)*b)],tuple(q))
        cv2.circle(K,(int(x-w+s*.9),int((y0+y1)/2+20)),max(4,int(22*(1-acik*.6))),(230,190,100),-1,AA)
def jet(K,x,y,o):
    f=lambda u,v:(x+u*o,y+v*o);poly(K,[f(-60,10),f(-250,190),f(-180,196),f(110,30)],(168,176,196));poly(K,[f(-430,-40),f(-520,-190),f(-440,-190),f(-300,-50)],(210,216,230));poly(K,[f(-470,-30),f(-380,-60),f(260,-66),f(390,-40),f(470,16),f(400,44),f(-340,40)],(242,244,250));poly(K,[f(-470,-4),f(452,8),f(400,44),f(-340,40)],(200,150,60));poly(K,[f(300,-56),f(370,-44),f(406,-12),f(310,-14)],(50,64,100))
    [cv2.circle(K,tuple(map(int,f(-210+i*76,-20))),int(17*o),(60,90,140),-1,AA) for i in range(6)];poly(K,[f(-330,-96),f(-190,-96),f(-176,-62),f(-330,-54)],(180,186,204))
def bar(K,t):
    K[:]=np.array((44,20,34),np.float32);isik(K,540,520,900,(255,120,60),.55);[dik(K,90,y,990,y+20,(110,66,44)) for y in(620,850)]
    for j,y in enumerate((620,850)):
        for i in range(11): r=random.Random(i+j*20);h=110+r.random()*70;x=140+i*80;c=((70,150,90),(200,120,50),(150,50,60),(80,120,190),(210,190,120))[r.randrange(5)];dik(K,x-22,y-h,x+22,y,c);dik(K,x-9,y-h-44,x+9,y-h,c)
    yazi(K,'BAR',540,395,150,(255,90,150),1,PB,1.1+.3*math.sin(t*13))
def kare(fr):
    t=fr/FPS;s=max(i for i in range(len(Z)-1) if t>=Z[i]-1e-6);z=t-Z[s];D=Z[s+1]-Z[s];u=z/D;K=np.empty((H,W,3),np.float32);zoom=1;sar=[0,0]
    if s==0:
        k=an('polis',0,.52);sokak(K,t);q=(t-k)/max(.1,Z[1]-k)
        if t>=k: polisarac(K,-420+2000*q,1440,1.25,t)
        else: siren(K,60,700,t,.25)
        w=9*math.sin(t*7);f=lambda a,b:(540+a+b*.03*math.sin(t*5),770+b+w);poly(K,[f(150,100),f(182,100),f(182,420),f(150,420)],(150,110,76));kisi(K,540,1800,900,KOYU,kol=(1,(706,1010+w)));poly(K,[f(-400,-170),f(400,-190),f(405,130),f(-395,150)],(250,246,236));yazi(K,'BENİ',540,690+w,150,(30,30,50));yazi(K,'YAKALAYIN!',540,830+w,122,(214,30,40));isik(K,540,770,620,(255,240,200),.22);zoom=1.02+.07*u
    elif s==1:
        k=an('hesap',1,.55)
        if t<k:
            v=z/(k-Z[1]);bar(K,t);kisi(K,540,1700,900,KOYU,kol=(1,(760,1190)));dik(K,0,1290,1080,1380,(150,92,56));dik(K,0,1380,1080,1920,(84,48,36));poly(K,[(730,1170),(810,1170),(800,1290),(740,1290)],(230,180,70));dik(K,730,1160,810,1186,(250,246,236));[dik(K,x,1420,x+14,1920,(66,36,28)) for x in range(60,1080,160)];zoom=1.02+.08*v
        else:
            v=(t-k)/(Z[2]-k);K[:]=np.array((14,20,40),np.float32);isik(K,540,860,900,(90,130,255),.5);dik(K,250,330,830,1390,(16,18,28));cv2.rectangle(K,(250,330),(830,1390),(120,128,150),14,AA);dik(K,284,400,796,1320,(236,240,248));yazi(K,'HESABIM',540,520,82,(40,60,110));yazi(K,'BAKİYE',540,730,58,(120,130,150));yazi(K,'3 $',540,900,260,(214,40,50),ss(0,.15,v),PB,0,1+.5*math.exp(-v*9));[dik(K,350,1080+i*70,730-i*90,1108+i*70,(206,212,224)) for i in range(3)];sar=[10*math.exp(-v*6)*math.sin(t*60),0];zoom=1.02+.07*v
    elif s==2:
        k1=an('basarisiz',2,.40);k2=an('hesabinda',2,.70);K[:]=GECE*.75;isik(K,540,700,900,(80,130,255),.4)
        if t<k1: v=z/(k1-Z[2]);atm(K,t,'200 $',(120,190,255),'AKTARILIYOR'+'.'*(1+int(t*4)%3));zoom=1.0+.05*v
        elif t<k2: v=(t-k1)/(k2-k1);atm(K,t,'İŞLEM|BAŞARISIZ',KIR);sar=[14*math.exp(-v*5)*math.sin(t*70),0];K+=np.array((40,2,2),np.float32)*math.exp(-v*3);zoom=1.06
        else: v=(t-k2)/(Z[3]-k2);atm(K,t,'203 $',YES,'BAKİYE',min(1,v*2.2));[para(K,735+140*math.sin(i*2.1+t*2),1140+((t*500+i*190)%700),t*3+i,.7,.6) for i in range(4)];K+=np.array((0,30,10),np.float32)*math.exp(-v*3);zoom=1.06+.05*v
        kisi(K,120,2060,900,KOYU,kol=(1,(300,1190)))
    elif s==3:
        k=an('yine2',3,.58);K[:]=GECE*.8;yildiz(K,t);isik(K,540,700,900,(80,130,255),.4)
        if t<k: v=z/(k-Z[3]);atm(K,t,'BİR DAHA?',ALTIN,'2. GECE',0,.92);kisi(K,120,2060,900,KOYU,kol=(1,(300,1190-30*abs(math.sin(t*8)))));zoom=1.0+.05*v
        else:
            v=(t-k)/(Z[4]-k);n=int(203+19800*ss(0,.8,v));atm(K,t,f'{n:,} $'.replace(',','.'),YES,'BAKİYE',.5+.5*abs(math.sin(t*12)),.92)
            [para(K,random.Random(i).random()*W,(random.Random(i+5).random()*1900+t*800)%1900,t*3+i,.8,math.cos(t*4+i)) for i in range(int(6+22*v))];kisi(K,120,2060,900,KOYU,kol=(1,(280,1010)));sar=[4*math.sin(t*43),4*math.cos(t*39)];zoom=1.05+.05*v
    elif s==4:
        k=an('jet',4,.70)
        if t<k:
            v=z/(k-Z[4]);K[:]=SAHNE_*.7+np.array((0,26,12),np.float32);spot(K,t,.2);n=int(1600000*ss(0,.82,v)**1.3);c=int(24*min(1,v*1.25))+1
            for i in range(min(c,24)): deste(K,190+(i%4)*233,1400-(i//4)*108,1.12,3)
            yazi(K,f'{n:,} $'.replace(',','.'),540,560,170 if n<1000000 else 150,ALTIN,1,PB,.9,1+.03*math.sin(t*22));yazi(K,'4,5 AYDA',540,400,72,(220,214,236));konfeti(K,t,70);zoom=1.02+.07*v
        else:
            v=(t-k)/(Z[5]-k);K[:]=TAN;isik(K,820,620,700,(255,220,150),.7)
            for i in range(6): r=random.Random(i);x=(r.random()*1400-v*700*(.5+r.random()))%1500-200;y=420+i*170;[cv2.ellipse(K,(int(x+a*70),int(y-abs(2-a)*-14)),(90,34),0,0,360,(255,214,190),-1,AA) for a in range(4)]
            jet(K,430+140*v,880-60*v+8*math.sin(t*4),1.0);[para(K,200-v*500-i*120+60*math.sin(i),930+40*math.sin(i*2+t*5),t*4+i,.6,.7) for i in range(5)];yazi(K,'ÖZEL JET',540,560,140,(70,30,90),ss(0,.12,v));zoom=1.02+.06*v
    elif s==5:
        k=an('kapi1',5,.52);v=max(0,(t-k)/(Z[6]-k));oda(K,.35);isik(K,540,900,800,(90,110,220),.35);kapi(K,.42)
        dik(K,290,1390,790,1404,(255,226,150));poly(K,[(290,1404),(790,1404),(960,1640),(120,1640)],(112,96,70));isik(K,540,1400,420,(255,220,140),.35)
        if t>=k: x=540+(1-ss(0,.3,v))*260;[poly(K,[(x+q-44,1392),(x+q+44,1392),(x+q*1.5+56,1640),(x+q*1.5-56,1640)],(10,10,18)) for q in(-80,80)];yazi(K,'TAK',300,620,110,(255,226,150),ss(.35,.4,v),PB,.5);yazi(K,'TAK?',760,500,130,(255,226,150),ss(.55,.6,v),PB,.5);sar=[9*math.sin(t*50)*(ss(.35,.4,v)-ss(.75,.9,v)),0]
        kisi(K,230,2100,760,KOYU);zoom=1.02+.13*u
    elif s==6:
        k=an('uc',6,.50);k2=an('kapi2',6,.76)
        if t<k:
            v=z/(k-Z[6]);oda(K,.6);isik(K,620,820,800,(120,200,255),.6);kisi(K,480,2000,1150,KOYU,kol=(1,(640,1010)));poly(K,[(610,900),(690,915),(655,1100),(575,1085)],(30,34,48));yazi(K,'BANKA',540,470,110,(150,215,255),1,PB,.6);[cv2.ellipse(K,(690,960),(60+i*46,60+i*46),0,-50,50,(150,215,255),7,AA) for i in range(3) if (t*4+i)%3<2];zoom=1.02+.08*v
        else:
            v=min(1,(t-k)/(k2-k));oda(K,.42);isik(K,540,900,800,(110,130,220),.4);kapi(K,.5);dik(K,290,1390,790,1398,(120,110,90))
            y=2011+min(3,int(v*3.99));f=lambda a,b:(870+a,560+b);poly(K,[f(-150,-150),f(150,-150),f(150,160),f(-150,160)],(246,242,232));poly(K,[f(-150,-150),f(150,-150),f(150,-90),f(-150,-90)],(214,50,56));yazi(K,str(y),870,600,118,(40,40,60));w=(v*3.99)%1
            if y<2014 or w<.3: a=60+300*w;poly(K,[f(-150+a*.2,-90+a),f(150+a*.2,-90+a*1.2),f(150+a*.3,120+a*1.5),f(-150+a*.3,120+a*1.3)],(226,220,206)) if w<.45 and v>0.25 else None
            dik(K,90,1560,370,1590,(96,60,44));dik(K,100,1590,124,1800,(80,50,38));dik(K,336,1590,360,1800,(80,50,38));dik(K,84,1220,112,1590,(96,60,44));kisi(K,240,1800,620,KOYU,kol=(1,(360,1540)));yazi(K,'3 YIL',540,360,130,(255,226,150),ss(0,.2,v),PB,.6)
            if t>=k2: q=(t-k2);yazi(K,'?',540,900,360,(255,226,150),ss(0,.15,q),PB,.7,1+.4*math.exp(-q*7))
            zoom=1.02+.08*(t-k)/(Z[7]-k)
    else:
        k1=an('ve',7,.50);k2=an('hapis',7,.74)
        if t<k1:
            v=z/(k1-Z[7]);oda(K,.45);isik(K,540,800,1000,(110,150,255),.6)
            def ic(E):
                h,w=E.shape[:2];E[:]=np.array((40,56,120),np.float32);cv2.circle(E,(w//2,int(h*.42)),int(h*.20),(8,8,18),-1,AA);cv2.ellipse(E,(w//2,int(h*1.02)),(int(w*.30),int(h*.42)),0,180,360,(8,8,18),-1,AA);cv2.rectangle(E,(0,int(h*.80)),(w,h),(200,30,44),-1)
            ekran(K,540,960,1.05,t,ic,(60,56,66),(140,170,255));yazi(K,'CANLI',300,700,56,(255,80,80),1 if int(t*3)%2 else .4,PB,.4);yazi(K,'HER ŞEYİ ANLATIYOR',540,1180,62,(255,255,255));kalabalik(K,1990,t,.3,KOYU,7,430,1);zoom=1.02+.08*v
        elif t<k2:
            v=(t-k1)/(k2-k1);oda(K,.35);kapi(K,.5,ss(.45,.7,v))
            if v>.45:
                siren(K,540,800,t,.9);[kisi(K,x,1400,h,KOYU) for x,h in((440,700),(640,740))];[(poly(K,[(x-70,1400-h*.93),(x+70,1400-h*.93),(x+52,1400-h*1.03),(x-52,1400-h*1.03)],(10,12,34)),cv2.circle(K,(x,int(1400-h*.965)),13,(240,200,90),-1,AA)) for x,h in((440,700),(640,740))]
            else: yazi(K,'TAK TAK!',540,900,170,(255,226,150),ss(.1,.15,v),PB,.6);sar=[12*math.sin(t*52),0]
            kisi(K,200,2100,800,KOYU);zoom=1.03+.08*v
        else:
            v=(t-k2)/(Z[8]-k2);K[:]=np.array((40,46,64),np.float32);isik(K,540,500,900,(200,215,255),.45);dik(K,0,1420,1080,1920,(26,30,44));dik(K,380,430,700,640,(150,180,225));kisi(K,540,1760,900,KOYU);q=ss(0,.16,v);dx=-1150*(1-q)
            [ (dik(K,60+i*138+dx,0,92+i*138+dx,1920,(92,98,116)),dik(K,60+i*138+dx,0,70+i*138+dx,1920,(150,156,176))) for i in range(8)];dik(K,dx,700,1080+dx,740,(92,98,116));sar=[18*math.exp(-max(0,v-.16)*9)*math.sin(t*70)*(v>.15),0]
            muhur(K,'1 YIL HAPİS',540,1240,136,t-k2-.45,(255,70,60),-7) if t-k2>.45 else None;zoom=1.03+.06*v
    if zoom!=1 or sar!=[0,0]: K=cv2.warpAffine(K,np.float32([[zoom,0,540*(1-zoom)+sar[0]],[0,zoom,1000*(1-zoom)+sar[1]]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return np.clip(K*VIG+GR[fr%5],0,255).astype(np.uint8)
if __name__=='__main__':
    cv2.setNumThreads(1)
    if sys.argv[1]=='x':
        for f in map(int,sys.argv[2:]): cv2.imwrite(f'x{f:04d}.jpg',cv2.resize(kare(f)[...,::-1],(360,640),interpolation=cv2.INTER_AREA))
    else:
        for f in range(int(sys.argv[1]),int(sys.argv[2])): sys.stdout.buffer.write(kare(f).tobytes())
