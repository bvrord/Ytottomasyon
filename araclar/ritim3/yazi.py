from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,os,struct
os.makedirs('yazi',exist_ok=True);P='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
def y(ad,satirlar,boy,renk,ko=10,gol=(6,10,44),ara=1.02):
    f=[ImageFont.truetype(P,int(boy*(s[1] if isinstance(s,tuple) else 1))) for s in satirlar]; tx=[s[0] if isinstance(s,tuple) else s for s in satirlar]
    g=[a.getbbox(b,stroke_width=ko,anchor='ls') for a,b in zip(f,tx)]; w=max(b[2]-b[0] for b in g)+40; yk=[int(a.size*ara) for a in f]; h=sum(yk)+ko*2+50
    im=Image.new('RGBA',(w,h),(0,0,0,0)); s=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im);ds=ImageDraw.Draw(s); Y=ko+6
    for i,(a,b) in enumerate(zip(f,tx)):
        Y+=yk[i]; r=renk[i] if isinstance(renk,list) else renk; yy=Y-int(a.size*.18)
        ds.text((w//2,yy+8),b,font=a,fill=(0,0,0,150),stroke_width=ko+2,stroke_fill=(0,0,0,150),anchor='ms'); d.text((w//2,yy),b,font=a,fill=r+(255,),stroke_width=ko,stroke_fill=gol+(255,),anchor='ms')
    im=Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(7)),im); a=np.asarray(im).astype(np.uint16).copy(); a[...,:3]=a[...,:3]*a[...,3:]//255
    open(f'yazi/{ad}.raw','wb').write(struct.pack('ii',w,h)+a.astype(np.uint8).tobytes()); assert w<1060 or ad=='x',(ad,w)
B=(255,255,255);S=(255,214,64);T=(170,255,110);M=(200,150,255)
for i in range(10): y(f'r{i}',[str(i)],210,B,14)
y('basla',[('3. SEVİYE',.80),('KIRMIZIYA',1.05),('BASMA!',1.45)],118,[S,B,(255,70,60)],13)
y('sol',['SOL'],62,T,9);y('sag',['SAĞ'],62,M,9);y('kombo',['KOMBO'],60,S,8);y('hizlan',['HIZLANIYOR!'],136,S,14)
for i,(s,r) in enumerate((('MÜKEMMEL!',S),('SÜPER!',T),('HARİKA!',M),('DEVAM!',B))): y(f's{i}',[s],100,r,11)
y('son',[('KAÇINI',1),('YAKALADIN?',1.1)],128,[B,S],14);y('son2',['YORUMA YAZ, ABONE OL!'],66,B,10)

y('yil',['3. SEVİYE'],150,(120,240,255),14,(10,30,90))
y('bom',['KIRMIZIYA BASMA!'],96,(255,90,80),12)
