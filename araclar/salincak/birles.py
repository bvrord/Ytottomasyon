import numpy as np,cv2,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from yol import *
NP=40;YOK=0;PZ={}
def poz(i):
    if i not in PZ: PZ[i]=np.fromfile(f'poz3/{i:02d}.raw',np.uint8).reshape(1240,1080,4)
    return PZ[i]
F=lambda b:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',b)
KES={}
def yaz(s,b,renk=(255,255,255),k=10,g=(18,22,44)):
    a=(s,b,renk,k)
    if a not in KES:
        f=F(b);x0,y0,x1,y1=f.getbbox(s,stroke_width=k,anchor='ls');w,h=x1-x0+40,y1-y0+44;im=Image.new('RGBA',(w,h));go=Image.new('RGBA',(w,h));p=(20-x0,16-y0)
        ImageDraw.Draw(go).text((p[0],p[1]+6),s,font=f,fill=(0,0,0,170),stroke_width=k,stroke_fill=(0,0,0,170),anchor='ls');ImageDraw.Draw(im).text(p,s,font=f,fill=renk+(255,),stroke_width=k,stroke_fill=g+(255,),anchor='ls')
        im=Image.alpha_composite(go.filter(ImageFilter.GaussianBlur(7)),im);q=np.asarray(im).astype(np.float32);q=np.dstack([q[...,:3]*q[...,3:]/255,q[...,3]]);KES[a]=q
    return KES[a]
def bas(K,q,x,y,o=1.,al=1.,ort=True):
    if al<=.01 or o<=.02: return
    if abs(o-1)>.004: q=cv2.resize(q,None,fx=o,fy=o,interpolation=cv2.INTER_LINEAR)
    h,w=q.shape[:2];x=int(round(x-w/2 if ort else x));y=int(round(y-h/2));X0,Y0=max(0,x),max(0,y);X1,Y1=min(1080,x+w),min(1920,y+h)
    if X1<=X0 or Y1<=Y0: return
    q=q[Y0-y:Y1-y,X0-x:X1-x]*al;K[Y0:Y1,X0:X1]=K[Y0:Y1,X0:X1]*(1-q[...,3:]/255)+q[...,:3]
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
zip_=lambda d:0 if d<0 else .4+.8*d/.12 if d<.12 else 1.2-.2*(d-.12)/.1 if d<.22 else 1
TW=Image.open('/dev/null') if 0 else None
def metin(x): return (f'{x/1000:.0f}','km') if x>=10000 else (f'{x:,.0f}'.replace(',','.'),'metre')
def kare(w,t,ca):
    K=cv2.resize(w,(1080,1920),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    K=K+.55*(K-cv2.GaussianBlur(K,(0,0),2.0));
    pk=np.maximum(cv2.resize(K,(270,480),interpolation=cv2.INTER_AREA)-205,0);K+=cv2.resize(cv2.GaussianBlur(pk,(0,0),9),(1080,1920))*.9
    # govde
    f=(ca+.40)/1.12*(NP-1);i=int(min(NP-1,max(0,round(f))));dy=-(f-i)*(1.12/(NP-1))*.5*1066;p=poz(i).astype(np.float32)
    o=.006*math.sin(t*5.3);M=np.float32([[1,0,0],[0,1,0]]);B=cv2.warpAffine(p,np.float32([[1,0,0],[0,1,dy]]),(1080,1240),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) if abs(dy)>.3 else p.copy();B[:560,:235]=p[:560,:235];B[:560,845:]=p[:560,845:]
    h=durum(t%SURE)['h'];uz=ss(6000,15000,h);ren=np.array((1-.10*uz,1-.10*uz,1+.10*uz),np.float32)
    K[680:]=K[680:]*(1-B[...,3:]/255)+B[...,:3]*ren
    # vinyet
    global VG
    if 'VG' not in globals():
        y,x=np.mgrid[0:1920,0:1080].astype(np.float32);VG=(1-.30*np.clip(((x-540)/540)**2*.6+((y-960)/960)**2*.7-.45,0,1))[...,None]
    K*=VG
    if YOK: return np.clip(K,0,255).astype(np.uint8)
    # sayac
    x=max(1,goster(h));s,b=metin(x);yuk=x>=2000;r=(255,214,64) if yuk else (255,255,255)
    gx,y0,y1=118,980-250,330;lg=lambda v:min(1,max(0,math.log10(max(v,3)/3)/math.log10(400000/3)))
    d=ImageDraw;im=Image.new('RGBA',(200,470));dr=d.Draw(im);dr.rounded_rectangle((78,20,122,440),22,fill=(16,20,42,215),outline=(255,255,255,255),width=6)
    u=lg(x);top=432-int(404*u);rk=(255,176,40) if not yuk else (255,214,64)
    if top<428: dr.rounded_rectangle((86,top,114,432),14,fill=rk+(255,))
    for v in(20,139,828,11000,80000): yy=432-int(404*lg(v));dr.line((86,yy,104,yy),fill=(255,255,255,190),width=3)
    dr.ellipse((68,top-32,132,top+32),fill=(214,40,44,255),outline=(255,255,255,255),width=6);dr.line((100,top-32,100,top-60),fill=(255,255,255,255),width=5)
    q=np.asarray(im).astype(np.float32);q=np.dstack([q[...,:3]*q[...,3:]/255,q[...,3]]);bas(K,q,gx-22,410,.84)
    bas(K,yaz(s,86 if len(s)<5 else 70,r,10),max(gx,112),640);bas(K,yaz(b,46,(255,255,255),8),max(gx,112),702)
    # etiketler
    for a,e in ETIKET:
        z=t-(a-.62)
        if 0<=z<1.55: al=1-ss(1.3,1.55,z);bas(K,yaz(e,min(92,int(92*13/max(13,len(e)))),(255,255,255),12),600,330,zip_(z),al);bas(K,yaz(('%s km'%metin(goster([q for q in U if q[0]==a][0][2]+2))[0]) if goster([q for q in U if q[0]==a][0][2]+2)>=10000 else metin(goster([q for q in U if q[0]==a][0][2]+2))[0]+' m',120,(255,214,64),13),600,455,zip_(z-.1),al)
    if t<2.9: al=1-ss(2.6,2.9,t);zz=1.0 if t<.1 else 1+.025*math.sin(t*7);bas(K,yaz('SEN KAÇINCI',104,(255,255,255),13),600,300,zz,al);bas(K,yaz('METREDE',104,(255,255,255),13),600,415,zz,al);bas(K,yaz('İNERDİN?',150,(255,214,64),15),600,560,zz,al)
    if t>26.35: z=t-26.35;bas(K,yaz('KAÇTA İNDİN?',104,(255,255,255),13),600,330,zip_(z));bas(K,yaz('YORUMA YAZ!',118,(255,214,64),14),600,460,zip_(z-.15))
    return np.clip(K,0,255).astype(np.uint8)
