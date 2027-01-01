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
static v3 LANE[2]={{1.0f,.13f,.07f},{1.0f,.13f,.07f}};
// ---- sahneler. mode: 0 kizak(+ayak golgesi) 1 sol ayak 2 sag ayak 10+ dunya parcalari
typedef struct{int mode;float ang;}Sc;
enum{M_DERI=1,M_KAUCUK,M_BAG,M_KURK,M_ORGU,M_TAHTA,M_METAL,M_ALTIN,M_SEKER,M_KIRMIZI,M_CAM,M_KAR,M_GOVDE,M_ISIK,M_DUVAR,M_CATI,M_KOMUR,M_HAVUC,M_KUTU,M_KURDELE,M_BALL,M_KRIS,M_BINA,M_YESIL,M_BOMBA,M_BOMR,M_PANT,M_KAZAK,M_EL,M_TIRNAK,M_OTURAK,M_YAMA};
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

static float pabuc(v3 f,int*mat){float D=1e9;
 {v3 a=V(f.x,0,f.z);float h=cl((a.z+.08f)/.72f,0,1);float d2=sqrtf(a.x*a.x+(a.z+.08f-.72f*h)*(a.z+.08f-.72f*h))-mixf(.145f,.185f,h)+.02f;float dy=fabsf(f.y+.14f)-.05f+.02f+.008f*ss(.4f,.6f,fabsf(fmodf(f.z*14+20,1)-.5f)*2)*(f.y<-.14f);U(mn(mx(d2,dy),0)+len(V(mx(d2,0),mx(dy,0),0))-.02f,M_KAUCUK)}
 float ust=smin(ell(sub(f,V(0,.0f,.55f)),V(.175f,.145f,.25f)),caps(f,V(0,.10f,-.02f),V(0,.01f,.5f),.165f,.14f),.10f);ust=smin(ust,caps(f,V(0,.08f,-.03f),V(0,.26f,-.12f),.165f,.175f),.09f);ust=mx(ust,-(f.y+.13f));
 U(ust,(f.z>.56f+1.4f*f.x*f.x)?M_KAUCUK+100:M_DERI)
 for(int i=0;i<5;i++){float z=.08f+i*.085f,y=mixf(.262f,.152f,(z+.02f)/.52f)+.012f;float s=i&1?1:-1;v3 k=f;k.y+=k.x*k.x*3.2f;U(caps(k,V(-.105f*s,y,z-.02f),V(.105f*s,y,z+.045f),.019f,.019f)*.8f,M_BAG) U(len(V(fabsf(k.x)-.115f,k.y-y+.005f,k.z-z-.012f))-.020f,M_ALTIN)}
 for(int s=-1;s<=1;s+=2){v3 k=sub(f,V(s*.085f,.29f,.035f));k=rz(k,s*.35f);k=rx(k,-1.05f);k.x*=.72f;U(torus(k,.062f,.017f)*.75f,M_BAG)}
 return D;}
static float govde(v3 p,float ca,int*mat){float D=1e9;float b=.50f*(ca-.20f),bk=ss(.25f,-.34f,ca);v3 q=rx(p,b); // govde cercevesi (kafa merkezli)
 // kazak
 {v3 k=sub(q,V(0,-.56f,.10f));float d=ell(k,V(.275f,.235f,.235f));d=smin(d,ell(sub(q,V(0,-.42f,-.06f)),V(.27f,.20f,.14f)),.08f);d-=.0035f*sinf(k.x*150)*(.6f+.4f*sinf((k.z+k.y)*210+3*fabsf(sinf(k.x*75))));U(d*.7f,M_KAZAK)
  U(mx(ell(sub(q,V(0,-.545f,.13f)),V(.16f,.235f,.24f)),fabsf(q.z-.20f)-.075f)*.6f,M_KAZAK+1000)}
 for(int s=-1;s<=1;s+=2){v3 kal=V(s*.105f,-.50f,.16f),diz=V(s*.130f,-.36f+.02f*bk,.60f),bil=V(s*.125f,-.33f-.17f*bk,1.00f-.03f*bk);
  float d=smin(caps(q,kal,diz,.108f,.080f),caps(q,diz,bil,.078f,.058f),.05f);
  float kiv=.006f*sinf(q.z*46+6*noi(mul(q,9))+s)*ss(.22f,.0f,fabsf(q.z-.60f))+.007f*sinf(q.z*80+4*noi(mul(q,14)))*ss(.16f,.02f,fabsf(q.z-.95f));d-=kiv+.004f*fbm(mul(q,30));
  U(d*.75f,M_PANT) v3 w=sub(bil,diz);w=nrm(w);{v3 k=sub(q,add(bil,mul(w,-.005f)));float h=dot(k,w),r=len(sub(k,mul(w,h)));U((sqrtf((r-.060f)*(r-.060f)+h*h)-.017f)*.8f,M_PANT+1000)}
  v3 f=sub(q,add(bil,mul(w,.045f)));f=rx(f,1.12f-.30f*bk);f=ry(f,s*-.10f);f=mul(f,1/.33f);int m;float e=len(sub(f,V(0,.05f,.3f)))-.75f;if(e>.3f)e=e;else e=pabuc(f,&m);if(e*.33f<D){D=e*.33f;*mat=e>.3f?0:m;}}
 // eller ve kollar (zincir cercevesi)
 v3 zd=V(0,cosf(ca),-sinf(ca));for(int s=-1;s<=1;s+=2){v3 c=add(V(s*.205f,-.10f,.50f),mul(zd,.13f));v3 k=sub(p,c);if(len(k)<.30f||1){v3 y=zd,z=V(0,sinf(ca),cosf(ca));v3 l=V(k.x*s,dot(k,y),dot(k,z)); // x disari
   for(int i=0;i<4;i++){v3 m=sub(l,V(-.006f,(i-1.5f)*.0215f,.004f+.003f*(i==1||i==2)));float d=ell(m,V(.034f,.0135f,.033f));U(d*.8f,M_EL)}
   U(ell(sub(l,V(.020f,0,-.022f)),V(.030f,.046f,.032f)),M_EL) U(caps(l,V(.016f,.030f,-.038f),V(-.028f,.040f,-.026f),.0135f,.0115f),M_EL) U(ell(sub(l,V(-.036f,.043f,-.030f)),V(.008f,.009f,.006f)),M_TIRNAK)}
  v3 bi=add(c,V(s*.030f,-.030f,-.035f)),di=V(s*.47f,-.47f,.10f);float d=caps(p,bi,di,.040f,.085f);v3 w=nrm(sub(di,bi));v3 g=sub(p,add(bi,mul(w,.045f)));float h=dot(g,w),r=len(sub(g,mul(w,h)));d=mx(d,-(h));U(caps(p,bi,add(bi,mul(w,.05f)),.027f,.030f),M_EL) U((d-.002f*sinf(h*170))*.75f,M_KAZAK) U((sqrtf((r-.040f)*(r-.040f)+h*h*.5f)-.013f)*.7f,M_KAZAK+1000)}
 // oturak
 U(box(sub(q,V(0,-.80f,.16f)),V(.33f,.02f,.16f),.01f),M_OTURAK)
 return D;}
static float harita(v3 p,Sc s,int*m){ if(s.mode==30)return govde(p,s.ang,m); if(s.mode==1||s.mode==2)return ayak(p,s.mode==1?-1:1,s.ang,m);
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
  case M_PANT:{a=var?V(.20f,.27f,.42f):V(.10f,.155f,.30f);a=mul(a,.72f+.45f*fbm(mul(p,60)));a=mul(a,.93f+.10f*sinf((p.x+p.y+p.z)*900));sar=.25f;sp=.05f;}break;
  case M_KAZAK:{a=var?V(.03f,.36f,.42f):V(.05f,.50f,.56f);a=mul(a,.70f+.45f*fbm(mul(p,55)));sar=.35f;sp=.03f;}break;
  case M_EL:a=V(.86f,.50f,.34f);a=mul(a,.92f+.14f*fbm(mul(p,30)));sar=.35f;sp=.16f;par=22;em=V(.05f,.012f,.006f);break;
  case M_TIRNAK:a=V(.98f,.70f,.58f);sp=.5f;par=50;break;
  case M_OTURAK:a=V(.30f,.16f,.07f);break;
  case M_YAMA:a=V(.95f,.66f,.05f);sp=.1f;a=mul(a,.85f+.25f*fbm(mul(p,80)));break;
  case M_KRIS:a=mul(IS[var],.55f);em=mul(IS[var],.28f+.25f*cl(p.y*.3f,0,1));sp=1.5f;par=90;ref=.28f;break;
  case M_BINA:{a=V(.035f,.04f,.10f);float wx=p.x*7.3f+50,wy=p.y*6.2f+50;int ix=wx,iy=wy;float fx=wx-ix,fy=wy-iy;if(fabsf(n.z)>.6f&&fx>.22f&&fx<.78f&&fy>.28f&&fy<.76f){float h=h01(ix,iy,var+3);if(h>.38f)em=mul(h>.72f?V(1,.62f,.25f):IS[h>.55f?6:5],.55f+.5f*h);}sp=.5f;par=40;ref=.10f;}break;
  case M_YESIL:a=V(.20f,.85f,.25f);em=V(.02f,.10f,.03f);sp=.7f;par=40;ref=.06f;break;
  case M_BOMBA:{a=V(.05f,.015f,.02f);float u=fabsf(p.x+p.y),w=fabsf(p.x-p.y);if(p.z<0&&mn(u,w)<.040f&&mx(u,w)<.17f){a=V(1,1,1);em=V(.9f,.9f,.9f);}else em=V(.42f,.01f,.01f);sp=1.2f;par=70;ref=.12f;}break;
  case M_BOMR:a=V(.95f,.05f,.03f);em=V(.75f,.03f,.02f);sp=1;par=50;break;
  case M_BALL:{a=mul(LC,1.0f);float b=fabsf(p.y);if(b<.055f){a=V(.95f,.93f,.88f);if(fabsf(b-.045f)<.008f)a=V(.95f,.6f,.15f);float an=atan2f(p.z,p.x)*5/3.14159f;an=fabsf(an-floorf(an)-.5f);if(an*.1f+b*.8f<.026f)a=mul(LC,.9f);}sp=1.6f;par=140;ref=.30f;em=mul(LC,.22f);}break;}
 v3 L=nrm(V(-.55f,.85f,-.25f)); if((s.mode<3||s.mode==30))L=nrm(V(-.42f,.80f,.42f)); v3 vw=mul(d,-1);
 float sh=1;{float t=.012f;for(int i=0;i<26;i++){int mm;float h=harita(add(p,add(mul(n,.006f),mul(L,t))),s,&mm);if(h<.0008f){sh=0;break;}sh=mn(sh,10*h/t);t+=cl(h,.01f,.12f);if(t>1.2f)break;}sh=cl(sh,0,1);}
 float ao=0,w=1;for(int i=1;i<=5;i++){int mm;float r=.022f*i*((s.mode<3||s.mode==30)?1:1.6f);ao+=w*(r-harita(add(p,mul(n,r)),s,&mm));w*=.72f;}ao=cl(1-ao*((s.mode<3||s.mode==30)?5.f:3.2f),.12f,1);
 float df=mx(dot(n,L),0);df=mixf(df,cl(dot(n,L)*.5f+.5f,0,1),sar)*mixf(sh,1,sar*.5f);
 v3 I=mul(V(1.85f,1.25f,.80f),df*1.05f);
 I=add(I,mul(V(.40f,.36f,.58f),ao*(.85f+.45f*n.y))); I=add(I,mul(V(1.0f,.62f,.30f),ao*.42f*mx(-n.z*.75f+n.y*.3f+.1f,0)));
 v3 yan=V(.35f,.25f,.35f); I=add(I,mul(yan,ao*.7f*mx(fabsf(n.x)*.8f-n.y*.2f,0)));
 v3 c=had(a,I); v3 hf=nrm(add(L,vw)); c=add(c,mul(k==M_ALTIN?a:V(1,1,1),sp*sh*powf(mx(dot(n,hf),0),par)));
 float fr=powf(1-mx(dot(n,vw),0),4); if(ref>0){v3 r=sub(d,mul(n,2*dot(d,n)));v3 g=mul(gece(r),1.6f);if(k==M_ALTIN)g=had(add(g,V(.25f,.2f,.16f)),a);c=add(c,mul(g,(ref+(1-ref)*fr*.6f)*mixf(.4f,1,ao)));}
 c=add(c,mul(V(.9f,.6f,.5f),fr*.30f*ao)); return add(c,em);}
static inline float tm(float x){x=mx(x,0);x=x*(2.2f*x+.12f)/(x*(2.05f*x+.72f)+.14f);return powf(cl(x,0,1),1/1.12f);}
typedef struct{int w,h;u8*p;}Im; typedef struct{int n;Im l[10];float mw,mh,by;}Sp; // premult RGBA
static void mip(Sp*s){s->n=1;while(s->n<10&&s->l[s->n-1].w>2&&s->l[s->n-1].h>2){Im a=s->l[s->n-1],b={a.w/2,a.h/2,0};b.p=malloc(b.w*b.h*4);for(int y=0;y<b.h;y++)for(int x=0;x<b.w;x++)for(int c=0;c<4;c++)b.p[(y*b.w+x)*4+c]=(a.p[(2*y*a.w+2*x)*4+c]+a.p[(2*y*a.w+2*x+1)*4+c]+a.p[((2*y+1)*a.w+2*x)*4+c]+a.p[((2*y+1)*a.w+2*x+1)*4+c]+2)/4;s->l[s->n++]=b;}}
// persp: ekran penceresi; degilse dik izdusum (metre penceresi)
static Sp ciz(Sc s,int persp,int x0,int y0,int w,int h,float mw,float mh,float by,int aa){Sp S={0};S.mw=mw;S.mh=mh;S.by=by;Im im={w,h,malloc(w*h*4)};
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){v3 c=V(0,0,0);float al=0;for(int j=0;j<aa;j++)for(int i=0;i<aa;i++){float px=x+(i+.5f)/aa,py=y+(j+.5f)/aa;v3 o,d;float t0,t1;
   if(persp){o=V(0,0,0);d=nrm(V((px-540)/1066.f,-(y0+py-960)/1066.f,1));t0=.10f;t1=2.2f;}
   else{float eg=(s.mode>=17)?.45f:.16f;d=nrm(V(0,-eg,1));v3 up=nrm(V(0,1,eg));v3 mrk=V((px/w-.5f)*mw,0,0);float v=by+(1-py/h)*mh;o=add(add(mrk,mul(up,v)),mul(d,-6));t0=0;t1=12;}
   float T;int m;if(isle(o,d,t0,t1,s,&T,&m)&&m>0){v3 q=renk(add(o,mul(d,T)),d,m,s);float yo=persp?1:ss(by,by+.13f,o.y+d.y*T);if(s.mode>=17)yo=1;c=add(c,mul(V(tm(q.x),tm(q.y),tm(q.z)),yo));al+=yo;}}
  float k=255.f/(aa*aa);u8*o=im.p+(y*w+x)*4;o[0]=c.x*k+.5f;o[1]=c.y*k+.5f;o[2]=c.z*k+.5f;o[3]=al*k+.5f;}
 S.l[0]=im;mip(&S);return S;}
static Sp sakla(const char*ad,Sc s,int persp,int x0,int y0,int w,int h,float mw,float mh,float by,int aa){char f[99];sprintf(f,"onb/%s.raw",ad);FILE*g=fopen(f,"rb");
 if(g){Sp S={0};S.mw=mw;S.mh=mh;S.by=by;S.l[0]=(Im){w,h,malloc(w*h*4)};if(fread(S.l[0].p,4,w*h,g)==(size_t)w*h){fclose(g);mip(&S);return S;}fclose(g);}
 Sp S=ciz(s,persp,x0,y0,w,h,mw,mh,by,aa);g=fopen(f,"wb");fwrite(S.l[0].p,4,w*h,g);fclose(g);fprintf(stderr,"%s ",ad);return S;}

int main(int c,char**v){int n=atoi(v[1]),aa=atoi(v[2]);for(int i=0;i<n;i++){if(c>3&&atoi(v[3])!=i)continue;float ca=mixf(-.40f,.72f,n>1?i/(n-1.f):0);Sp S=ciz((Sc){30,ca},1,0,680,1080,1240,0,0,0,aa);char f[99];sprintf(f,"poz3/%02d.raw",i);FILE*g=fopen(f,"wb");fwrite(S.l[0].p,4,1080*1240,g);fclose(g);fprintf(stderr,"%d ",i);}return 0;}
