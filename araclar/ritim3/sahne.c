// Ritim kizagi: SDF ile cizilen parcalar + katmanli sahne. gcc -O3 -march=native -ffast-math -fopenmp
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned char u8; typedef struct{float x,y,z;}v3;
#define W 1080
#define HH 1920
#define YH 620.f
#define FF 1250.f
#define CH 1.5f
#define ZV 2.55f
#define LX .47f
static inline v3 V(float x,float y,float z){return(v3){x,y,z};}
static inline v3 add(v3 a,v3 b){return V(a.x+b.x,a.y+b.y,a.z+b.z);} static inline v3 sub(v3 a,v3 b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline v3 mul(v3 a,float s){return V(a.x*s,a.y*s,a.z*s);} static inline v3 had(v3 a,v3 b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dot(v3 a,v3 b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline float len(v3 a){return sqrtf(dot(a,a));}
static inline v3 nrm(v3 a){return mul(a,1/(len(a)+1e-9f));}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;} static inline float mx(float a,float b){return a>b?a:b;} static inline float mn(float a,float b){return a<b?a:b;}
static inline float mixf(float a,float b,float t){return a+(b-a)*t;} static inline v3 mixv(v3 a,v3 b,float t){return add(mul(a,1-t),mul(b,t));}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline float smin(float a,float b,float k){float h=mx(k-fabsf(a-b),0)/k;return mn(a,b)-h*h*k*.25f;}
static inline unsigned hs(int x,int y,int z){unsigned h=x*374761393u+y*668265263u+z*2147483647u*3u;h=(h^(h>>13))*1274126177u;return h^(h>>16);}
static inline float h01(int x,int y,int z){return(hs(x,y,z)&0xffffff)/16777216.f;}
static float noi(v3 p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);float a=p.x-x,b=p.y-y,c=p.z-z;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);
 #define N(i,j,k) h01(x+i,y+j,z+k)
 return mixf(mixf(mixf(N(0,0,0),N(1,0,0),a),mixf(N(0,1,0),N(1,1,0),a),b),mixf(mixf(N(0,0,1),N(1,0,1),a),mixf(N(0,1,1),N(1,1,1),a),b),c);}
static float fbm(v3 p){return noi(p)*.55f+noi(mul(p,2.1f))*.28f+noi(mul(p,4.3f))*.17f;}
static float caps(v3 p,v3 a,v3 b,float r0,float r1){v3 pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-mixf(r0,r1,h);}
static float ell(v3 p,v3 r){float k0=len(V(p.x/r.x,p.y/r.y,p.z/r.z)),k1=len(V(p.x/r.x/r.x,p.y/r.y/r.y,p.z/r.z/r.z));return k0*(k0-1)/(k1+1e-6f);}
static float box(v3 p,v3 b,float r){v3 q=V(fabsf(p.x)-b.x+r,fabsf(p.y)-b.y+r,fabsf(p.z)-b.z+r);return len(V(mx(q.x,0),mx(q.y,0),mx(q.z,0)))+mn(mx(q.x,mx(q.y,q.z)),0)-r;}
static float torus(v3 p,float R,float r){float q=sqrtf(p.x*p.x+p.z*p.z)-R;return sqrtf(q*q+p.y*p.y)-r;}
static inline v3 rx(v3 p,float a){float c=cosf(a),s=sinf(a);return V(p.x,c*p.y-s*p.z,s*p.y+c*p.z);}
static inline v3 ry(v3 p,float a){float c=cosf(a),s=sinf(a);return V(c*p.x+s*p.z,p.y,-s*p.x+c*p.z);}
static inline v3 rz(v3 p,float a){float c=cosf(a),s=sinf(a);return V(c*p.x-s*p.y,s*p.x+c*p.y,p.z);}
// renkler (dogrusal)
static v3 LANE[2]={{.22f,.86f,.05f},{.52f,.12f,.98f}};
// ---- sahneler. mode: 0 kizak(+ayak golgesi) 1 sol ayak 2 sag ayak 10+ dunya parcalari
typedef struct{int mode;float ang;}Sc;
enum{M_DERI=1,M_KAUCUK,M_BAG,M_KURK,M_ORGU,M_TAHTA,M_METAL,M_ALTIN,M_SEKER,M_KIRMIZI,M_CAM,M_KAR,M_GOVDE,M_ISIK,M_DUVAR,M_CATI,M_KOMUR,M_HAVUC,M_KUTU,M_KURDELE,M_BALL,M_KRIS,M_BINA,M_YESIL,M_BOMBA,M_BOMR};
#define U(d,m) {float _d=(d);if(_d<D){D=_d;*mat=(m);}}
static float ayak(v3 p,float sx,float ang,int*mat){
 v3 q=V(p.x-sx*.40f,p.y-.31f,p.z-1.12f); float D=len(sub(q,V(-sx*.05f,.0f,.2f)))-.85f; if(D>.25f){*mat=0;return D;} D=1e9;
 v3 f=ry(q,-sx*.10f); f=rx(f,ang);
 // taban
 {v3 a=V(f.x,0,f.z);float h=cl((a.z+.08f)/.72f,0,1);float d2=sqrtf(a.x*a.x+(a.z+.08f-.72f*h)*(a.z+.08f-.72f*h))-mixf(.145f,.185f,h)+.02f;float dy=fabsf(f.y+.14f)-.05f+.02f+.008f*ss(.4f,.6f,fabsf(fmodf(f.z*14+20,1)-.5f)*2)*(f.y<-.14f);
  U(mn(mx(d2,dy),0)+len(V(mx(d2,0),mx(dy,0),0))-.02f,M_KAUCUK)}
 float ust=smin(ell(sub(f,V(0,.0f,.55f)),V(.175f,.145f,.25f)),caps(f,V(0,.10f,-.02f),V(0,.01f,.5f),.165f,.14f),.10f);
 v3 s1=V(-sx*.05f,.24f,-.2f); float saft=caps(q,V(0,.08f,-.03f),s1,.165f,.18f);
 ust=smin(ust,saft,.09f); ust=mx(ust,-(f.y+.13f)); 
 float dikis=.006f*(1-ss(.0f,.012f,fabsf(f.z-.56f-.35f*f.x*f.x*4))); 
 U(ust+dikis,(f.z>.56f+1.4f*f.x*f.x)?M_KAUCUK+100:M_DERI)
 for(int i=0;i<5;i++){float z=.08f+i*.085f,y=mixf(.262f,.152f,(z+.02f)/.52f)+.012f; float s=i&1?1:-1;
  v3 k=f;k.y+=k.x*k.x*3.2f; U(caps(k,V(-.105f*s,y,z-.02f),V(.105f*s,y,z+.045f),.019f,.019f)*.8f,M_BAG)
  U(len(V(fabsf(k.x)-.115f,k.y-y+.005f,k.z-z-.012f))-.020f,M_ALTIN)}
 for(int s=-1;s<=1;s+=2){v3 k=sub(f,V(s*.085f,.29f,.035f));k=rz(k,s*.35f);k=rx(k,-1.05f);k.x*=.72f;U(torus(k,.062f,.017f)*.75f,M_BAG) U(caps(f,V(s*.02f,.285f,.05f),V(s*.13f,.19f,.20f),.016f,.013f),M_BAG)}
 U(ell(sub(f,V(0,.29f,.045f)),V(.035f,.03f,.03f)),M_BAG)
 {v3 k=sub(q,add(s1,V(0,.0f,.0f)));k=rx(k,-.70f);float d=torus(k,.165f,.085f); if(d<.09f)d-=.035f*fbm(mul(q,38))+.012f*noi(mul(q,120)); U(d*.62f,M_KURK)}
 U(caps(q,add(s1,V(0,.05f,-.05f)),V(-sx*.12f,.20f,-.80f),.145f,.17f)-.006f*sinf((q.y-q.z)*95),M_ORGU)
 return D;}
static float kizak(v3 p,int*mat){float D=1e9; float cy=.33f,cz=2.02f,r=.21f;
 for(int i=-1;i<=1;i++){v3 q=V(p.x-i*.155f,p.y,p.z);float dx=fabsf(q.x)-.066f; float duz=mx(fabsf(q.y-.12f)-.02f,mx(q.z-cz,-q.z)); 
  float a=sqrtf((q.y-cy)*(q.y-cy)+(q.z-cz)*(q.z-cz)); float yay=mx(fabsf(a-r)-.02f,-(q.z-cz)); yay=mx(yay,(q.y-cy)*.9f+(-(q.z-cz))*.45f-.14f);
  float d=mn(duz,yay); U(mx(d,dx)-.012f,M_TAHTA)}
 for(int s=-1;s<=1;s+=2)U(caps(V(p.x-s*.40f,p.y-.10f,0),V(0,0,0),V(0,.0001f,0),.032f,.032f)+mx(p.z-2.0f,0),M_METAL)
 U(caps(p,V(-.52f,.17f,1.80f),V(.52f,.17f,1.80f),.036f,.036f),M_SEKER)
 U(caps(p,V(-.44f,.15f,1.0f),V(.44f,.15f,1.0f),.03f,.03f),M_TAHTA)
 for(int i=-1;i<=1;i+=2){U(len(sub(p,V(i*.16f,.47f,1.99f)))-.075f,M_ISIK+1000*6)} U(box(sub(p,V(0,.47f,2.02f)),V(.32f,.10f,.05f),.04f),M_METAL)
 return D;}
static float dunya(v3 p,int m,int*mat){float D=1e9; float yer=1e9;
 #define KR(px,pz,h,r,eg,v) {v3 q=rz(sub(p,V(px,0,pz)),eg);float hx=mx(fabsf(q.x)*.866f+fabsf(q.z)*.5f,fabsf(q.z));U(mx(hx-(r)*cl(((h)-q.y)/((h)*.34f),0,1),-q.y-.3f)*.62f,M_KRIS+1000*(v))}
 if(m==10){KR(0,0,2.9f,.42f,.04f,5) KR(-.55f,-.1f,1.7f,.28f,-.28f,6) KR(.55f,-.1f,2.0f,.30f,.25f,5) KR(.2f,-.4f,1.0f,.2f,.1f,6) KR(-.25f,-.45f,.8f,.18f,-.2f,5)}
 else if(m==11){U(box(sub(p,V(0,1.45f,0)),V(.78f,1.6f,.5f),.03f),M_BINA) U(box(sub(p,V(0,3.08f,0)),V(.84f,.05f,.56f),.03f),M_ISIK+6000) U(caps(p,V(.3f,3.0f,0),V(.3f,3.28f,0),.02f,.012f),M_KOMUR)}
 else if(m==12){U(box(sub(p,V(-.35f,1.15f,0)),V(.46f,1.3f,.45f),.03f),M_BINA+1000) U(box(sub(p,V(.5f,.8f,-.1f)),V(.40f,.9f,.45f),.03f),M_BINA+2000) U(box(sub(p,V(-.35f,2.48f,0)),V(.5f,.04f,.5f),.03f),M_ISIK+5000) U(box(sub(p,V(.5f,1.73f,-.1f)),V(.44f,.04f,.5f),.03f),M_ISIK+3000)}
 else if(m==13){U(ell(sub(p,V(0,.55f,0)),V(.30f,.52f,.26f)),M_YESIL) U(ell(sub(p,V(0,1.38f,0)),V(.50f,.42f,.40f)),M_YESIL)
  for(int k=-1;k<=1;k+=2){U(ell(rz(sub(p,V(k*.19f,1.40f,-.33f)),k*-.35f),V(.12f,.17f,.08f)),M_KOMUR) U(caps(p,V(k*.15f,1.7f,0),V(k*.30f,2.08f,0),.022f,.018f),M_YESIL) U(len(sub(p,V(k*.30f,2.12f,0)))-.075f,M_ISIK+2000) U(caps(p,V(k*.24f,.80f,0),V(k*.66f,1.22f,-.05f),.07f,.06f),M_YESIL) U(caps(p,V(k*.13f,.2f,0),V(k*.15f,0,-.05f),.09f,.1f),M_YESIL)}}
 else if(m==14){U(ell(sub(p,V(0,1.25f,0)),V(1.30f,.26f,1.0f)),M_METAL) U(ell(sub(p,V(0,1.45f,0)),V(.62f,.55f,.55f)),M_KRIS+6000) for(int k=0;k<9;k++){float x=-1.0f+k*.25f;U(len(sub(p,V(x,1.17f,-1.0f*sqrtf(mx(1-x*x/1.69f,0))*.97f)))-.065f,M_ISIK+1000*(k%2?2:6))} U(mx(sqrtf(p.x*p.x+p.z*p.z)-.10f,fabsf(p.y-.55f)-.6f),M_KOMUR)}
 else if(m==15){KR(-.4f,0,.95f,.24f,-.25f,6) KR(.1f,0,1.2f,.28f,.05f,5) KR(.55f,-.1f,.75f,.2f,.3f,6)}
 else if(m==16){for(int k=-1;k<=1;k+=2){U(box(sub(p,V(k*1.42f,1.35f,0)),V(.13f,1.45f,.13f),.03f),M_KOMUR) U(caps(p,V(k*1.42f,.1f,-.14f),V(k*1.42f,2.7f,-.14f),.045f,.045f),M_ISIK+1000*(k<0?3:5))}
  U(box(sub(p,V(0,2.78f,0)),V(1.56f,.15f,.13f),.03f),M_KOMUR) U(caps(p,V(-1.42f,2.90f,-.14f),V(1.42f,2.90f,-.14f),.045f,.045f),M_ISIK+6000) U(caps(p,V(-1.42f,2.66f,-.14f),V(1.42f,2.66f,-.14f),.045f,.045f),M_ISIK+6000)}
 else if(m==20){U(len(p)-.185f,M_BOMBA) static const float g=.618f;for(int a=0;a<3;a++)for(int i=-1;i<=1;i+=2)for(int j=-1;j<=1;j+=2){v3 d=a==0?V(0,i,j*g):a==1?V(i,j*g,0):V(j*g,0,i);d=nrm(d);U(caps(p,mul(d,.16f),mul(d,.27f),.05f,.008f),M_BOMR)}}
 else if(m==17||m==18){ // top
  U(len(p)-.25f,M_BALL+1000*(m-17))}
 else if(m==19){U(caps(p,V(-.5f,0,0),V(.5f,0,0),.055f,.055f),M_SEKER)}
 return D;}
static float harita(v3 p,Sc s,int*m){ if(s.mode==1||s.mode==2)return ayak(p,s.mode==1?-1:1,s.ang,m);
 if(s.mode==0){int a,b;float d=kizak(p,m);float e=mn(ayak(p,-1,.24f,&a),ayak(p,1,.24f,&b));if(e<d){*m=-1;return e;}return d;} return dunya(p,s.mode,m);}
static int isle(v3 o,v3 d,float t0,float t1,Sc s,float*T,int*m){float t=t0;for(int i=0;i<170;i++){float h=harita(add(o,mul(d,t)),s,m);if(h<.0007f*(1+t)){*T=t;return 1;}t+=h*.85f;if(t>t1)return 0;}return 0;}
static v3 gece(v3 r){float u=r.y;v3 c=mixv(V(.05f,.09f,.20f),V(.012f,.02f,.09f),cl(u,0,1));if(u<0)c=mixv(V(.05f,.09f,.20f),V(.10f,.14f,.26f),cl(-u*2,0,1));c=add(c,mul(V(.08f,.75f,.45f),.55f*expf(-powf((u-.35f-.1f*r.x)*5,2))));
 c=add(c,mul(V(1.4f,1.5f,1.7f),powf(mx(dot(r,nrm(V(-.5f,.75f,.35f))),0),220)*4)); c=add(c,mul(LANE[r.x>0],.55f*ss(.35f,.95f,fabsf(r.x))));return c;}
static v3 renk(v3 p,v3 d,int M,Sc s){int m;float e=.0014f; v3 n=nrm(V(harita(add(p,V(e,0,0)),s,&m)-harita(add(p,V(-e,0,0)),s,&m),harita(add(p,V(0,e,0)),s,&m)-harita(add(p,V(0,-e,0)),s,&m),harita(add(p,V(0,0,e)),s,&m)-harita(add(p,V(0,0,-e)),s,&m)));
 int var=M/1000;int k=M%1000;int burun=0;if(k>=100){burun=1;k-=100;}
 float sx=s.mode==1?-1:1;v3 LC=LANE[s.mode==2||s.mode==18];
 v3 a=V(.5f,.5f,.5f);float par=20,sp=.2f,ref=0;v3 em=V(0,0,0);float sar=0;
 static v3 IS[7]={{1,1,1},{1,.12f,.08f},{1,.62f,.16f},{.2f,1,.15f},{.15f,.45f,1},{.65f,.15f,1},{.10f,.80f,1}};
 switch(k){
  case M_DERI:{a=mul(LC,.75f);a=mul(a,.8f+.35f*fbm(mul(p,26)));sp=.35f;par=28;ref=.10f;}break;
  case M_KAUCUK:a=burun?V(.80f,.78f,.72f):V(.75f,.70f,.60f);sp=.4f;par=40;ref=.05f;break;
  case M_BAG:a=V(.92f,.88f,.78f);a=mul(a,.75f+.25f*sinf((p.x+p.z)*420));break;
  case M_KURK:a=mixv(mul(LC,.55f),V(.08f,.08f,.14f),.25f);a=mul(a,.62f+.5f*fbm(mul(p,45)));sar=.5f;sp=0;break;
  case M_ORGU:{float t=fmodf((p.y-p.z)*4.2f+20,1);a=t<.5f?V(.06f,.06f,.12f):V(.92f,.90f,.86f);a=mul(a,.72f+.28f*fabsf(sinf(p.x*70+sinf((p.y-p.z)*95)*1.2f)));sar=.25f;sp=.03f;}break;
  case M_TAHTA:{float g=fbm(V(p.x*34,p.y*30,p.z*2.6f));a=mixv(V(.05f,.06f,.13f),V(.12f,.14f,.26f),g);sp=.5f;par=50;ref=.08f;}break;
  case M_METAL:a=V(.30f,.34f,.48f);sp=1;par=90;ref=.35f;break;
  case M_ALTIN:a=V(.95f,.58f,.14f);sp=1.4f;par=70;ref=.65f;break;
  case M_SEKER:{float x=s.mode==16?p.y*3.2f+atan2f(p.z,p.x)*.16f:p.x*(s.mode==19?7:5.5f)+atan2f(p.z,p.y)*.16f;a=fmodf(x+50,1)<.5f?V(.95f,.62f,.03f):V(.04f,.04f,.06f);sp=.8f;par=70;ref=.12f;}break;
  case M_KIRMIZI:a=V(.78f,.03f,.05f);sp=.5f;par=30;ref=.06f;break;
  case M_CAM:{a=mul(V(.02f,.16f,.10f),.6f+.9f*fbm(mul(p,14)));float kar=ss(.36f,.62f,n.y+.6f*(fbm(mul(p,6))-.5f));if(s.mode==16)kar*=.35f;a=mixv(a,V(.80f,.88f,1.0f),kar);sp=.05f;}break;
  case M_KAR:a=V(.80f,.88f,1.0f);sar=.3f;sp=.08f;break;
  case M_GOVDE:a=V(.14f,.07f,.04f);break;
  case M_ISIK:a=IS[var];em=mul(IS[var],1.5f);sp=1;par=50;break;
  case M_DUVAR:a=mul(V(.42f,.20f,.09f),.7f+.5f*fbm(V(p.x*4,p.y*30,p.z*4)));break;
  case M_CATI:a=V(.20f,.08f,.05f);break; case M_KOMUR:a=V(.02f,.02f,.025f);sp=.6f;break; case M_HAVUC:a=V(.95f,.32f,.03f);break;
  case M_KUTU:{v3 c[3]={{.72f,.04f,.08f},{.05f,.38f,.62f},{.88f,.60f,.12f}};a=c[var];sp=.5f;par=40;}break;
  case M_KURDELE:{v3 c[3]={{.95f,.75f,.25f},{.95f,.95f,.95f},{.75f,.04f,.12f}};a=c[var];sp=.7f;par=40;}break;
  case M_KRIS:a=mul(IS[var],.55f);em=mul(IS[var],.28f+.25f*cl(p.y*.3f,0,1));sp=1.5f;par=90;ref=.28f;break;
  case M_BINA:{a=V(.035f,.04f,.10f);float wx=p.x*7.3f+50,wy=p.y*6.2f+50;int ix=wx,iy=wy;float fx=wx-ix,fy=wy-iy;if(fabsf(n.z)>.6f&&fx>.22f&&fx<.78f&&fy>.28f&&fy<.76f){float h=h01(ix,iy,var+3);if(h>.38f)em=mul(h>.72f?V(1,.62f,.25f):IS[h>.55f?6:5],.55f+.5f*h);}sp=.5f;par=40;ref=.10f;}break;
  case M_YESIL:a=V(.20f,.85f,.25f);em=V(.02f,.10f,.03f);sp=.7f;par=40;ref=.06f;break;
  case M_BOMBA:{a=V(.05f,.015f,.02f);float u=fabsf(p.x+p.y),w=fabsf(p.x-p.y);if(p.z<0&&mn(u,w)<.040f&&mx(u,w)<.17f){a=V(1,1,1);em=V(.9f,.9f,.9f);}else em=V(.42f,.01f,.01f);sp=1.2f;par=70;ref=.12f;}break;
  case M_BOMR:a=V(.95f,.05f,.03f);em=V(.75f,.03f,.02f);sp=1;par=50;break;
  case M_BALL:{a=mul(LC,1.0f);float b=fabsf(p.y);if(b<.055f){a=V(.95f,.93f,.88f);if(fabsf(b-.045f)<.008f)a=V(.95f,.6f,.15f);float an=atan2f(p.z,p.x)*5/3.14159f;an=fabsf(an-floorf(an)-.5f);if(an*.1f+b*.8f<.026f)a=mul(LC,.9f);}sp=1.6f;par=140;ref=.30f;em=mul(LC,.22f);}break;}
 v3 L=nrm(V(-.55f,.85f,-.25f)); if(s.mode<3)L=nrm(V(-.42f,.80f,.42f)); v3 vw=mul(d,-1);
 float sh=1;{float t=.012f;for(int i=0;i<26;i++){int mm;float h=harita(add(p,add(mul(n,.006f),mul(L,t))),s,&mm);if(h<.0008f){sh=0;break;}sh=mn(sh,10*h/t);t+=cl(h,.01f,.12f);if(t>1.2f)break;}sh=cl(sh,0,1);}
 float ao=0,w=1;for(int i=1;i<=5;i++){int mm;float r=.022f*i*(s.mode<3?1:1.6f);ao+=w*(r-harita(add(p,mul(n,r)),s,&mm));w*=.72f;}ao=cl(1-ao*(s.mode<3?5.f:3.2f),.12f,1);
 float df=mx(dot(n,L),0);df=mixf(df,cl(dot(n,L)*.5f+.5f,0,1),sar)*mixf(sh,1,sar*.5f);
 v3 I=mul(V(1.10f,1.16f,1.30f),df*1.05f);
 I=add(I,mul(V(.20f,.30f,.52f),ao*(.65f+.5f*n.y))); I=add(I,mul(V(1.0f,.62f,.30f),ao*.42f*mx(-n.z*.75f+n.y*.3f+.1f,0)));
 v3 yan=s.mode<3?LANE[p.x>0]:V(.5f,.35f,.3f); I=add(I,mul(yan,ao*.7f*mx(fabsf(n.x)*.8f-n.y*.2f,0)));
 v3 c=had(a,I); v3 hf=nrm(add(L,vw)); c=add(c,mul(k==M_ALTIN?a:V(1,1,1),sp*sh*powf(mx(dot(n,hf),0),par)));
 float fr=powf(1-mx(dot(n,vw),0),4); if(ref>0){v3 r=sub(d,mul(n,2*dot(d,n)));v3 g=mul(gece(r),1.6f);if(k==M_ALTIN)g=had(add(g,V(.25f,.2f,.16f)),a);c=add(c,mul(g,(ref+(1-ref)*fr*.6f)*mixf(.4f,1,ao)));}
 c=add(c,mul(V(.35f,.55f,.8f),fr*.35f*ao)); return add(c,em);}
static inline float tm(float x){x=mx(x,0);x=x*(2.2f*x+.12f)/(x*(2.05f*x+.72f)+.14f);return powf(cl(x,0,1),1/1.12f);}
typedef struct{int w,h;u8*p;}Im; typedef struct{int n;Im l[10];float mw,mh,by;}Sp; // premult RGBA
static void mip(Sp*s){s->n=1;while(s->n<10&&s->l[s->n-1].w>2&&s->l[s->n-1].h>2){Im a=s->l[s->n-1],b={a.w/2,a.h/2,0};b.p=malloc(b.w*b.h*4);for(int y=0;y<b.h;y++)for(int x=0;x<b.w;x++)for(int c=0;c<4;c++)b.p[(y*b.w+x)*4+c]=(a.p[(2*y*a.w+2*x)*4+c]+a.p[(2*y*a.w+2*x+1)*4+c]+a.p[((2*y+1)*a.w+2*x)*4+c]+a.p[((2*y+1)*a.w+2*x+1)*4+c]+2)/4;s->l[s->n++]=b;}}
// persp: ekran penceresi; degilse dik izdusum (metre penceresi)
static Sp ciz(Sc s,int persp,int x0,int y0,int w,int h,float mw,float mh,float by,int aa){Sp S={0};S.mw=mw;S.mh=mh;S.by=by;Im im={w,h,malloc(w*h*4)};
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){v3 c=V(0,0,0);float al=0;for(int j=0;j<aa;j++)for(int i=0;i<aa;i++){float px=x+(i+.5f)/aa,py=y+(j+.5f)/aa;v3 o,d;float t0,t1;
   if(persp){o=V(0,CH,0);d=nrm(V((x0+px-540)/FF,-(y0+py-YH)/FF,1));t0=.45f;t1=3.4f;}
   else{float eg=(s.mode>=17)?.45f:.16f;d=nrm(V(0,-eg,1));v3 up=nrm(V(0,1,eg));v3 mrk=V((px/w-.5f)*mw,0,0);float v=by+(1-py/h)*mh;o=add(add(mrk,mul(up,v)),mul(d,-6));t0=0;t1=12;}
   float T;int m;if(isle(o,d,t0,t1,s,&T,&m)&&m>0){v3 q=renk(add(o,mul(d,T)),d,m,s);float yo=persp?1:ss(by,by+.13f,o.y+d.y*T);if(s.mode>=17)yo=1;c=add(c,mul(V(tm(q.x),tm(q.y),tm(q.z)),yo));al+=yo;}}
  float k=255.f/(aa*aa);u8*o=im.p+(y*w+x)*4;o[0]=c.x*k+.5f;o[1]=c.y*k+.5f;o[2]=c.z*k+.5f;o[3]=al*k+.5f;}
 S.l[0]=im;mip(&S);return S;}
static Sp sakla(const char*ad,Sc s,int persp,int x0,int y0,int w,int h,float mw,float mh,float by,int aa){char f[99];sprintf(f,"onb/%s.raw",ad);FILE*g=fopen(f,"rb");
 if(g){Sp S={0};S.mw=mw;S.mh=mh;S.by=by;S.l[0]=(Im){w,h,malloc(w*h*4)};if(fread(S.l[0].p,4,w*h,g)==(size_t)w*h){fclose(g);mip(&S);return S;}fclose(g);}
 Sp S=ciz(s,persp,x0,y0,w,h,mw,mh,by,aa);g=fopen(f,"wb");fwrite(S.l[0].p,4,w*h,g);fclose(g);fprintf(stderr,"%s ",ad);return S;}
// ---- kare
static u8 K[HH][W][3]; static float PAR[HH/4][W/4][3];
static void bas(Sp*s,float cx,float cy,float gw,float gh,float al,v3 sis,float sk,float don){ // merkez, ekran boyu
 if(gw<1||gh<1||al<=0)return; int L=0;float o=s->l[0].w/gw;while(o>1.6f&&L<s->n-1){o/=2;L++;}Im m=s->l[L];float c=cosf(don),d=sinf(don);float ex=(fabsf(gw*c)+fabsf(gh*d))/2+1,ey=(fabsf(gw*d)+fabsf(gh*c))/2+1;
 int x0=mx(0,cx-ex),x1=mn(W-1,cx+ex),y0=mx(0,cy-ey),y1=mn(HH-1,cy+ey);int A=al*256,F=sk*256;int s0=sis.x*255,s1=sis.y*255,s2=sis.z*255;
 #pragma omp parallel for schedule(static) if((y1-y0)*(x1-x0)>20000)
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float dx=x+.5f-cx,dy=y+.5f-cy;float u=((dx*c+dy*d)/gw+.5f)*m.w-.5f,v=((-dx*d+dy*c)/gh+.5f)*m.h-.5f;if(u<0||v<0||u>=m.w-1||v>=m.h-1)continue;int iu=u,iv=v;int fu=(u-iu)*256,fv=(v-iv)*256;u8*p=m.p+(iv*m.w+iu)*4,*q=p+m.w*4;
  int r[4];for(int k=0;k<4;k++)r[k]=((p[k]*(256-fu)+p[k+4]*fu)*(256-fv)+(q[k]*(256-fu)+q[k+4]*fu)*fv)>>16;if(!r[3])continue;
  if(F){r[0]+=((s0*r[3]/255-r[0])*F)>>8;r[1]+=((s1*r[3]/255-r[1])*F)>>8;r[2]+=((s2*r[3]/255-r[2])*F)>>8;}
  u8*o=K[y][x];int ia=255*256-r[3]*A;for(int k=0;k<3;k++){int z=(r[k]*A*255/255+o[k]*(ia/255))>>8;o[k]=z>255?255:z;}}}
static void isi(float cx,float cy,float r,v3 c,float g){if(r<.6f)r=.6f;int x0=mx(0,cx-r*3),x1=mn(W-1,cx+r*3),y0=mx(0,cy-r*3),y1=mn(HH-1,cy+r*3);float ir=1/(r*r);
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float q=((x-cx)*(x-cx)+(y-cy)*(y-cy))*ir;if(q>9)continue;float a=g*255*(expf(-q*1.2f)*(1-q/9));u8*o=K[y][x];int A=o[0]+a*c.x,B=o[1]+a*c.y,C=o[2]+a*c.z;o[0]=A>255?255:A;o[1]=B>255?255:B;o[2]=C>255?255:C;}}
static void halka(float cx,float cy,float r,float kal,float bas_,v3 c,float g){int x0=mx(0,cx-r-kal*3),x1=mn(W-1,cx+r+kal*3),y0=mx(0,cy-(r+kal*3)*bas_),y1=mn(HH-1,cy+(r+kal*3)*bas_);for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float d=sqrtf((x-cx)*(x-cx)+(y-cy)*(y-cy)/bas_/bas_)-r;float a=g*255*expf(-d*d/kal/kal);if(a<1)continue;u8*o=K[y][x];o[0]=mn(255,o[0]+a*c.x);o[1]=mn(255,o[1]+a*c.y);o[2]=mn(255,o[2]+a*c.z);}}
static float NT[512][512],NT2[512][512];
static inline float nt(float T[512][512],float x,float y){int i=floorf(x),j=floorf(y);float a=x-i,b=y-j;i&=511;j&=511;int k=(i+1)&511,l=(j+1)&511;return mixf(mixf(T[j][i],T[j][k],a),mixf(T[l][i],T[l][k],a),b);}
static float B1,B2,N1,SONB,SURE; static int NN; static float nb[200],nz[200];static int nm[200];
static float KRR(void){return logf(B2/B1)/SONB;} static float TT(float b){float r=KRR();return 60/B1*(1-expf(-r*b))/r;} static float vurus(float t){float r=KRR(),ts=TT(SONB);if(t>ts)return SONB+(t-ts)*B2/60;return -logf(1-t*r*B1/60)/r;}
static Sp yazi(const char*ad){char f[99];sprintf(f,"yazi/%s.raw",ad);FILE*g=fopen(f,"rb");Sp s={0};if(!g){fprintf(stderr,"yok %s\n",f);exit(1);}int wh[2];fread(wh,4,2,g);s.l[0]=(Im){wh[0],wh[1],malloc(wh[0]*wh[1]*4)};fread(s.l[0].p,4,wh[0]*wh[1],g);fclose(g);mip(&s);s.mw=wh[0];s.mh=wh[1];return s;}
static float zipla(float t){return t<0?0:t<.10f?mixf(.4f,1.18f,t/.1f):t<.2f?mixf(1.18f,1,(t-.1f)/.1f):1;}
int main(int c,char**v){FILE*g=fopen("nota.txt","r");fscanf(g,"%f %f %f %f %f %d",&SURE,&B1,&B2,&N1,&SONB,&NN);for(int i=0;i<NN;i++)fscanf(g,"%f %f %d",nb+i,nz+i,nm+i);fclose(g);
 #define POZ 9
 Sp ay[2][POZ],kz; float ea[POZ]; int ax=60,ay0=1000,aw=960,ah=950;
 for(int i=0;i<POZ;i++){ea[i]=mixf(.26f,-.07f,i/(POZ-1.f));for(int s=0;s<2;s++){char a[20];sprintf(a,"ayak%d_%d",s,i);ay[s][i]=sakla(a,(Sc){1+s,ea[i]},1,s?540:0,ay0,540,ah,0,0,0,2);}}
 kz=sakla("kizak",(Sc){0,0},1,ax,ay0,aw,ah,0,0,0,2);
 Sp ag[3];ag[0]=sakla("agac0",(Sc){10,0},0,0,0,520,740,2.45f,3.49f,-.12f,2);ag[1]=sakla("agac1",(Sc){11,0},0,0,0,520,740,2.45f,3.49f,-.12f,2);ag[2]=sakla("agac2",(Sc){12,0},0,0,0,520,740,2.45f,3.49f,-.12f,2);
 Sp ka=sakla("kardan",(Sc){13,0},0,0,0,440,640,1.75f,2.55f,-.1f,2),kl=sakla("kulube",(Sc){14,0},0,0,0,640,600,2.9f,2.72f,-.25f,2),he=sakla("hediye",(Sc){15,0},0,0,0,480,320,2.0f,1.333f,-.12f,2),tk=sakla("tak",(Sc){16,0},0,0,0,1300,1240,3.4f,3.243f,-.1f,2);
 Sp tp[2];tp[0]=sakla("top0",(Sc){17,0},0,0,0,320,370,.56f,.6475f,-.27f,3);tp[1]=sakla("top1",(Sc){18,0},0,0,0,320,370,.56f,.6475f,-.27f,3);Sp bm=sakla("bomba",(Sc){20,0},0,0,0,320,370,.62f,.717f,-.30f,3);Sp cb=sakla("cubuk",(Sc){19,0},0,0,0,720,90,1.12f,.14f,-.07f,3);
 fprintf(stderr,"parcalar hazir\n");
 Sp rk[10];for(int i=0;i<10;i++){char a[9];sprintf(a,"r%d",i);rk[i]=yazi(a);} Sp Yb=yazi("basla"),Ysol=yazi("sol"),Ysag=yazi("sag"),Yko=yazi("kombo"),Yhz=yazi("hizlan"),Ys[4]={yazi("s0"),yazi("s1"),yazi("s2"),yazi("s3")},Yson=yazi("son"),Yson2=yazi("son2"),Yil=yazi("yil"),Ybm=yazi("bom");
 for(int y=0;y<512;y++)for(int x=0;x<512;x++){float s=0,a=.5f;for(int o=0;o<5;o++){int P=8<<o;float X=x*P/512.f,Y=y*P/512.f;int i=X,j=Y;float u=X-i,w=Y-j;u=u*u*(3-2*u);w=w*w*(3-2*w);
   #define H(i,j) h01((i)%P,(j)%P,o+7)
   s+=a*mixf(mixf(H(i,j),H(i+1,j),u),mixf(H(i,j+1),H(i+1,j+1),u),w);a*=.5f;}NT[y][x]=s;NT2[y][x]=h01(x,y,99);}
 int f0=c>1?atoi(v[1]):0,f1=c>2?atoi(v[2]):(int)(SURE*30),ad=c>3?atoi(v[3]):1;
 const float D=3.0f; // vurus basina metre
 for(int fr=f0;fr<f1;fr+=ad){float t=fr/30.f,b=vurus(t),yol=b*D; float son=ss(0,1.2f,t-TT(SONB)-.15f);
  float eg=.0085f*sinf(b*.13f+.4f)+.004f*sinf(b*.31f); // viraj
  int sv=-1,say=0;for(int i=0;i<NN;i++)if(nz[i]<=t&&(nm[i]&3)){sv=i;say++;} float dt=sv>=0?t-nz[sv]:9; float sars=dt<.18f?(1-dt/.18f)*3.5f*sinf(dt*90):0;
  float oy=1.6f*sinf(b*3.1416f)+sars; float fl=expf(-dt*9); float bv=b-floorf(b); float nab=expf(-bv*3.5f);
  #define CX(Z) (eg*((Z)-ZV)*mx((Z)-ZV,0))
  #define EX(X,Z) (540+FF*((X)+CX(Z))/(Z))
  #define EY(Y,Z) (YH+oy+FF*(CH-(Y))/(Z))
  int yh=YH+oy; float kay=eg*3000*0+b*1.2f;
  #pragma omp parallel for schedule(dynamic,16)
  for(int y=0;y<HH;y++){ if(y<=yh+3){float q=y/(YH);v3 base=mixv(V(.008f,.010f,.06f),V(.06f,.20f,.38f),powf(cl(q,0,1),1.7f));
     for(int x=0;x<W;x++){v3 k=base;float X=x+eg*9000; // kuzey isigi
       float u=X*.0021f+.0f;float w=nt(NT,u*42+t*2.2f,3+t*.9f)-.48f;float yc=.42f+w*.62f+.05f*sinf(u*5+t*.4f);float dd=(yc-q);float a=dd>0?expf(-dd*4.2f):expf(dd*34);a*=.45f+1.0f*nt(NT,X*.23f+t*7,40)*nt(NT,u*60-t*3,90)*2;a*=.62f+.12f*nab;
       v3 ac=mixv(V(.05f,.85f,.75f),V(.50f,.12f,.95f),cl(dd*2.6f,0,1));k=add(k,mul(ac,a*.62f));
       float h=h01(x/2,y/2,5);if(h>.9988f){float z=.5f+.5f*sinf(t*3+h*90000);k=add(k,mul(V(.9f,.95f,1),(.35f+.65f*z)*(1-q*.8f)));}
       float mxx=x-205,my=y-255,mr=sqrtf(mxx*mxx+my*my);if(mr<62){float s=ss(62,59.5f,mr);float l=.80f+.22f*nt(NT,mxx*.9f+200,my*.9f+200)-.12f*mr/62;float bn=.5f+.5f*sinf(my*.16f+nt(NT,mxx*.3f+9,my*.3f)*5);k=mixv(k,mul(mixv(V(1.0f,.45f,.62f),V(.60f,.25f,.85f),bn),l*(1-.5f*ss(-20,60,mxx+my))),s);}else k=add(k,mul(V(.85f,.35f,.75f),.30f*expf(-(mr-62)/70)));{float rxx=mxx*.94f+my*.34f,ryy=(-mxx*.34f+my*.94f)/.26f,rr=sqrtf(rxx*rxx+ryy*ryy);if(rr>84&&rr<128&&!(mr<62&&ryy<0))k=add(k,mul(V(.95f,.75f,.95f),.55f*(.6f+.4f*sinf(rr*.9f))*ss(84,88,rr)*ss(128,122,rr)));}
       float d1=.845f-.12f*nt(NT,X*.13f+30,11)-.05f*nt(NT,X*.6f,60);if(q>d1){float s=ss(d1,d1+.004f,q);v3 mc=mixv(V(.05f,.08f,.24f),V(.10f,.20f,.40f),cl((q-d1)*7,0,1));float kr=nt(NT,X*.5f+q*120,q*300);if(q<d1+.05f)mc=add(mc,mul(V(.05f,.22f,.30f),ss(.42f,.6f,kr)*(1-(q-d1)/.05f)));k=mixv(k,mc,s);}
       float d2=.965f-.05f*nt(NT,X*.4f+200,33)-.018f*fabsf(nt(NT,X*3.1f,70)-.5f)*4;if(q>d2)k=mixv(k,V(.025f,.04f,.13f),ss(d2,d2+.004f,q));
       u8*o=K[y][x];o[0]=cl(k.x,0,1)*255;o[1]=cl(k.y,0,1)*255;o[2]=cl(k.z,0,1)*255;}
   } if(y>yh){float Z=FF*CH/(y-YH-oy+.01f);if(Z<0||Z>400)Z=400;float sis=1-expf(-mx(Z-4,0)*.028f);float mZ=Z+yol;float ayr=cl(14/Z,0,1);
     for(int x=0;x<W;x++){float X=(x-540)*Z/FF-CX(Z);float aX=fabsf(X);v3 k; float n1=nt(NT,X*22+200,mZ*22),n2=nt(NT,X*70,mZ*70);
      float yn=nt(NT,X*22+206,mZ*22+5);
      // kar
      float l=.70f+(.30f*(n1-.5f)+.9f*(n1-yn)+.18f*(n2-.5f))*ayr;k=V(.07f*l,.08f*l,.24f*l);{float gx=fabsf(fmodf(X+4000.5f,1)-.5f),gz=fabsf(fmodf(mZ,1)-.5f);float wd=.018f+.0011f*Z;float gr=mx(ss(wd*1.6f,wd*.4f,gx),ss(wd*2.6f,wd*.6f,gz));k=add(k,mul(V(.08f,.55f,.85f),gr*.75f*expf(-Z*.035f)*(.7f+.5f*nab)));} k=add(k,mul(LANE[X>0],.34f*expf(-(aX-1.1f)*1.5f)*(.8f+.5f*nab)));
      if(ayr>.6f){float sp=NT2[(int)(mZ*60)&511][(int)(X*60+30000)&511];if(sp>.9975f)k=add(k,V(.5f,.5f,.5f));}
      float ke=1.06f; if(aX<ke+.22f){float r=(aX-ke)/.22f; if(r>0){float s=.72f+.5f*(1-fabsf(r*2-.7f))+.2f*(n2-.5f);v3 q=V(.16f*s,.20f*s,.42f*s);k=mixv(q,k,ss(.7f,1,r));k=add(k,mul(LANE[X>0],.25f*(1-r)));}
       else{int s=X>0;v3 lc=LANE[s];float lx=aX-LX;float buz=.5f+.5f*nt(NT,X*9+60,mZ*4);float cizik=ss(.60f,.68f,nt(NT,X*120,mZ*5))*ayr;
        k=mul(lc,.16f+.13f*buz+.10f*cizik);k=add(k,V(.012f,.02f,.06f)); // gok yansimasi
        k=add(k,mul(V(.1f,.5f,.7f),.16f*ss(3,30,Z)));
        float se=expf(-lx*lx*26);k=add(k,mul(lc,.20f*se*(.7f+.6f*nab)));
        float cz=fmodf(mZ,D)/D; float ok=fabsf(lx)*.9f; float cv=fmodf(mZ/1.5f+ok*1.1f,1);if(fabsf(lx)<.17f&&cv<.16f)k=add(k,mul(lc,.42f)); (void)cz;
        float kn=ss(.028f,.012f,fabsf(aX-.075f))+ss(.030f,.012f,fabsf(aX-1.0f));k=add(k,mul(add(mul(lc,.7f),V(.45f,.45f,.45f)),kn*(.75f+.4f*nab)));
        if(aX<.03f&&fmodf(mZ,1.5f)<.62f)k=V(.92f,.96f,1);
        // vurus cizgisi
        float vz=fabsf(Z-ZV);k=add(k,mul(V(.9f,.95f,1),.55f*expf(-vz*vz*900)));
        if(sv>=0&&(nm[sv]&(s?2:1))){float hz=Z-ZV;k=add(k,mul(lc,1.1f*fl*expf(-(lx*lx*5+hz*hz*1.0f))));}
       }}
      k=mixv(k,V(.05f,.15f,.32f),sis);
      u8*o=K[y][x];o[0]=cl(k.x,0,1)*255;o[1]=cl(k.y,0,1)*255;o[2]=cl(k.z,0,1)*255;}}}
  v3 SIS=V(.05f,.15f,.32f);
  // uzaktan yakina: nesneler
  int ilk=(int)ceilf(yol+46),snn=(int)floorf(yol+.6f); int ni=NN-1;while(ni>=0&&nb[ni]*D+ZV>yol+46)ni--;
  for(int s=ilk*2;s>=snn*2;s--){float wz=s*.5f,Z=wz-yol; 
   #define GECER(Z0) (Z>(Z0))
   while(ni>=0&&nb[ni]*D+ZV>=wz){float z=nb[ni]*D+ZV-yol;if((nz[ni]>t||nm[ni]>3)&&z>1.2f){float q=1-expf(-mx(z-6,0)*.02f);float al=cl((46-z)/6,0,1);float Y=.27f+.03f*sinf(b*6.28f+ni);
      int vurl=nz[ni]<=t;for(int L=0;L<2;L++)if(nm[ni]&(4<<L)){float x=EX(L?LX:-LX,z),y=EY(Y+.05f,z);float pl=.75f+.25f*sinf(t*22);isi(x,EY(0,z),FF*.24f/z,V(1,.05f,.03f),.55f*al*pl);isi(x,y,FF*.30f/z,V(1,.06f,.03f),.50f*al*pl);bas(&bm,x,y,FF*.62f/z,FF*.717f/z,al*ss(1.2f,1.7f,z),SIS,q*.6f,t*2.2f);}
      if(!vurl)for(int L=0;L<2;L++)if(nm[ni]&(1<<L)){float x=EX(L?LX:-LX,z);isi(x,EY(0,z),FF*.22f/z,LANE[L],.45f*al);}
      if(nm[ni]==3&&!vurl)bas(&cb,EX(0,z),EY(Y,z),FF*.70f/z,FF*.105f/z,al,SIS,q*.8f,0);
      if(!vurl)for(int L=0;L<2;L++)if(nm[ni]&(1<<L)){float x=EX(L?LX:-LX,z),y=EY(Y+.05f,z);isi(x,y,FF*.27f/z,LANE[L],.30f*al);bas(&tp[L],x,y,FF*.56f/z,FF*.6475f/z,al,SIS,q*.7f,.10f*sinf(b*3.14f+ni*2));}}
     ni--;}
   if(Z<.7f)continue; float q=1-expf(-mx(Z-3,0)*.034f); float al=cl((46-Z)/7,0,1)*ss(.7f,1.3f,Z);
   for(int y=-1;y<=1;y+=2){ // yol kenari isiklari, her .5 m
     static v3 R[4]={{.1f,.9f,1},{.7f,.2f,1},{.1f,.9f,1},{.7f,.2f,1}};v3 r=R[((s+(y>0))%4+4)%4];float yan=((s+(int)floorf(b*2))&1)?1.0f:.55f;isi(EX(y*1.17f,Z),EY(.16f,Z),FF*.034f/Z,mixv(r,V(1,1,1),.35f),al*yan);isi(EX(y*1.17f,Z),EY(.16f,Z),FF*.13f/Z,r,.17f*al*yan);}
   if(s%24==0&&Z>1.4f){bas(&tk,EX(0,Z),EY(3.243f/2-.1f,Z),FF*3.4f/Z,FF*3.243f/Z,al*ss(1.4f,2.4f,Z),SIS,q*.8f,0);bas(&Yil,EX(0,Z),EY(2.18f,Z),FF*1.7f/Z,FF*1.7f*Yil.mh/Yil.mw/Z,al*ss(4.2f,6.5f,Z),SIS,q*.5f,.02f*sinf(b*3.14f+s));}
   for(int y=-1;y<=1;y+=2){int r=hs(s,y,11)%100;float jx=h01(s,y,2);float o=.85f+.45f*h01(s,y,3);
     #define KOY(S,X,o) {float z=mx(Z,.9f);bas(&S,EX(y*(X),z),EY((S.mh/2+S.by)*(o),z),FF*S.mw*(o)/z,FF*S.mh*(o)/z,al*ss(.9f,1.7f,Z),SIS,q*.85f,0);}
     if(s%2==0){ if(s%36==6*(y>0?1:4))KOY(kl,3.6f,1.25f) else if(s%28==(y>0?5:19)*2%28)KOY(ka,2.05f,.72f) else if(s%22==(y>0?4:16))KOY(he,1.95f,.62f) else if(r<64)KOY(ag[r%3],3.0f+jx*4.6f,o*1.15f) }
     else if(r<50)KOY(ag[r%3],6.5f+jx*9,o*1.35f)}
  }
  // kizak ve ayaklar
  float ky=oy*1.4f; bas(&kz,ax+aw/2.f,ay0+ah/2.f+ky,aw,ah,1,SIS,0,0);
  for(int s=0;s<2;s++){float p=0;for(int i=0;i<NN;i++)if(nm[i]&(1<<s)){float d=t-nz[i];float q=d<-.09f?0:d<0?ss(-.09f,0,d):1-ss(.07f,.24f,d);p=mx(p,q);}
    float idx=p*(POZ-1);int i=(int)(idx+.5f);bas(&ay[s][i],(s?540:0)+270,ay0+ah/2.f+ky*1.2f+4*p,540,ah,1,SIS,0,0);}
  // patlama
  for(int i=mx(0,sv-3);i<=sv;i++){float d=t-nz[i];if(i<0||d>.6f)continue;for(int L=0;L<2;L++)if(nm[i]&(1<<L)){float x=EX(L?LX:-LX,ZV),y=EY(.22f,ZV);v3 lc=mixv(LANE[L],V(1,1,1),.25f);
     float e=expf(-d*7);isi(x,y,90+260*d,lc,1.0f*e);isi(x,y,45,V(1,1,1),1.1f*expf(-d*16));halka(x,y+30,80+520*powf(d,.6f),9*e+2,.55f,lc,1.1f*e);
     for(int k=0;k<22;k++){float a=h01(i,k,L)*6.283f,h=260+520*h01(i,k,L+5);float px=x+cosf(a)*h*d*(1-.5f*d),py=y-fabsf(sinf(a))*h*1.25f*d+1150*d*d;isi(px,py,(3+5*h01(i,k,9))*(1-d/.6f)+.5f,k%3?lc:V(1,.85f,.4f),1.3f*(1-d/.6f));}}}
  // havai fisek (hizlanma ve final)
  float ts=TT(SONB);static float fz[40][3];int nf=0;for(int i=0;i<18;i++){float vb=i*4+(i&1?1.f:0);if(vb>=SONB)break;fz[nf][0]=TT(vb);fz[nf][1]=(i&1)?860+(i*67)%120:130+(i*53)%150;fz[nf++][2]=230+(i*97)%230;}
  fz[nf][0]=TT(N1);fz[nf][1]=540;fz[nf++][2]=330;for(int i=0;i<8;i++){fz[nf][0]=ts+.03f+i*.2f;fz[nf][1]=150+(i*397)%800;fz[nf++][2]=230+(i*173)%400;}
  for(int i=0;i<nf;i++){float d=t-fz[i][0];if(d<0||d>1.1f)continue;v3 fc[3]={{1,.7f,.25f},{.3f,1,.8f},{1,.35f,.6f}};for(int k=0;k<70;k++){float a=k*2.39996f,r=sqrtf((k+.5f)/70)*290*(1-expf(-d*4.5f));for(int j=0;j<3;j++){float r2=r*(1-.10f*j);isi(fz[i][1]+cosf(a)*r2,fz[i][2]+sinf(a)*r2+90*d*d,6.2f-1.4f*j,fc[(i+k%2)%3],1.7f*(1-d/1.1f)*(1-.3f*j));}}isi(fz[i][1],fz[i][2],260,fc[i%3],.55f*expf(-d*6));}
  // kar taneleri (kameraya dogru akar)
  for(int i=0;i<110;i++){float z=fmodf(h01(i,1,77)*12-yol*.55f+12000,12)+.7f;float X=(h01(i,2,77)-.5f)*1.3f*z+.15f*sinf(t*1.3f+i),Y=CH+(fmodf(h01(i,3,77)*2+t*.12f,2)-1.0f)*1.0f*z;float x=540+FF*X/z,y=EY(Y,z);float r=cl(9.f/z,1.0f,8);isi(x,y,r,V(.45f,.85f,1),.55f*ss(.7f,1.4f,z)*(1-.4f*z/12));}
  // parlama
  #pragma omp parallel for
  for(int y=0;y<HH/4;y++)for(int x=0;x<W/4;x++)for(int k=0;k<3;k++){int s=0;for(int j=0;j<4;j++)for(int i=0;i<4;i++)s+=K[y*4+j][x*4+i][k];PAR[y][x][k]=mx(s/16.f-165,0);}
  for(int g_=0;g_<2;g_++)for(int ek=0;ek<2;ek++){int nX=ek?HH/4:W/4,nY=ek?W/4:HH/4;
   #pragma omp parallel for
   for(int j=0;j<nY;j++){float tmp[HH/4][3];int R=11;float s[3]={0};
    #define P_(i) (ek?PAR[(int)cl(i,0,nX-1)][j]:PAR[j][(int)cl(i,0,nX-1)])
    for(int i=-R;i<=R;i++)for(int k=0;k<3;k++)s[k]+=P_(i)[k];for(int i=0;i<nX;i++){for(int k=0;k<3;k++){tmp[i][k]=s[k]/(2*R+1);s[k]+=P_(i+R+1)[k]-P_(i-R)[k];}}
    for(int i=0;i<nX;i++)for(int k=0;k<3;k++)P_(i)[k]=tmp[i][k];}}
  #pragma omp parallel for
  for(int y=0;y<HH;y++){float vy=(y-960)/960.f;int j=mn(y/4,HH/4-2);float fy=(y%4)/4.f;for(int x=0;x<W;x++){float vx=(x-540)/540.f;float vg=1-.20f*mx(vx*vx*.7f+vy*vy*.75f-.45f,0);int i=mn(x/4,W/4-2);float fx=(x%4)/4.f;for(int k=0;k<3;k++){float p=(PAR[j][i][k]*(1-fx)+PAR[j][i+1][k]*fx)*(1-fy)+(PAR[j+1][i][k]*(1-fx)+PAR[j+1][i+1][k]*fx)*fy;K[y][x][k]=cl((K[y][x][k]+p*1.1f)*vg,0,255);}}}
  // yazilar
  #define YAZ(S,x,y,o,a) bas(&S,x,y,S.mw*(o),S.mh*(o),a,SIS,0,0)
  float hz0=TT(N1); 
  if(t<4.6f){float a=1-ss(4.25f,4.6f,t);YAZ(Yb,540,400,(fr<3?1:1+.035f*nab),a);
    float a2=a; YAZ(Ysol,EX(-LX,ZV)-55,1330-10*nab,1,a2);YAZ(Ysag,EX(LX,ZV)+55,1330-10*nab,1,a2);}
  else if(sv>=0&&t<ts+.35f&&!(t>hz0-.1f&&t<hz0+1.7f)){int n=say;float o=1+.22f*expf(-dt*11);char r[8];sprintf(r,"%d",n);float gw=0;for(char*q=r;*q;q++)gw+=rk[*q-48].mw*.72f;YAZ(Yko,540,290,1,1);float x=540-gw*o/2;for(char*q=r;*q;q++){Sp*S=&rk[*q-48];float w=S->mw*.72f*o;bas(S,x+w/2,425,S->mw*o,S->mh*o,1,SIS,0,0);x+=w;}
    if(n%4==0&&dt<.9f){float z=zipla(dt);YAZ(Ys[(n/4)%4],540,590,z,1-ss(.6f,.9f,dt));}}
  static float tb=-1;if(tb<0)for(int i=0;i<NN;i++)if(nm[i]>3){tb=nz[i];break;}
  if(t>=tb-1.5f&&t<tb+.3f){float d=t-tb+1.5f;YAZ(Ybm,540+(d<.5f?6*sinf(d*70):0),720,zipla(d)*(1+.04f*nab),1-ss(1.5f,1.8f,d));}
  if(t>=hz0-.1f&&t<hz0+1.7f){float d=t-hz0+.1f;YAZ(Yhz,540+(d<.5f?6*sinf(d*70):0),420,zipla(d)*(1+.05f*nab),1-ss(1.5f,1.8f,d));}
  if(t>=ts+.35f){float d=t-ts-.35f;YAZ(Yson,540,400,zipla(d),1);YAZ(Yson2,540,650,zipla(d-.25f),d>.25f);}
  fwrite(K,1,sizeof K,stdout);}
 return 0;}
