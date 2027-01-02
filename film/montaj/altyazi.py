import json
J=json.load(open('zaman.json'));S=J['sure'];B=[0]
for s in S:B.append(B[-1]+s)
R={'N':'FFFFFF','DENIZ':'FFD27A','DEDE':'8CE0A0','MUHTAR':'7FD4FF','ANNE':'C9A6FF'} # BGR
z=lambda t:'%d:%02d:%05.2f'%(t//3600,t%3600//60,t%60)
o=['[Script Info]','ScriptType: v4.00+','PlayResX: 1920','PlayResY: 1080','WrapStyle: 2','ScaledBorderAndShadow: yes','[V4+ Styles]','Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding',
'Style: A,Poppins,72,&H00FFFFFF,&H00FFFFFF,&H00140A08,&H90000000,-1,0,0,0,100,100,0,0,1,4.5,2,2,160,160,70,1','Style: T,Poppins,104,&H00FFFFFF,&H00FFFFFF,&H00140A08,&H90000000,-1,0,0,0,100,100,2,0,1,5,3,5,80,80,0,1','[Events]','Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text']
def ek(a,b,t,st='A',l=0): o.append(f'Dialogue: {l},{z(a)},{z(b)},{st},,0,0,0,,{t}')
for k in J['kon']:
    n=k['no'];w=k['kel'];b=k['bas'];P=[];c=[]
    for i,x in enumerate(w):
        c.append(i);uz=len(' '.join(w[j] for j in c))
        if x[-1] in '.!?:' and uz>12 or uz>52 or (x[-1]==',' and uz>26) or i==len(w)-1: P.append(c);c=[]
    Q=[]
    for c in P:
        if Q and len(c)==1 and len(Q[-1])<7 and w[Q[-1][-1]][-1] not in '.!?': Q[-1]+=c
        else: Q.append(list(c))
    for i,c in enumerate(Q):
        a=B[n]+b[c[0]]-.06;e=B[n]+(b[Q[i+1][0]]-.06 if i+1<len(Q) else k['bit']+.35);r=R[k['kim']]
        t=' '.join(w[j] for j in c);f='{\\fad(90,70)\\c&H'+r+'&'+('\\i1' if n in(28,30,31) else '')+'}'
        ek(max(0,a),e,f+('— ' if k['kim']!='N' and i==0 and n not in(28,30,31) else '')+t)
t0=B[0]+J['kon'][0]['bit']+.25
ek(t0,B[1]-.1,'{\\fad(350,250)\\an5\\pos(960,470)\\fsp4}KÖYDE HERKES{\\N}'.replace('{\\N}','\\N')+'{\\c&H46CEFF&}ONU TANIYORDU','T',1)
e=B[36]+J['kon'][36]['bit']+.5
ek(e,B[-1]-.3,'{\\fad(400,300)\\an8\\pos(960,90)\\fs88}Sen olsan ne derdin?','T',1);ek(e+.7,B[-1]-.3,'{\\fad(300,300)\\an2\\pos(960,985)\\fs66}Yoruma yaz  •  {\\c&H46CEFF&}Abone ol','T',1)
open('altyazi.ass','w').write('\n'.join(o)+'\n')
