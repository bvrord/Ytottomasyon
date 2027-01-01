import sys,json,os,importlib.util,math,random
import cv2,numpy as np
_d=os.getcwd();os.chdir('/home/claude/atm')
_s=importlib.util.spec_from_file_location('atmf','/home/claude/atm/film.py');_m=importlib.util.module_from_spec(_s);_s.loader.exec_module(_m);os.chdir(_d)
globals().update({k:v for k,v in vars(_m).items() if not k.startswith('__')})
Z=json.load(open('sahne.json')) if os.path.exists('sahne.json') else [0,3,9.5,13,18,21,26,29.6]
AN=json.load(open('an.json')) if os.path.exists('an.json') else {}
an=lambda k,s,u:AN.get(k,Z[s]+u*(Z[s+1]-Z[s]))
MAVI=(50,110,210);YLK=(255,150,30);TEN=(236,190,150)
def isci(K,x,y,h,t=0,kol=0,maske=1,canta=0,ton=1.,bak=0,kos=None):
    o=h/900;c=lambda q:tuple(np.array(q)*ton);f=lambda a,b:(x+a*o,y-b*o)
    def L(a,b,c_,d,w,col): cv2.line(K,tuple(map(int,f(a,b))),tuple(map(int,f(c_,d))),c(col),max(1,int(w*o)),AA)
    if kos is None: L(-50,330,-56,20,92,(44,50,74));L(50,330,56,20,92,(44,50,74));L(-62,16,-80,14,50,(90,62,40));L(62,16,80,14,50,(90,62,40))
    else:
        s=math.sin(kos);L(-10,330,-10+150*s,40+60*max(0,-s),90,(44,50,74));L(10,330,10-150*s,40+60*max(0,s),90,(44,50,74))
    if kos is None: L(-130,600,-160,360,66,MAVI);cv2.circle(K,tuple(map(int,f(-162,340))),int(36*o),c(TEN),-1,AA)
    else: L(-120,600,-190-60*math.sin(kos),430,66,MAVI)
    if kol: L(130,600,210,480+kol,66,MAVI);cv2.circle(K,tuple(map(int,f(214,470+kol*1.1))),int(36*o),c(TEN),-1,AA)
    else: L(130,600,160,360,66,MAVI);cv2.circle(K,tuple(map(int,f(162,340))),int(36*o),c(TEN),-1,AA)
    poly(K,[f(-140,640),f(140,640),f(120,300),f(-120,300)],c(MAVI));poly(K,[f(-128,640),f(-40,640),f(-30,310),f(-112,310)],c(YLK));poly(K,[f(128,640),f(40,640),f(30,310),f(112,310)],c(YLK))
    for v in(400,500): poly(K,[f(-122,v),f(-34,v),f(-34,v+34),f(-123,v+34)],c((245,248,220)));poly(K,[f(122,v),f(34,v),f(34,v+34),f(123,v+34)],c((245,248,220)))
    X,Y=f(bak*14,770);cv2.circle(K,(int(X),int(Y)),int(112*o),c(TEN),-1,AA);cv2.ellipse(K,(int(X),int(Y-26*o)),(int(122*o),int(104*o)),0,180,360,c((250,200,40)),-1,AA);poly(K,[(X-140*o,Y-30*o),(X+140*o,Y-30*o),(X+130*o,Y-8*o),(X-130*o,Y-8*o)],c((226,176,30)))
    for s in(-1,1): cv2.circle(K,(int(X+(s*44+bak*18)*o),int(Y+14*o)),max(2,int(13*o)),c((20,20,30)),-1,AA)
    if maske: cv2.ellipse(K,(int(X+bak*10*o),int(Y+62*o)),(int(70*o),int(44*o)),0,0,360,c((240,244,248)),-1,AA);[cv2.line(K,(int(X+s*64*o),int(Y+50*o)),(int(X+s*108*o),int(Y+24*o)),c((220,224,230)),max(1,int(7*o)),AA) for s in(-1,1)]
    if canta: cantam(K,*f(-230 if kos is not None else 230,330),.9*o)
def cantam(K,x,y,o):
    f=lambda a,b:(x+a*o,y+b*o);poly(K,[f(-120,-90),f(-60,-140),f(60,-140),f(120,-90),f(140,120),f(-140,120)],(196,176,130));poly(K,[f(-60,-140),f(60,-140),f(40,-176),f(-40,-176)],(150,130,90));yazi(K,'$',x,y+4*o,int(150*o),(50,110,60))
def polis(K,x,y,h,t,bak=0,isaret=0):
    o=h/900;f=lambda a,b:(x+a*o,y-b*o);M=(26,40,92)
    def L(a,b,c_,d,w,col): cv2.line(K,tuple(map(int,f(a,b))),tuple(map(int,f(c_,d))),col,max(1,int(w*o)),AA)
    L(-50,330,-56,20,92,(18,24,54));L(50,330,56,20,92,(18,24,54));L(-130,600,-160,360,66,M);poly(K,[f(-140,640),f(140,640),f(120,300),f(-120,300)],M);poly(K,[f(-122,330),f(122,330),f(120,296),f(-120,296)],(10,10,16));cv2.circle(K,tuple(map(int,f(64,560))),int(26*o),(250,210,90),-1,AA)
    if isaret: L(130,600,250,700,66,M);cv2.circle(K,tuple(map(int,f(262,712))),int(36*o),TEN,-1,AA)
    else: L(130,600,160,360,66,M)
    X,Y=f(bak*16,770);cv2.circle(K,(int(X),int(Y)),int(112*o),TEN,-1,AA);poly(K,[(X-150*o,Y-100*o),(X+150*o,Y-100*o),(X+118*o,Y-40*o),(X-118*o,Y-40*o)],(20,32,80));poly(K,[(X-110*o,Y-42*o),(X+110*o,Y-42*o),(X+(90+bak*40)*o,Y-16*o),(X+(-90+bak*40)*o,Y-16*o)],(8,10,20));cv2.circle(K,(int(X),int(Y-72*o)),int(20*o),(250,210,90),-1,AA)
    for s in(-1,1): cv2.circle(K,(int(X+(s*42+bak*30)*o),int(Y+12*o)),max(2,int(13*o)),(20,20,30),-1,AA)
    cv2.ellipse(K,(int(X+bak*20*o),int(Y+62*o)),(int(20*o),int(14*o)),0,0,360,(120,50,50),-1,AA)
def gunduz(K,t,banka=1):
    g=np.linspace(0,1,H,dtype=np.float32)[:,None,None];K[:]=(1-g)*np.array((110,180,240),np.float32)+g*np.array((236,226,200),np.float32)
    isik(K,880,230,420,(255,236,170),.4)
    for i in range(4): x=(i*330+t*14)%1400-160;[cv2.ellipse(K,(int(x+a*62),int(330+i%2*120-abs(1.5-a)*-12)),(78,32),0,0,360,(250,252,255),-1,AA) for a in range(4)]
    if banka:
        dik(K,70,560,1010,1290,(226,216,196));poly(K,[(30,560),(1050,560),(540,400)],(206,192,168));dik(K,50,548,1030,590,(188,172,146));yazi(K,'BANKA',540,660,120,(40,60,120),1)
        for x in range(130,980,160): dik(K,x,740,x+56,1260,(244,238,224));dik(K,x-12,736,x+68,760,(206,192,168));dik(K,x-12,1240,x+68,1264,(206,192,168))
        dik(K,470,860,610,1290,(70,90,130))
    dik(K,0,1280,1080,1360,(186,186,190));dik(K,0,1360,1080,1920,(84,88,98));[poly(K,[(x,1660),(x+150,1660),(x+126,1684),(x-24,1684)],(236,224,150)) for x in range(-40,1200,280)]
def zirhli(K,x,y,o,t):
    f=lambda a,b:(x+a*o,y+b*o);poly(K,[f(-380,-380),f(170,-380),f(170,-40),f(-380,-40)],(70,110,90));poly(K,[f(170,-300),f(290,-290),f(370,-170),f(370,-40),f(170,-40)],(60,96,78));poly(K,[f(196,-272),f(276,-264),f(336,-170),f(196,-170)],(180,220,240));dik(K,*f(-380,-120),*f(370,-96),(240,200,70));yazi(K,'PARA TAŞIMA',*f(-106,-236),int(78*o),(255,240,180))
    for a in(-230,230): tekerlek(K,*f(a,-36),62*o)
def dere(K,t):
    g=np.linspace(0,1,H,dtype=np.float32)[:,None,None];K[:]=(1-g)*np.array((120,190,236),np.float32)+g*np.array((180,220,200),np.float32);isik(K,820,260,420,(255,236,170),.4)
    for i in range(16): r=random.Random(i);x=(i*90-t*130)%1440-180;h=260+r.random()*240;dik(K,x-12,900-h*.3,x+12,930,(96,66,44));cv2.ellipse(K,(int(x),int(900-h*.6)),(70,int(h*.45)),0,0,360,(40+r.randrange(30),120+r.randrange(40),66),-1,AA)
    dik(K,0,910,1080,980,(96,150,76));dik(K,0,970,1080,1920,(46,130,190))
    for i in range(34): r=random.Random(i*7);y=1000+r.random()*900;w=70+r.random()*150;x=(r.random()*1500-t*(160+y*.16))%1500-200;cv2.line(K,(int(x),int(y)),(int(x+w),int(y)),(130,200,236),8,AA)
def kare(fr):
    t=fr/FPS;s=max(i for i in range(len(Z)-1) if t>=Z[i]-1e-6);z=t-Z[s];D=Z[s+1]-Z[s];u=z/D;K=np.empty((H,W,3),np.float32);zoom=1;sar=[0,0]
    if s==0:
        k=an('ama',0,.45);gunduz(K,t)
        if t<k: v=z/(k-Z[0]);isci(K,300,1400,640,t,ton=.9);isci(K,800,1400,640,t,ton=.9);isci(K,540,1480,760,t);polis(K,540,2020,820,t,bak=math.sin(t*9));yazi(K,'?',540,1020,1,(0,0,0),0);zoom=1.02+.03*v
        else:
            v=(t-k)/(Z[1]-k);[isci(K,x,1400,520,t,ton=.8,bak=math.sin(t*3+x)) for x in(110,325,540,755,970)];[isci(K,x,1500,660,t,bak=math.sin(t*4+x)) for x in(215,540,865)]
            polis(K,540,2060,820,t,bak=1.6*math.sin(t*13));[yazi(K,'?',540+a,1120-b+10*math.sin(t*9+a),200,(255,60,50),ss(.05,.12,v),PB,0) for a,b in((-210,0),(210,0))];zoom=1.05+.10*v
    elif s==1:
        k1=an('bekliyor',1,.22);k2=an('hepsi',1,.55);k3=an('mavi',1,.72)
        if t<k2:
            gunduz(K,t);v=z/(k2-Z[1]);X=(110,970,325,755,540,215,865);n=1+int(6*ss(.25,.85,v))
            for i,x in enumerate(X[:n]): a=ss(0,.12,v-.25-i*.1+.12) if i else 1;isci(K,x,1420+(i>3)*70+(1-a)*260,560+(i>3)*90,t,bak=math.sin(t*3+i))
            yazi(K,'AMERİKA, 2008',540,300,112,(20,40,110),1-ss(.45,.55,v));zoom=1.02+.08*v
        else:
            K[:]=np.array((36,60,120),np.float32);isik(K,540,900,1000,(120,180,255),.5);q=lambda n,d:AN.get(n,k3+d)
            isci(K,540,1560,1120,t);L=(('MAVİ GÖMLEK',k3,820,(90,170,255),(700,880)),('YELEK',q('yelek',.8),1060,(255,180,70),(590,1000)),('MASKE',q('maske',1.3),640,(255,255,255),(560,690)))
            for i,(a,b,y,c,h) in enumerate(L):
                if t>=b: d=t-b;x=830 if i!=1 else 240;yazi(K,a,(540,215,868)[i],(330,900,560)[i],(120,92,72)[i],c,1,PB,.5,1+.5*math.exp(-d*9));cv2.circle(K,h,int(70+60*math.exp(-d*8)),c,9,AA)
            zoom=1.02+.07*(t-k2)/(Z[2]-k2)
    elif s==2:
        k=an('ilani',2,.52);K[:]=np.array((30,26,52),np.float32);isik(K,540,800,1000,(150,120,255),.45)
        if t<k:
            v=z/(k-Z[2]);a=-3+2*math.sin(t*2);M=cv2.getRotationMatrix2D((540,860),a,1);P=np.zeros((H,W,3),np.float32);dik(P,160,420,920,1310,(250,246,232));dik(P,160,420,920,560,(50,110,210));yazi(P,'İŞ İLANI',540,490,104,(255,255,255));yazi(P,'SAATİ 28,5 $',540,660,92,(40,130,70));[yazi(P,q,540,800+i*104,62,(50,50,70)) for i,q in enumerate(('MAVİ GÖMLEK GİY','YELEK GİY','MASKE TAK'))];yazi(P,'YER: BANKA ÖNÜ',540,1170,66,(200,50,50));P=cv2.warpAffine(P,M,(W,H));m=P.sum(2)>20;K[m]=P[m];muhur(K,'SAHTE!',550,980,150,t-an('sahte',2,.12),(230,40,40),-14) if t>an('sahte',2,.12) else None;zoom=1.02+.06*v
        else:
            v=(t-k)/(Z[3]-k);K*=.6;isik(K,540,980,620,(90,170,255),.6);isci(K,540,1900,1250,t,bak=0,ton=.55+.45*ss(.35,.5,v));dik(K,200,1250,880,1660,(50,54,70));dik(K,160,1640,920,1690,(80,84,104));isik(K,540,1240,300,(120,190,255),.45)
            if v>.35: yazi(K,'HIRSIZ!',540,500,220,(255,70,60),1,PB,1,1+.6*math.exp(-(v-.35)*16));sar=[16*math.exp(-(v-.35)*12)*math.sin(t*70),0]
            zoom=1.03+.10*v
    elif s==3:
        k1=an('dort',3,.25);k2=an('polis',3,.66)
        if t<k1: v=z/(k1-Z[3]);gunduz(K,t);[isci(K,x,1400,520,t,bak=-1) for x in(700,850,990)];zirhli(K,-360+850*ss(0,.8,v),1560,1.15,t);zoom=1.03
        elif t<k2:
            v=(t-k1)/(k2-k1);gunduz(K,t);zirhli(K,330-700*v,1480,1.0,t);x=430+190*v;n=int(400000*ss(0,.6,v));isci(K,x,1640+14*abs(math.sin(t*16)),900,t,canta=1,kos=t*16);[para(K,x-150-((i*97+t*700)%520),1100+90*math.sin(i*2.3+t*5)+i%5*50,t*6+i,.7,math.cos(t*5+i)) for i in range(9)];yazi(K,f'{n:,} $'.replace(',','.'),540,420,180,(255,214,60),1,PB,.5,1+.03*math.sin(t*24));sar=[7*math.sin(t*41),6*math.cos(t*37)];zoom=1.05
        else:
            v=(t-k2)/(Z[4]-k2);gunduz(K,t);[isci(K,x,1400,520,t,ton=.85,kol=130+30*math.sin(t*6+x),bak=math.sin(t*3+x)) for x in(110,325,540,755,970)];[isci(K,x,1500,660,t,bak=math.sin(t*4+x),kol=120) for x in(215,865)];siren(K,540,700,t,.35);polis(K,540,2000,900,t,bak=1.7*math.sin(t*12),isaret=int(t*3)%2);yazi(K,'HANGİSİ?',540,360,170,(255,60,50),ss(0,.12,v),PB,.3,1+.05*math.sin(t*20));zoom=1.03+.09*v
    elif s==4:
        k=an('sisme',4,.40)
        if t<k: v=z/(k-Z[4]);gunduz(K,t,1);siren(K,540,800,t,.3);polis(K,540,1900,1150,t,bak=1.8*math.sin(t*11));yazi(K,'NEREDE?',540,420,190,(255,60,50),1,PB,.3,zoom);zoom=1.02+.06*v
        else:
            v=(t-k)/(Z[5]-k);dere(K,t);x=250+520*v;y=1270+18*math.sin(t*5);isci(K,x,y+290,720,t,kol=170+40*math.sin(t*9),maske=0);dik(K,x-330,y+20,x+330,y+330,(46,130,190))
            cv2.ellipse(K,(int(x),int(y)),(250,92),4*math.sin(t*4),0,360,(255,210,40),66,AA);[cv2.ellipse(K,(int(x),int(y)),(250,92),4*math.sin(t*4),a,a+22,(255,255,255),66,AA) for a in range(0,180,60)];cantam(K,x-150,y-70,.72)
            for i in range(20): r=random.Random(i+int(t*8)*31);cv2.circle(K,(int(x-290-r.random()*190),int(y+70-r.random()*120)),int(6+r.random()*13),(220,244,255),-1,AA)
            for i in range(24): r=random.Random(i*7+3);yy=y+90+r.random()*480;w=70+r.random()*130;xx=(r.random()*1500-t*330)%1500-200;cv2.line(K,(int(xx),int(yy)),(int(xx+w),int(yy)),(130,200,236),8,AA)
            yazi(K,'BAY BAY!',540,520,150,(255,255,255),ss(.1,.2,v),PB,.4);zoom=1.02+.05*v
    elif s==5:
        k1=an('ama5',5,.24);k2=an('plaka',5,.68)
        if t<k1:
            v=z/(k1-Z[5]);K[:]=np.array((20,40,90),np.float32);isik(K,540,820,900,(90,150,255),.5);[cv2.line(K,(x,0),(x,1920),(44,70,130),2,AA) for x in range(0,1080,90)];[cv2.line(K,(0,y),(1080,y),(44,70,130),2,AA) for y in range(0,1920,90)]
            yazi(K,'KUSURSUZ PLAN',540,460,118,(255,255,255));[(yazi(K,q,600,690+i*150,86,(200,220,255)),poly(K,[(190,640+i*150),(290,640+i*150),(290,740+i*150),(190,740+i*150)],(40,60,110)),[cv2.line(K,a,b,(90,255,140),16,AA) for a,b in(((206,690+i*150),(236,722+i*150)),((236,722+i*150),(290,646+i*150)))] if v>.12+i*.2 else None) for i,q in enumerate(('KILIK','KALABALIK','PARA','KAÇIŞ'))];zoom=1.02+.05*v
        else:
            sokak(K,t,.9);dik(K,0,520,1080,1330,(52,44,60));[dik(K,(x+(j%2)*60)%1200-60,540+j*66,(x+(j%2)*60)%1200+50,596+j*66,(64,54,72)) for j in range(12) for x in range(0,1200,120)];isik(K,820,640,520,(255,214,140),.5)
            if t<k2:
                v=(t-k1)/(k2-k1);yazi(K,'3 HAFTA ÖNCE',540,330,112,(255,226,150),1,PB,.4);isci(K,760,1480,800,t,maske=1,bak=-1,kol=150);dik(K,860,1060,1070,1480,(50,96,74));dik(K,846,1040,1080,1076,(66,120,92))
                yy=1700;cv2.ellipse(K,(230,yy),(190,230),0,180,360,(104,84,64),-1,AA);cv2.circle(K,(230,yy-270),104,TEN,-1,AA);cv2.ellipse(K,(230,yy-296),(112,90),0,180,360,(120,50,50),-1,AA);cv2.ellipse(K,(230,yy-206),(84,70),0,0,360,(150,146,140),-1,AA);[(cv2.circle(K,(x,yy-276),20,(255,255,255),-1,AA),cv2.circle(K,(x+7,yy-276),10,(20,20,30),-1,AA)) for x in(196,272)];dik(K,30,yy,430,yy+70,(150,116,76));yazi(K,'!',360,yy-430,200,(255,70,60),ss(.45,.5,v),PB,.5);zoom=1.02+.10*v
            else:
                v=(t-k2)/(Z[6]-k2);dik(K,0,0,1080,1920,(40,34,30));isik(K,540,820,900,(255,214,150),.5);M=cv2.getRotationMatrix2D((540,860),-5,1);P=np.zeros((H,W,3),np.float32);dik(P,190,460,890,1290,(252,246,214));[dik(P,190,600+i*110,890,604+i*110,(170,190,220)) for i in range(6)];dik(P,260,460,264,1290,(230,120,120));yazi(P,'PLAKA:',540,660,110,(60,60,90));yazi(P,'ŞÜPHELİ',540,800,96,(60,60,90));n=int(7*ss(.15,.75,v));yazi(P,'XXX 000'[:n],540,1010,150,(200,40,40)) if n else None;P=cv2.warpAffine(P,M,(W,H));m=P.sum(2)>20;K[m]=P[m];px=300+480*ss(.15,.75,v);py=1040-40*ss(.15,.75,v);poly(K,[(px,py),(px+40,py-60),(px+330,py-400),(px+384,py-354),(px+90,py-20)],(60,120,220));poly(K,[(px,py),(px+40,py-60),(px+90,py-20)],(240,214,170));zoom=1.03+.06*v
    else:
        k=an('alti',6,.58)
        if t<k:
            v=z/(k-Z[6]);sokak(K,t);polisarac(K,-200+560*ss(0,.55,v),1500,1.15,t);dik(K,640,1000,640,1000,KOYU);isci(K,800,1620,860,t,maske=0,kol=0);yazi(K,'YAKALANDI!',540,760,150,(255,80,70),ss(.35,.42,v),PB,.7,1+.5*math.exp(-max(0,v-.35)*14));zoom=1.02+.07*v
        else:
            v=(t-k)/(Z[7]-k);K[:]=np.array((40,46,64),np.float32);isik(K,540,500,900,(200,215,255),.45);dik(K,0,1420,1080,1920,(26,30,44));isci(K,540,1760,950,t,maske=0);q=ss(0,.16,v);dx=-1150*(1-q);[(dik(K,60+i*138+dx,0,92+i*138+dx,1920,(92,98,116)),dik(K,60+i*138+dx,0,70+i*138+dx,1920,(150,156,176))) for i in range(8)];dik(K,dx,700,1080+dx,740,(92,98,116));sar=[18*math.exp(-max(0,v-.16)*9)*math.sin(t*70)*(v>.15),0]
            muhur(K,'6 YIL HAPİS',540,1270,136,t-k-.4,(255,70,60),-7) if t-k>.4 else None;zoom=1.03+.06*v
    if zoom!=1 or sar!=[0,0]: K=cv2.warpAffine(K,np.float32([[zoom,0,540*(1-zoom)+sar[0]],[0,zoom,1000*(1-zoom)+sar[1]]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return np.clip(K*VIG+GR[fr%5],0,255).astype(np.uint8)
if __name__=='__main__':
    cv2.setNumThreads(1)
    if sys.argv[1]=='x':
        for f in map(int,sys.argv[2:]): cv2.imwrite(f'x{f:04d}.jpg',cv2.resize(kare(f)[...,::-1],(360,640),interpolation=cv2.INTER_AREA))
    else:
        for f in range(int(sys.argv[1]),int(sys.argv[2])): sys.stdout.buffer.write(kare(f).tobytes())
