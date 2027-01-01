set -e
python3 montaj.py; python3 ../son.py . "Monroe"
python3 - <<'P'
import json,re
z=json.load(open('zaman.json'));w=z['w'];b=z['bas'];sb=z['sb']+[len(w)]
def a(s,k,n=0): i=[j for j in range(sb[s],sb[s+1]) if w[j].startswith(k)][n];return b[i]
A=dict(ama=a(0,'ama'),bekliyor=a(1,'Bankanın'),hepsi=a(1,'Hepsinin'),mavi=a(1,'mavi'),yelek=a(1,'yelek'),maske=a(1,'maske'),sahte=a(2,'sahte'),ilani=a(2,'İlanı'),dort=a(3,'Dört'),polis=a(3,'Polis'),sisme=a(4,'Şişme'),ama5=a(5,'Ama'),plaka=a(5,'plakasını'),alti=a(6,'Altı'));
json.dump(A,open('an.json','w'));print(A)
u=[]
for l in open('altyazi.ass').read().split('\n'):
    if re.search(r'pos\(5[0-9]0,(9|1[01])[0-9]+\)',l) and '\\fs' not in l.split('pos')[0]: l=re.sub(r'pos\((5[0-9]0),(9|1[01])[0-9]+\)',r'pos(\1,1475)',l);l=re.sub(r'(\\1?c)&H(?!0*FFFFFF)[0-9A-Fa-f]+&?',r'\1&H46CEFF&',l)
    u.append(l.replace('pos(540,463)','pos(540,200)').replace('pos(540,657)','pos(540,375)').replace('pos(540,400)','pos(540,150)').replace('pos(540,500)','pos(540,245)').replace('pos(540,634)','pos(540,365)'))
open('altyazi.ass','w').write('\n'.join(u))
P
python3 ses2.py; ../bitir.sh
ffmpeg -v error -y -i yeni.mp4 -vf scale=720:-2 -c:v libx264 -preset veryfast -crf 25 -c:a copy -movflags +faststart hirsiz.mp4
python3 -c "
import sys,json;sys.path.insert(0,'/home/claude/ytottomasyon');import shorts;print('ses tam',shorts.ses_tam('yeni.mp4',json.load(open('sahne.json'))[-1]))"
ffmpeg -v error -y -i yeni.mp4 -vf "fps=1,scale=230:-1,tile=11x4" -frames:v 1 k.png
