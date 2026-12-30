import numpy as np, cv2
rng=np.random.default_rng(19)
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
soft=fbm(420,7,710)
ridge=1-np.abs(fbm(520,6,50,.75))*2.6
hm=np.zeros((H,W),np.float32)
side=np.clip((np.abs(xx-800)-760+fbm(400,3,120)*140)/200,0,1)
hgt=soft*34+ridge*330*hm+side*60*ridge
gx=cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=5)/64; gy=cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=5)/64
n=np.dstack([-gx,-gy*1.0,np.ones_like(gx)*1.0]); n/=np.linalg.norm(n,axis=2,keepdims=True)
L=np.array([-.62,-.38,.68]); L/=np.linalg.norm(L)
sh=np.clip((n*L).sum(2),0,1)
steppe=np.array([176,158,104],np.float32); dry=np.array([150,122,78],np.float32); green=np.array([104,120,66],np.float32); rock=np.array([176,104,66],np.float32)
a=np.clip(fbm(300,5,820)*1.3+.5,0,1)[...,None]; b=np.clip(fbm(180,5,840)*2-.25,0,1)[...,None]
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
cv2.imwrite('yer.jpg',np.clip(col,0,255).astype(np.uint8)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,92])
