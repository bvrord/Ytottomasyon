import numpy as np, cv2
rng=np.random.default_rng(7)
W,H=1600,3200
def noise(sx,sy,seed):
    r=np.random.default_rng(seed); g=r.random((int(H/sy)+4,int(W/sx)+4)).astype(np.float32)
    big=cv2.resize(g,None,fx=sx,fy=sy,interpolation=cv2.INTER_CUBIC); return big[:H,:W]-.5
def fbm(s,o,seed,sq=.6):
    a=np.zeros((H,W),np.float32); amp=1
    for i in range(o):
        a+=amp*noise(max(s,2),max(s*sq,2),seed+i); s/=2; amp*=.55
    return a
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
soft=fbm(420,7,10)
ridge=1-np.abs(fbm(520,6,50,.75))*2.6
hm=np.clip((yy-2130+fbm(500,3,90)*260)/420,0,1); hm=hm*hm*(3-2*hm)
side=np.clip((np.abs(xx-800)-760+fbm(400,3,120)*140)/200,0,1)
hgt=soft*34+ridge*330*hm+side*60*ridge
gx=cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=5)/64; gy=cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=5)/64
n=np.dstack([-gx,-gy*1.0,np.ones_like(gx)*1.0]); n/=np.linalg.norm(n,axis=2,keepdims=True)
L=np.array([-.62,-.38,.68]); L/=np.linalg.norm(L)
sh=np.clip((n*L).sum(2),0,1)
steppe=np.array([214,166,92],np.float32); dry=np.array([186,131,66],np.float32); green=np.array([150,140,72],np.float32); rock=np.array([176,104,66],np.float32)
a=np.clip(fbm(300,5,200)*1.3+.5,0,1)[...,None]; b=np.clip(fbm(180,5,240)*2-.25,0,1)[...,None]
col=steppe*(1-a)+dry*a; col=col*(1-.55*b)+green*.55*b
col=col*(1-hm[...,None]*.75)+rock*hm[...,None]*.75
light=.42+.86*sh
col=col*light[...,None]
col+=rng.normal(0,4,(H,W,1))
# scrub
for _ in range(2600):
    x,y=rng.integers(0,W),rng.integers(0,H); s=(.6+.7*min(y/2400,1))*rng.uniform(2,6)*(1+hm[y,x])
    cv2.ellipse(col,(int(x+s*.8),int(y+s*.3)),(int(s*1.5)+1,int(s*.6)+1),0,0,360,(92,66,38),-1,cv2.LINE_AA)
    cv2.ellipse(col,(x,y),(int(s)+1,int(s*.7)+1),0,0,360,(118,112,52) if rng.random()<.7 else (150,128,66),-1,cv2.LINE_AA)
# river centre line
def rx(y): return 235+46*np.sin(y/210)+22*np.sin(y/87+1)-np.clip((y-1900)/6,0,400)
c=rx(yy); w=(30+yy/75); d=np.abs(xx-c+fbm(60,3,300)*16)/w
bank=np.clip(1.55-d,0,1)[...,None]; core=np.clip((1-d)*5,0,1)[...,None]
wet=col*(1-bank*.45)+np.array([96,92,44])*bank*.45
wave=(fbm(46,3,400,.35)*60)[...,None]
wat=np.array([44,122,132],np.float32)+wave+np.clip(1-d,0,1)[...,None]*np.array([-10,-22,-16])
wet=wet*(1-core)+wat*core
crack=np.clip(1-np.abs(fbm(38,2,500,.6))*16,0,1)[...,None]
bed=np.array([158,112,70],np.float32)*(1-.45*crack)
dr=col*(1-bank*.35)+np.array([140,96,58])*bank*.35; dr=dr*(1-core)+bed*core
for nme,im in(('wet',wet),('dry',dr)):
    cv2.imwrite(nme+'.jpg',np.clip(im,0,255).astype(np.uint8)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,93])
