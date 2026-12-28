#include "sim.h"
int main(){float en=-1e9;unsigned iyi=0;int say=0;for(unsigned t=1;t<400000;t++){St q;kur(&q,t);float ilk=0,sonk=0,onceki=0,ec=-1,uz=0,kis=9;int nb=0,sik=0;for(int n=0;n<(int)(SURE*1200);n++){float z=n/1200.f;int o=adim(&q,1/1200.f);if(o){if(z-ec<.07f)sik++;ec=z;nb++;}if(o==2){if(q.i==1)ilk=z;float g=z-onceki;if(q.i<N&&g>uz)uz=g;if(g<kis)kis=g;onceki=z;if(q.i==N){sonk=g;break;}}
   if(q.i==0&&z>1.6f)break;}
  if(q.i==N&&onceki>28.9f&&onceki<29.65f&&ilk>.5f&&sonk>2.8f&&uz<5.2f){say++;float p=sonk-.4f*sik-.5f*fabsf(uz-3);if(p>en){en=p;iyi=t;printf("tohum %u cikis %.2f ilk %.2f son %.2f enuzun %.2f enkisa %.2f carpma %d sik %d\n",t,onceki,ilk,sonk,uz,kis,nb,sik);}}}
 printf("aday %d\n",say);FILE*f=fopen("tohum.txt","w");fprintf(f,"%u\n",iyi);fclose(f);
 St q;kur(&q,iyi);f=fopen("olay.txt","w");for(int n=0;n<(int)(SURE*1200);n++){int o=adim(&q,1/1200.f);if(o)fprintf(f,"%d %.4f %d %.3f\n",o,(n+1)/1200.f,q.i,q.x/400);if(q.i==N)break;}fclose(f);}
