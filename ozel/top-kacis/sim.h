#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define N 15
#define R0 250.f
#define ARA 44.f
#define RB 31.f
#define TH 7.f
#define YARI .46f
#define SURE 30.f
#define SON 3.4f
typedef struct{float x,y,vx,vy;int i;float a[N],w[N],r[N];unsigned s;}St;
static float rf(unsigned*s){*s^=*s<<13;*s^=*s>>17;*s^=*s<<5;return(*s&0xffffff)/16777216.f;}
static float sar(float a){return a-6.2831853f*floorf(a/6.2831853f+.5f);}
static void kur(St*q,unsigned tohum){memset(q,0,sizeof*q);q->s=tohum*2654435761u|1;for(int k=0;k<5;k++)rf(&q->s);q->vx=(rf(&q->s)<.5f?-1:1)*(420+300*rf(&q->s));q->vy=-500;
 for(int k=0;k<N;k++){q->a[k]=rf(&q->s)*6.283f;q->w[k]=(k&1?-1:1)*(1.0f+.55f*rf(&q->s));q->r[k]=R0+ARA*k;}}
// donus: 0 yok, 1 carpma, 2 halka kirildi
static int adim(St*q,float dt){int olay=0;q->vy+=1500*dt;q->x+=q->vx*dt;q->y+=q->vy*dt;for(int k=q->i;k<N;k++){q->a[k]=sar(q->a[k]+q->w[k]*dt);float h=R0+ARA*(k-q->i);q->r[k]+=(h-q->r[k])*(1-expf(-5*dt));}
 if(q->i>=N)return 0;float R=q->r[q->i],d=sqrtf(q->x*q->x+q->y*q->y);if(d+RB>=R-TH){float f=fabsf(sar(atan2f(q->y,q->x)-q->a[q->i]));
  if(f<YARI-(RB+4)/R){if(d>R){q->i++;return 2;}}
  else{float nx=q->x/d,ny=q->y/d,vn=q->vx*nx+q->vy*ny;if(vn>0){q->vx-=2*vn*nx;q->vy-=2*vn*ny;float v=sqrtf(q->vx*q->vx+q->vy*q->vy),h=1020+160*rf(&q->s),j=(rf(&q->s)-.5f)*.42f;float a=atan2f(q->vy,q->vx)+j;if(ny<-.2f)h=v*.96f;q->vx=cosf(a)*h;q->vy=sinf(a)*h;olay=1;}
   q->x=nx*(R-TH-RB);q->y=ny*(R-TH-RB);}}
 return olay;}
