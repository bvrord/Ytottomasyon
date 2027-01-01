import sys,json;sys.path.insert(0,'/home/claude');from ortam import *
Z=json.load(open('sahne.json'));A=json.load(open('an.json'));s=Ses('ham_ses.wav',Z[-1]);E=Z[-1]
def siren(a,b,g):
    q=a;i=0
    while q<b-.05: s.bip(q,.26,g,(680,900)[i%2]);q+=.28;i+=1
def arp(a,b,g,n=(523,659,784,1047),h=.11):
    q=a;i=0
    while q<b: s.bip(q,.06,g,n[i%len(n)]);q+=h;i+=1
def kapi(a,g=.2): [s.vur(a+d,g,85,.22) or s.tik(a+d,g*.35,300,1600,140) for d in(0,.19)]
def pizz(a,b,g,n=(262,311,349,392,349,311),h=.2):  # sinsi adim
    q=a;i=0
    while q<b-.05: s.can(q,g,n[i%len(n)],.22);q+=h;i+=1
pizz(.1,Z[1],.010);s.vur(A['ama'],.12,80,.3);[s.bip(A['ama']+.25+i*.3,.12,.010,(500,420)[i%2]) for i in range(4)]
s.gurultu(400,2400,.006,(0,.6),(A['hepsi'],1),(A['hepsi']+.1,0),(E,0));[s.tik(Z[1]+.7+i*.28,.03,300,1500,90) for i in range(6)]
for k in('mavi','yelek','maske'): s.can(A[k],.018,1047,.6);s.supur(A[k]-.05,.18,.012,1500,7000)
pizz(Z[2],A['ilani'],.008);s.vur(A['sahte'],.22,75,.35);s.tik(A['sahte'],.06,400,2500,200)
q=A['ilani']
while q<Z[3]-.9: s.tik(q,.018,1800,6000,50);q+=.11
r=A['ilani']+.35*(Z[3]-A['ilani']);s.vur(r,.24,55,.6);s.bip(r,.5,.012,147)
s.supur(Z[3],A['dort']-Z[3],.022,80,600);arp(A['dort'],A['polis'],.011,(392,466,523,622,784),.09);s.can(A['dort'],.02,1319,1.);s.supur(A['dort'],.6,.014,2500,8000)
q=A['dort']
while q<A['polis']: s.tik(q,.035,250,1200,70);q+=.18
siren(A['polis'],A['sisme'],.009)
s.supur(A['sisme'],Z[5]-A['sisme'],.016,300,2200);arp(A['sisme'],Z[5],.011,(523,659,784,659,880,784),.13);[s.supur(A['sisme']+i*.5,.3,.014,800,4000) for i in range(4)]
[s.can(Z[5]+.12*(A['ama5']-Z[5])+i*.2*(A['ama5']-Z[5]),.018,q,.6) for i,q in enumerate((659,784,988,1319))]
s.vur(A['ama5'],.16,62,.5);pizz(A['ama5']+.2,A['plaka'],.010,(196,233,262,233),.26);s.can(A['ama5']+.47*(A['plaka']-A['ama5']),.022,1568,.8)
q=A['plaka']+.1
while q<Z[6]-.1: s.supur(q,.09,.016,1500,6000);q+=.14
siren(Z[6],A['alti'],.010);h=A['alti'];s.vur(h+.12,.26,62,.6);s.can(h+.12,.03,311,1.6);s.tik(h+.12,.09,600,4000,300);s.vur(h+.42,.2,80,.35)
for i in range(0,s.n-sr*2,sr*2): print(i//sr,*['%.0f'%(20*np.log10(np.sqrt((q[i:i+sr*2]**2).mean())+1e-6)) for q in(s.v*1.46,s.m)],end=' | ')
print();s.yaz('ses2.wav',3.3)
