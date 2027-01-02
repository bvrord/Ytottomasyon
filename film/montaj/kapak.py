from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
P='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
im=Image.open('film/kapak_ham.png').convert('RGB');im=ImageEnhance.Color(im).enhance(1.18);im=ImageEnhance.Contrast(im).enhance(1.10)
W,H=im.size;g=Image.new('L',(1,H));g.putdata([int(215*max(0,(y/H-.60)/.40)**.8) if y/H>.6 else 0 for y in range(H)]);im.paste((8,6,18),(0,0),g.resize((W,H)));im=im.convert('RGBA')
s=Image.new('RGBA',im.size,(0,0,0,0));t=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(t);e=ImageDraw.Draw(s)
for m,b,y,c in(('HERKES ONU',150,880,(255,255,255)),('TANIYORDU!',190,1045,(255,222,40))):
    f=ImageFont.truetype(P,b);e.text((W//2,y+14),m,font=f,fill=(0,0,0,230),stroke_width=24,stroke_fill=(0,0,0,230),anchor='ms');d.text((W//2,y),m,font=f,fill=c,stroke_width=17,stroke_fill=(10,10,24),anchor='ms')
im=Image.alpha_composite(Image.alpha_composite(im,s.filter(ImageFilter.GaussianBlur(13))),t).convert('RGB').resize((1280,720),Image.LANCZOS);im.save('kapak.jpg',quality=92)
