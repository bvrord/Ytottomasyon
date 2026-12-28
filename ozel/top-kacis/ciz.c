#include "sim.h"
typedef unsigned char u8;
#define W 1080
#define H 1920
#define CX 540.f
#define CY 1040.f
static float S=1.2f;
static float K[H][W][3],PAR[H/4][W/4][3];static u8 CIK[H][W][3];
static float cl(float x,float a,float b){return x<a?a:x>b?b:x;} static float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);} static float mx(float a,float b){return a>b?a:b;}
static void hsv(float h,float s,float v,float*c){h=h-floorf(h);for(int k=0;k<3;k++){float q=fabsf(fmodf(h*6+(k==0?0:k==1?4:2),6)-3)-1;c[k]=v*(1-s+s*cl(q,0,1));}}
typedef struct{int w,h;u8*p;}Im;
static Im oku(const char*a){char f[99];sprintf(f,"yazi/%s.raw",a);FILE*g=fopen(f,"rb");if(!g){fprintf(stderr,"yok %s\n",f);exit(1);}int q[2];fread(q,4,2,g);Im m={q[0],q[1],malloc(q[0]*q[1]*4)};fread(m.p,4,q[0]*q[1],g);fclose(g);return m;}
static void yaz(Im m,float cx,float cy,float o,float al){if(al<=0||o<=0)return;float gw=m.w*o,gh=m.h*o;for(int y=mx(0,cy-gh/2);y<cy+gh/2&&y<H;y++)for(int x=mx(0,cx-gw/2);x<cx+gw/2&&x<W;x++){float u=(x+.5f-cx+gw/2)/o-.5f,v=(y+.5f-cy+gh/2)/o-.5f;int i=floorf(u),j=floorf(v);if(i<0||j<0||i>=m.w-1||j>=m.h-1)continue;u-=i;v-=j;float r[4];u8*p=m.p+(j*m.w+i)*4,*q=p+m.w*4;for(int k=0;k<4;k++)r[k]=((p[k]*(1-u)+p[k+4]*u)*(1-v)+(q[k]*(1-u)+q[k+4]*u)*v)/255*al;for(int k=0;k<3;k++)K[y][x][k]=K[y][x][k]*(1-r[3])+r[k];}}
static void isi(float cx,float cy,float r,float*c,float g){if(r<.5f)return;for(int y=mx(0,cy-r*2.6f);y<cy+r*2.6f&&y<H;y++)for(int x=mx(0,cx-r*2.6f);x<cx+r*2.6f&&x<W;x++){float q=((x-cx)*(x-cx)+(y-cy)*(y-cy))/(r*r);if(q>6.5f)continue;float a=g*expf(-q*1.3f)*(1-q/6.5f);for(int k=0;k<3;k++)K[y][x][k]+=a*c[k];}}
static void elips(float cx,float cy,float a,float b,float*c,float al){for(int y=mx(0,cy-b-2);y<cy+b+2&&y<H;y++)for(int x=mx(0,cx-a-2);x<cx+a+2&&x<W;x++){float dx=(x+.5f-cx)/a,dy=(y+.5f-cy)/b,q=sqrtf(dx*dx+dy*dy);float k=cl((1-q)*(a<b?a:b)+.5f,0,1)*al;if(k>0)for(int i=0;i<3;i++)K[y][x][i]=K[y][x][i]*(1-k)+c[i]*k;}}
static void gul(float cx,float cy,float a,float b,float*c,float*d){for(int y=cy;y<cy+b+2&&y<H;y++)for(int x=cx-a-2;x<cx+a+2;x++){if(x<0||x>=W||y<0)continue;float dx=(x+.5f-cx)/a,dy=(y+.5f-cy)/b,q=sqrtf(dx*dx+dy*dy);float k=cl((1-q)*b+.5f,0,1)*cl(y+.5f-cy,0,1);float ex=dx/.62f,ey=(dy-.95f)/.45f;float l=cl((1-sqrtf(ex*ex+ey*ey))*b*.45f+.5f,0,1);for(int i=0;i<3;i++)K[y][x][i]=K[y][x][i]*(1-k)+(c[i]*(1-l)+d[i]*l)*k;}}
static void top(float x,float y,float r,float vx,float vy,float sas,float t,float mut){ // yuzlu top: gozler gidis yonune bakar
 float g[3]={1,.72f,.15f};isi(x,y,r*1.9f,g,.55f);for(int j=mx(0,y-r-2);j<y+r+2&&j<H;j++)for(int i=mx(0,x-r-2);i<x+r+2&&i<W;i++){float dx=(i+.5f-x)/r,dy=(j+.5f-y)/r,q=sqrtf(dx*dx+dy*dy);float k=cl((1-q)*r+.5f,0,1);if(k<=0)continue;float nz=sqrtf(mx(0,1-q*q)),l=cl(-.45f*dx-.62f*dy+.64f*nz,0,1);float sp=powf(cl(-.36f*dx-.5f*dy+.79f*nz,0,1),40);float c[3]={(1.0f)*(.52f+.55f*l)+sp*.7f,(.76f)*(.42f+.66f*l)+sp*.7f,.10f+.18f*l+sp*.7f};for(int m=0;m<3;m++)K[j][i][m]=K[j][i][m]*(1-k)+cl(c[m],0,1.05f)*k;}
 float v=sqrtf(vx*vx+vy*vy)+1,bx=vx/v,by=vy/v;float ak[3]={1,1,1},ka[3]={.06f,.04f,.09f},pe[3]={1,.42f,.35f};float kir=fmodf(t+1.2f,2.7f)<.11f&&sas<.3f?.12f:1;float gz=.30f+.09f*sas;
 for(int s=-1;s<=1;s+=2){float ex=x+s*r*.36f+bx*r*.14f,ey=y-r*.10f+by*r*.12f;elips(ex,ey,r*gz*.92f,r*gz*1.12f*kir,ak,1);if(kir>.5f){elips(ex+bx*r*.10f,ey+by*r*.12f,r*gz*.52f,r*gz*.60f,ka,1);elips(ex+bx*r*.10f-r*.05f,ey+by*r*.12f-r*.07f,r*.055f,r*.055f,ak,1);}elips(x+s*r*.66f+bx*r*.06f,y+r*.28f,r*.13f,r*.08f,pe,.55f);}
 float ax=x+bx*r*.10f,ay=y+r*.46f+by*r*.06f;if(mut>.5f)gul(ax,ay-r*.10f,r*.33f,r*.34f,ka,pe);else elips(ax,ay,r*(.10f+.05f*sas),r*(.06f+.13f*sas),ka,1);}
static float zip(float t){return t<0?0:t<.1f?.4f+7.8f*t:t<.2f?1.18f-1.8f*(t-.1f):1;}
int main(int c,char**v){int f0=c>1?atoi(v[1]):0,f1=c>2?atoi(v[2]):1<<30;FILE*g=fopen("tohum.txt","r");unsigned toh;fscanf(g,"%u",&toh);fclose(g);
 static struct{int t;float z,x,y;int i;float a;}ol[600];int no=0;static float iz[60*1200][2];St q;kur(&q,toh);float KZ=0;int adm=0;{St p=q;for(int n=0;n<SURE*1200;n++){int o=adim(&p,1/1200.f);iz[n][0]=p.x;iz[n][1]=p.y;adm=n;if(o){ol[no].t=o;ol[no].z=(n+1)/1200.f;ol[no].x=p.x;ol[no].y=p.y;ol[no].i=o==2?p.i-1:p.i;ol[no].a=o==2?p.a[p.i-1]:0;no++;}if(p.i>=N){KZ=(n+1)/1200.f;break;}}}
 float SONH=0;for(int i=0;i<no;i++)if(ol[i].t==2&&ol[i].i==N-2)SONH=ol[i].z;int TOP=(int)((KZ+SON)*30);if(f1>TOP)f1=TOP;
 Im bas=oku("baslik"),alt=oku("altbas"),n[10],k[10],b[10],nn=oku("nn"),kn=oku("kn"),sn=oku("sn"),sh=oku("sonh"),ka=oku("kacti"),kl=oku("kala"),so=oku("soru"),ku=oku("kutu");for(int i=0;i<10;i++){char a[9];sprintf(a,"n%d",i);n[i]=oku(a);a[0]='k';k[i]=oku(a);a[0]='b';b[i]=oku(a);}
 int done=0;for(int fr=0;fr<f1;fr++){float t=fr/30.f;while(done<fr*40&&q.i<N){adim(&q,1/1200.f);done++;}if(fr<f0)continue;
  float sar_=0,bk=9;int sonb=-1;for(int i=0;i<no;i++)if(ol[i].z<=t){sonb=i;if(ol[i].t==2)bk=t-ol[i].z;} float cd=sonb>=0?t-ol[sonb].z:9;sar_=bk<.22f?(1-bk/.22f)*9*sinf(bk*95):0;int bit=t>=KZ;float te=t-KZ;S=1.2f+.42f*ss(SONH+.1f,SONH+1.0f,t);
  float ox=CX+sar_,oy=CY+sar_*.6f;float hue=.62f+t*.012f;float rc[3];hsv(hue,.7f,1,rc);float nab=expf(-fmodf(t,60/112.f)*6);
  #pragma omp parallel for schedule(dynamic,16)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float dx=x+.5f-ox,dy=y+.5f-oy,d=sqrtf(dx*dx+dy*dy);float*o=K[y][x];float vg=expf(-d*d/(620*620.f));
    o[0]=.030f+.055f*vg*rc[0];o[1]=.020f+.040f*vg*rc[1];o[2]=.075f+.12f*vg*(.5f+.5f*rc[2]);
    float kx=fabsf(x-540.f)/540;float pk=ss(.72f,.99f,kx);if(pk>0){float kv=.5f+.5f*sinf(kx*62+.8f*sinf(y*.0035f+t*.5f)+(x>540));kv=kv*kv;float ky=.55f+.45f*(1-y/1920.f);o[0]=o[0]*(1-pk)+pk*ky*(.16f+.42f*kv);o[1]=o[1]*(1-pk)+pk*ky*(.012f+.04f*kv);o[2]=o[2]*(1-pk)+pk*ky*(.03f+.06f*kv);}
    if(!bit){float an=atan2f(dy,dx);float dw=d/S;for(int i=q.i;i<N;i++){float e=fabsf(dw-q.r[i]);if(e>34)continue;float f=fabsf(sar(an-q.a[i]))-YARI;float ust=mx(e-TH*.5f,0);if(f<0){float u=-f*dw;ust=u<40?sqrtf(u*u+ust*ust):99;}
       float cc[3];hsv(i*.067f+.02f+t*.03f,.80f,1,cc);float op=i==q.i?1:.72f-.028f*(i-q.i);if(i==q.i&&cd<.16f&&sonb>=0&&ol[sonb].t==1)op+=1.1f*(1-cd/.16f);float cz=cl(1.1f-ust*S*.9f,0,1),gl=expf(-ust*ust*.018f)*.34f;for(int m=0;m<3;m++)o[m]=o[m]*(1-cz*.9f*cl(op,0,1))+cc[m]*op*(cz+gl);if(cz>.3f)for(int m=0;m<3;m++)o[m]+=.22f*cz*op;}}}
  if(!bit){int kal=N-q.i;char r[4];sprintf(r,"%d",kal);float o=1+.18f*expf(-bk*9),gw=0;for(char*p=r;*p;p++)gw+=b[*p-48].w*.78f*o;float x=ox-gw/2;for(char*p=r;*p;p++){float w=b[*p-48].w*.78f*o;yaz(b[*p-48],x+w/2,oy,o,.17f+.12f*expf(-bk*5));x+=w;}}
  // kirilan halka parcalari
  for(int i=0;i<no;i++)if(ol[i].t==2){float d=t-ol[i].z;if(d<0||d>.75f)continue;float cc[3];hsv(ol[i].i*.067f+.02f+t*.03f,.6f,1,cc);for(int j=0;j<64;j++){float a=j*6.2832f/64+.3f*sinf(j*7.f);if(fabsf(sar(a-ol[i].a))<YARI)continue;float r=(R0+(260+170*sinf(j*3.7f))*d)*S;isi(ox+cosf(a)*r,oy+sinf(a)*r+420*d*d,7.5f*(1-d/.75f)+1,cc,1.2f*(1-d/.75f));}isi(CX+ol[i].x*S,CY+ol[i].y*S,150,cc,.8f*expf(-d*9));}
  else{float d=t-ol[i].z;if(d<0||d>.4f)continue;float cc[3];hsv(ol[i].i*.067f+.02f,.5f,1,cc);float a0=atan2f(ol[i].y,ol[i].x);for(int j=0;j<9;j++){float a=a0+3.1416f+(j-4)*.3f,r=(200+90*(j%3))*d;isi(CX+ol[i].x*S*1.1f+cosf(a)*r,CY+ol[i].y*S*1.1f+sinf(a)*r+300*d*d,4.5f*(1-d/.4f)+.6f,cc,1.1f*(1-d/.4f));}}
  float bx,by,br=RB*S*1.12f,vx=q.vx,vy=q.vy;if(!bit){int n0=fr*40;for(int j=26;j>0;j--){int m=n0-j*11;if(m<0)continue;float cc[3];hsv(.09f+j*.011f,.75f,1,cc);isi(CX+iz[m][0]*S,CY+iz[m][1]*S,br*(.80f-.024f*j),cc,.17f*(1-j/28.f));}bx=ox+q.x*S;by=oy+q.y*S;}
  else{float e=ss(0,.55f,te);float hop=fabsf(sinf(mx(te-.5f,0)*7.5f))*95*(te>.5f);bx=(CX+iz[adm][0]*S+q.vx*.30f*te*(1-e))*(1-e)+CX*e;by=(CY+iz[adm][1]*S+q.vy*.30f*te*(1-e))*(1-e)+(CY+20-hop)*e;br*=1+2.3f*e;vx=40*sinf(te*3);vy=-60;}
  float R=q.i<N?q.r[q.i]:1,kd=q.i<N?expf(-fabsf(sqrtf(q.x*q.x+q.y*q.y)+RB-R)*.03f):0;
  if(bit)for(int j=0;j<130;j++){float a=j*2.39996f,sp=(420+((j*73)%560));float x=CX+cosf(a)*sp*(1-expf(-te*2.6f))*1.25f,y=CY+sinf(a)*sp*(1-expf(-te*2.6f))*1.35f+170*te*te;float cc[3];hsv(j*.137f,.75f,1,cc);float w=9,hh=5+4*fabsf(sinf(te*9+j));elips(x,y,w,hh,cc,1-ss(2.6f,3.3f,te)*.4f);}
  top(bx,by,br,vx,vy,bit?0:cl(kd*.9f+(q.i==N-1?.35f:0),0,1),t,bit);
  // yazilar
  if(!bit){if(t<2.7f)yaz(bas,540,330,(fr<3?1:1+.03f*nab),1-ss(2.4f,2.7f,t));else yaz(alt,540,215,1,ss(2.6f,2.9f,t));
    float kz=mx(SURE-t,0);int sonn=kz<=5;int ds=(int)(kz*10+.0001f);char r[8];sprintf(r,"%d.%d",ds/10,ds%10);float o=(t<2.7f?.62f:.95f)*(sonn?1.12f+.10f*expf(-fmodf(t,1)*6):1),gw=0,yy=t<2.7f?545:350;
    #define GL(p) (*p=='.'?(sonn?kn:nn):(sonn?k:n)[*p-48])
    for(char*p=r;*p;p++)gw+=(GL(p).w-46)*o;float x=540-gw/2;for(char*p=r;*p;p++){float w=(GL(p).w-46)*o;yaz(GL(p),x+w/2,yy,o,1);x+=w;}yaz(sn,540,yy+(t<2.7f?80:98),1,1);
    if(t>SONH+.15f&&t<SONH+2.1f){float d=t-SONH-.15f;yaz(sh,540,1590,zip(d)*(1+.04f*nab),1-ss(1.7f,1.95f,d));}}
  else{yaz(ka,540,330,zip(te)*(1+.03f*nab),1);yaz(kl,540,500,zip(te-.25f),te>.25f);yaz(so,540,1480,zip(te-.7f),te>.7f);yaz(ku,540,1680,zip(te-1.0f),te>1.0f);}
  #pragma omp parallel for
  for(int y=0;y<H/4;y++)for(int x=0;x<W/4;x++)for(int m=0;m<3;m++){float s=0;for(int j=0;j<4;j++)for(int i=0;i<4;i++)s+=K[y*4+j][x*4+i][m];PAR[y][x][m]=mx(s/16-.62f,0);}
  for(int gz=0;gz<2;gz++)for(int e=0;e<2;e++){int nX=e?H/4:W/4,nY=e?W/4:H/4;
   #pragma omp parallel for
   for(int j=0;j<nY;j++){float tmp[H/4][3],s[3]={0};int R=10;
    #define P_(i) (e?PAR[(int)cl(i,0,nX-1)][j]:PAR[j][(int)cl(i,0,nX-1)])
    for(int i=-R;i<=R;i++)for(int m=0;m<3;m++)s[m]+=P_(i)[m];for(int i=0;i<nX;i++)for(int m=0;m<3;m++){tmp[i][m]=s[m]/(2*R+1);s[m]+=P_(i+R+1)[m]-P_(i-R)[m];}for(int i=0;i<nX;i++)for(int m=0;m<3;m++)P_(i)[m]=tmp[i][m];}}
  #pragma omp parallel for
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=x/4,j=y/4;if(i>W/4-2)i=W/4-2;if(j>H/4-2)j=H/4-2;float fx=(x%4)/4.f,fy=(y%4)/4.f;for(int m=0;m<3;m++){float p=(PAR[j][i][m]*(1-fx)+PAR[j][i+1][m]*fx)*(1-fy)+(PAR[j+1][i][m]*(1-fx)+PAR[j+1][i+1][m]*fx)*fy;float di=(((x*7+y*13+fr*5)%17)/17.f-.5f)*1.2f;CIK[y][x][m]=cl((K[y][x][m]+p*1.2f)*255+di,0,255);}}
  fwrite(CIK,1,sizeof CIK,stdout);}
}
