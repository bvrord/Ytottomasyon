"""kapak.py <cikti.jpg> <arka.png> <y> satir|boy|renk ...  : dikey kapak (1080x1920)"""
import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
P='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
R=dict(b=(255,255,255),s=(255,222,40),k=(255,58,48))
im=Image.open(sys.argv[2]).convert('RGB').resize((1080,1920),Image.LANCZOS);im=ImageEnhance.Color(im).enhance(1.25);im=ImageEnhance.Contrast(im).enhance(1.08)
L=[a.split('|') for a in sys.argv[4:]];y=int(sys.argv[3])
g=Image.new('L',(1,1920));h=sum(int(int(b)*1.08) for _,b,_ in L)
g.putdata([int(165*max(0,1-max(0,abs(q-y-h/2)-h/2)/170)) for q in range(1920)]);im.paste((8,8,22),(0,0),g.resize((1080,1920)))
s=Image.new('RGBA',im.size,(0,0,0,0));t=Image.new('RGBA',im.size,(0,0,0,0))
for m,b,r in L:
    f=ImageFont.truetype(P,int(b))
    while f.getbbox(m,stroke_width=16)[2]>1010: f=ImageFont.truetype(P,f.size-4)
    yy=y+int(f.size*.9);ImageDraw.Draw(s).text((540,yy+14),m,font=f,fill=(0,0,0,220),stroke_width=20,stroke_fill=(0,0,0,220),anchor='ms');ImageDraw.Draw(t).text((540,yy),m,font=f,fill=R[r],stroke_width=16,stroke_fill=(10,10,24),anchor='ms');y+=int(f.size*1.08)
im=Image.alpha_composite(Image.alpha_composite(im.convert('RGBA'),s.filter(ImageFilter.GaussianBlur(12))),t).convert('RGB');im.save(sys.argv[1],quality=93)
