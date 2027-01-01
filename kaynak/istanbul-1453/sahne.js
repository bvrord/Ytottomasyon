let C={s:[.06,2.3,7,13.5,20,27,32],e:[2.1,6.8,10,19.5,26.5,31.5,35.5],k:[[],[1.9],[2],[1.3,3.4],[1.1,4.2],[1.1],[2]],D:36.5};
const S=i=>C.s[i],E_=i=>C.e[i],Q=(i,j)=>C.s[i]+(C.k[i][j]??0);
let T1,TK,TCN,TA,TB,TS,TF;
function cues(){T1=E_(0)+.08;TK=S(2)-.05;TCN=E_(2)+.05;TA=TCN+3.05;TB=S(4)-.15;TS=S(5)-.12;TF=S(6)-.1}
const RED={m:'#d3273a',d:'#7f1320',l:'#f6ecda',a:'#ffc94d'};
const LG=(a,b,c,d,...s)=>{const g=X.createLinearGradient(a,b,c,d);s.forEach((v,i)=>g.addColorStop(i/(s.length-1),v));return g};
const RG=(x,y,r,...s)=>{const g=X.createRadialGradient(x,y,2,x,y,r);s.forEach((v,i)=>g.addColorStop(i/(s.length-1),v));return g};
const fill=(f,x=0,y=0,w=W,h=H)=>{X.fillStyle=f;X.fillRect(x,y,w,h)};
// ---------- kadirga (yandan, pruva sagda). su hatti y=0, boy ~560 ----------
function ship(x,y,s,o={}){
  X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s*(o.flip?-1:1),s);const t=o.t||0,sil=o.sil;
  const wood=sil?[sil,sil,sil]:o.night?['#8a5636','#53301f','#24141a']:['#c98748','#8a522b','#4a2818'];
  // direk + yelken
  X.strokeStyle=sil||'#3a2016';X.lineWidth=13;X.beginPath();X.moveTo(-10,-90);X.lineTo(4,-470);X.stroke();
  X.lineWidth=3;X.beginPath();X.moveTo(4,-460);X.lineTo(245,-120);X.moveTo(4,-460);X.lineTo(-230,-150);X.stroke();
  X.save();X.translate(4,-425);X.rotate(-.42);X.lineWidth=10;X.beginPath();X.moveTo(-210,0);X.lineTo(220,0);X.stroke();
  if(o.sail){const w=Math.sin(t*2+x)*10;X.fillStyle=sil||LG(-200,0,200,200,'#fff4dc','#e5c999');X.beginPath();X.moveTo(-205,4);X.lineTo(215,4);X.bezierCurveTo(200,150+w,120,250+w,10,292);X.bezierCurveTo(-70,200+w,-150,110,-205,4);X.fill();if(!sil){X.fillStyle='#d3273a';X.beginPath();X.arc(50,105+w*.5,42,0,7);X.fill();X.fillStyle='#f3dcb4';X.beginPath();X.arc(66,98+w*.5,34,0,7);X.fill()}}
  else{X.fillStyle=sil||(o.night?'#b9a68a':'#efe0c0');for(let k=-4;k<4;k++){X.beginPath();X.ellipse(k*50+28,15,29,15,0,0,7);X.fill()}}
  X.restore();
  // flama
  const f=Math.sin(t*6)*7;X.fillStyle=sil||RED.m;X.beginPath();X.moveTo(4,-472);X.quadraticCurveTo(-50,-490+f,-104,-462-f);X.quadraticCurveTo(-50,-450+f,4,-442);X.fill();
  // govde
  X.fillStyle=sil||LG(0,-110,0,40,...wood);X.beginPath();X.moveTo(-300,-165);X.bezierCurveTo(-292,-60,-250,26,-150,34);X.lineTo(170,34);X.bezierCurveTo(238,26,278,-20,300,-78);X.lineTo(368,-96);X.lineTo(300,-104);X.bezierCurveTo(200,-84,60,-78,-120,-84);X.bezierCurveTo(-200,-92,-240,-120,-258,-176);X.closePath();X.fill();
  if(!sil){X.strokeStyle='rgba(30,12,8,.35)';X.lineWidth=3;for(let k=0;k<4;k++){X.beginPath();X.moveTo(-262+k*12,-60+k*23);X.bezierCurveTo(-120,-46+k*22,120,-48+k*22,272-k*18,-66+k*25);X.stroke()}
    X.fillStyle=RED.m;X.beginPath();X.moveTo(-262,-98);X.bezierCurveTo(-200,-70,60,-62,292,-92);X.lineTo(288,-76);X.bezierCurveTo(60,-44,-200,-52,-256,-78);X.fill();X.fillStyle=RED.a;for(let k=0;k<11;k++){X.beginPath();X.arc(-190+k*42,-62-Math.abs(k-5)*1.6,6,0,7);X.fill()}
    X.fillStyle=RED.a;X.beginPath();X.moveTo(362,-106);X.lineTo(408,-96);X.lineTo(362,-86);X.fill()}
  // kic kosku
  X.fillStyle=sil||RED.d;X.beginPath();X.moveTo(-304,-166);X.lineTo(-200,-120);X.lineTo(-200,-176);X.quadraticCurveTo(-244,-236,-306,-224);X.fill();if(!sil){X.strokeStyle=RED.a;X.lineWidth=6;X.beginPath();X.moveTo(-200,-176);X.quadraticCurveTo(-244,-236,-306,-224);X.stroke()}
  // kurekler
  if(o.oars){X.strokeStyle=sil||'#5d351d';X.lineWidth=7;X.lineCap='round';for(let k=0;k<11;k++){const a=Math.sin(t*5)*.35;X.beginPath();X.moveTo(-190+k*42,-50);X.lineTo(-190+k*42-60+a*80,58+Math.cos(t*5)*10);X.stroke()}}
  if(o.crew&&!sil)for(let k=0;k<7;k++){const px=-150+k*58,b=Math.sin(t*9+k)*3;X.fillStyle=k%2?RED.m:'#e9dcc2';X.beginPath();X.moveTo(px-13,-78);X.lineTo(px-9,-112+b);X.lineTo(px+9,-112+b);X.lineTo(px+13,-78);X.fill();X.fillStyle='#c98f66';X.beginPath();X.arc(px,-121+b,9,0,7);X.fill();X.fillStyle='#fff8ea';X.fillRect(px-9,-142+b,18,17)}
  if(o.lamp){for(const[a,b]of[[-250,-250],[250,-130]]){X.globalCompositeOperation='lighter';X.fillStyle=RG(a,b,170,'rgba(255,180,80,.65)','rgba(220,90,30,.18)','rgba(120,40,10,0)');X.fillRect(a-170,b-170,340,340);X.globalCompositeOperation='source-over';X.fillStyle='#ffe3a0';X.beginPath();X.ellipse(a,b+Math.sin(t*14)*2,8,14,0,0,7);X.fill()}}
  X.restore()}
// ---------- surlar ----------
function walls(y,s,col,o={}){X.save();X.translate(o.x||0,y);X.scale(s,s);const n=Math.ceil(W/s/190)+3;
  for(let k=-1;k<n;k++){const x=k*190,tw=k%2===0,h=tw?250:160,w=tw?108:192;X.fillStyle=LG(x,-h,x+w,0,col[0],col[1]);X.fillRect(x,-h,w,h+200);X.fillStyle=col[0];for(let q=0;q<w/24;q+=2)X.fillRect(x+q*24,-h-20,24,22);
    X.fillStyle=col[2];X.fillRect(x,-h*.72,w,9);X.fillRect(x,-h*.42,w,9);if(tw){X.fillStyle=o.lit?'#ffc35a':'#1a0f18';for(const dx of[30,66]){X.beginPath();X.arc(x+dx,-h+62,9,PI,0);X.lineTo(x+dx+9,-h+86);X.lineTo(x+dx-9,-h+86);X.fill()}}}
  X.restore()}
function dome(x,y,r,col){X.fillStyle=col;X.beginPath();X.arc(x,y,r,PI,0);X.fill();X.fillRect(x-r*1.25,y,r*2.5,r*.8);X.fillRect(x-2,y-r*1.35,4,r*.4);for(const k of[-1,1]){X.beginPath();X.arc(x+k*r*1.15,y+r*.35,r*.48,PI,0);X.fill()}}
function water(y,a,b,t,hl,h=H){X.fillStyle=LG(0,y,0,h,a,b);X.fillRect(0,y,W,h-y);for(let k=0;k<70;k++){const d=rnd(k+9),yy=y+8+d*d*(h-y),w=(30+d*150),x=((rnd(k+40)*1400+Math.sin(t*.9+k)*26-t*12*d)%1400+1400)%1400-160;X.globalAlpha=.18+.4*rnd(k+70);X.fillStyle=hl;X.beginPath();X.ellipse(x,yy,w*.5,2+d*4,0,0,7);X.fill()}X.globalAlpha=1}
function chain(y,t,o={}){const n=19,L=78,sag=x=>y+(o.sag||70)*Math.sin(cl((x+80)/1240)*PI)+(o.push?o.push*Math.exp(-Math.pow((x-o.px)/230,2)):0)+Math.sin(t*2+x*.01)*6;
  for(let k=0;k<5;k++){const x=40+k*250;X.fillStyle='#4b2a19';X.beginPath();X.roundRect(x-64,sag(x)+14,128,46,22);X.fill();X.fillStyle='#7a4a2a';X.beginPath();X.roundRect(x-64,sag(x)+14,128,18,10);X.fill()}
  for(const ps of[1,0])for(let k=0;k<n;k++){if(k%2!==ps)continue;const x=-60+k*L*.86,a=Math.atan2(sag(x+20)-sag(x-20),40);X.save();X.translate(x,sag(x));X.rotate(a);X.lineCap='round';if(ps){X.lineWidth=27;X.strokeStyle='#171420';X.beginPath();X.moveTo(-42,0);X.lineTo(42,0);X.stroke();X.lineWidth=17;X.strokeStyle='#7f8798';X.stroke();X.lineWidth=5;X.strokeStyle='#dfe5ee';X.beginPath();X.moveTo(-40,-5);X.lineTo(40,-5);X.stroke()}
    else{X.lineWidth=27;X.strokeStyle='#171420';X.beginPath();X.ellipse(0,0,52,34,0,0,7);X.stroke();X.lineWidth=18;X.strokeStyle='#8f98aa';X.stroke();X.lineWidth=5;X.strokeStyle='#eef2f8';X.beginPath();X.ellipse(0,-4,54,35,0,PI*1.05,PI*1.9);X.stroke()}X.restore()}}
function puller(x,y,s,ph,col){X.save();X.translate(x,y);X.scale(s,s);X.strokeStyle=col;X.fillStyle=col;X.lineCap='round';X.lineJoin='round';const a=Math.sin(ph),l=.5;X.lineWidth=13;X.beginPath();X.moveTo(-14,-52);X.lineTo(-30+a*14,-26);X.lineTo(-44+a*16,0);X.moveTo(-14,-52);X.lineTo(2-a*14,-28);X.lineTo(-10-a*16,0);X.stroke();X.lineWidth=24;X.beginPath();X.moveTo(-12,-56);X.lineTo(18,-98);X.stroke();X.lineWidth=10;X.beginPath();X.moveTo(18,-96);X.lineTo(2,-74);X.lineTo(-24,-84);X.moveTo(18,-96);X.lineTo(14,-70);X.lineTo(-16,-80);X.stroke();X.beginPath();X.arc(30,-116,12,0,7);X.fill();X.fillRect(20,-142,19,20);X.restore()}
const moon=(x,y,r)=>{X.fillStyle=RG(x,y,r*5,'rgba(220,230,255,.5)','rgba(150,170,230,.12)','rgba(100,120,200,0)');X.fillRect(x-r*5,y-r*5,r*10,r*10);X.fillStyle='#f4f2e4';X.beginPath();X.arc(x,y,r,0,7);X.fill();X.fillStyle='rgba(190,195,205,.5)';for(const[a,b,c]of[[-.3,-.2,.2],[.3,.25,.26],[.1,-.45,.13]]){X.beginPath();X.arc(x+a*r,y+b*r,c*r,0,7);X.fill()}};
const stars=()=>{for(let k=0;k<90;k++){X.globalAlpha=.25+.6*Math.abs(Math.sin(TN*1.5+k*3));X.fillStyle='#fff';X.beginPath();X.arc(rnd(k+1)*W,rnd(k+200)*900,1+rnd(k+300)*2,0,7);X.fill()}X.globalAlpha=1};
const top_=(a=.85,h=680)=>fill(LG(0,0,0,h,`rgba(10,8,28,${a})`,'rgba(10,8,28,0)'),0,0,W,h);
// ---------- 1: dagdan inen gemi ----------
function hook(t){fill(LG(0,0,0,H,'#0a1030','#1d2f63','#33406e'));stars();moon(820,720,92);
  const z=t/T1,sh=(Math.sin(t*61)+Math.sin(t*97))*4;X.save();X.translate(540+sh,960+Math.cos(t*73)*4);X.scale(1.03,1.03);X.translate(-540,-960);
  X.fillStyle='#16204a';X.beginPath();X.moveTo(0,1000);X.lineTo(300,860);X.lineTo(560,980);X.lineTo(820,900);X.lineTo(1100,1040);X.lineTo(1100,1400);X.lineTo(0,1400);X.fill();
  const sl=.33,Y=x=>1120+x*Math.tan(sl);X.fillStyle=LG(0,1000,0,1920,'#3c4632','#1c2420','#0c1016');X.beginPath();X.moveTo(-60,Y(-60));X.lineTo(W+60,Y(W+60));X.lineTo(W+60,H+60);X.lineTo(-60,H+60);X.fill();
  const sp=t*760;for(let k=0;k<13;k++){const x=((k*110-sp)%1430+1430)%1430-170;X.save();X.translate(x,Y(x)-2);X.rotate(sl);X.fillStyle='#2e190f';X.beginPath();X.ellipse(0,4,30,24,0,0,7);X.fill();X.fillStyle='#a9683a';X.beginPath();X.arc(0,0,22,0,7);X.fill();X.strokeStyle='#5f351b';X.lineWidth=4;for(const r of[7,14]){X.beginPath();X.arc(0,0,r,0,7);X.stroke()}X.fillStyle='rgba(255,236,170,.55)';X.beginPath();X.ellipse(-6,-13,10,4,0,0,7);X.fill();X.restore()}
  for(let k=0;k<30;k++){const d=rnd(k+4),x=((rnd(k+60)*1500-t*(500+d*900))%1500+1500)%1500-200,y=Y(x)+50+d*560;X.strokeStyle='rgba(120,140,90,.5)';X.lineWidth=3+d*4;for(let q=-1;q<2;q++){X.beginPath();X.moveTo(x+q*8,y);X.lineTo(x+q*16-14,y-22-d*26);X.stroke()}}
  const s=lerp(1.12,1.72,z*z),x=lerp(330,560,out(z*1.2));
  for(let k=0;k<14;k++){const p=(t*1.9+k/14)%1,q=(90+p*300)*s*.8;X.globalAlpha=(1-p)*.55;const a=x-200*s-p*420;X.drawImage(dustS,a-q/2,Y(a)-q*.55,q,q)}X.globalAlpha=1;
  ship(x,Y(x)-44*s,s,{rot:sl+Math.sin(t*13)*.012,t,night:1,crew:1,lamp:1});
  for(let k=0;k<26;k++){const p=(t*2.3+rnd(k))%1,a=x+(rnd(k+20)-.6)*500*s;X.fillStyle='#ffcf70';X.globalAlpha=1-p;X.beginPath();X.arc(a-p*260,Y(a)-p*150*rnd(k+9)+p*p*120,5*(1-p)+1,0,7);X.fill()}X.globalAlpha=1;
  X.restore();top_();tag('İSTANBUL, 1453','rgba(10,8,28,.8)',9);text(['GEMİLERİNİ {g|DAĞDAN}','YÜRÜTÜR MÜYDÜN?'],430,134,9)}
// ---------- 2: zincir ----------
function harbor(t,o={}){const dy=o.dy||0;
  fill(LG(0,0,0,1050,'#232a5c','#8a4a78','#f0906a','#ffd08a'));X.fillStyle=RG(760,930,420,'rgba(255,240,190,.95)','rgba(255,190,110,.4)','rgba(255,150,90,0)');X.fillRect(300,500,900,900);
  dome(300,800,92,'#6a3a62');dome(640,850,54,'#7a4468');X.fillStyle='#62365c';X.fillRect(0,880,W,120);
  walls(1010,.72,['#a77a78','#6e4760','#8d5f68'],{x:-40,lit:1});water(1005,'#c8746a','#1d3a66',t,'#ffd9a0')}
function chainS(t){const u=t-T1,k=out(u/1.3);X.save();const z=lerp(1.5,1,k);X.translate(540,1330);X.scale(z,z);X.translate(-540+(1-k)*260,-1330);harbor(t);
  chain(1290,t,{sag:96});X.restore();
  fill(LG(0,1500,0,H,'rgba(10,8,28,0)','rgba(10,8,28,.6)'),0,1500,W,420);top_();
  if(t<TK){if(t<Q(1,0)-.05)text(['ÖNÜNDE {g|DEV BİR ZİNCİR}'],400,118,t-S(1)+.05);else{text(['DÜŞMANIN {r|EN ZAYIF}','YERİ: {b|HALİÇ}'],392,118,t-Q(1,0)+.05);
      const a=cl((t-Q(1,0))/.2),b=Math.sin(t*8)*12;X.globalAlpha=a;X.fillStyle='#ffc94d';X.beginPath();X.moveTo(540,1150+b);X.lineTo(490,1070+b);X.lineTo(520,1070+b);X.lineTo(520,960+b);X.lineTo(560,960+b);X.lineTo(560,1070+b);X.lineTo(590,1070+b);X.fill();X.globalAlpha=1}return}
  const q=t-TK;fill('rgba(12,8,30,'+.5*cl(q/.2)+')');text(['ZİNCİR Mİ, {g|DAĞ MI?}'],420,138,q);if(t>Q(2,0)-.05)text(['{g|3 SANİYEN VAR}'],550,84,t-Q(2,0)+.05);
  const btn=(y,s,col,d)=>{if(q<d)return;const p=back((q-d)/.25)*(1+.025*Math.sin(TN*9+y));X.save();X.translate(540,y);X.scale(p,p);X.fillStyle='rgba(0,0,0,.4)';X.beginPath();X.roundRect(-400,-78,800,172,24);X.fill();X.fillStyle=col;X.beginPath();X.roundRect(-400,-90,800,172,24);X.fill();X.strokeStyle='#fff';X.lineWidth=7;X.beginPath();X.roundRect(-388,-78,776,148,16);X.stroke();X.font='100px Anton';X.fillStyle='#fff';X.textAlign='center';X.textBaseline='middle';X.fillText(s,0,2);X.restore()};
  btn(1130,'ZİNCİRİ KIR','#c9222f',.1);btn(1345,'DAĞI AŞ','#2f479f',(Q(2,0)-TK)*.5);
  const n=t-TCN;if(n>=0){const i=Math.min(2,Math.floor(n)),f=n-i;X.save();X.translate(540,805);X.lineWidth=26;X.strokeStyle='rgba(255,255,255,.22)';X.beginPath();X.arc(0,0,160,0,7);X.stroke();X.strokeStyle='#ffc94d';X.lineCap='round';X.beginPath();X.arc(0,0,160,-PI/2,-PI/2+2*PI*(1-cl(n/3)));X.stroke();const s=lerp(1.5,1,out(f/.22));X.scale(s,s);X.font='215px Anton';X.fillStyle='#fff';X.textAlign='center';X.textBaseline='middle';X.fillText(3-i,0,4);X.restore()}}
// ---------- 3: carpma ----------
function crash(t){const th=Q(3,0)+.45,u=t-th,im=u>0?Math.exp(-u*3)*Math.sin(u*16):0;X.save();X.translate(540+im*26,960+Math.abs(im)*18);X.scale(1.06,1.06);X.translate(-540,-960);harbor(t);
  const fire=t>Q(3,1)-.3;
  ship(880,1180,.5,{t,oars:1,sail:1,flip:1,rot:.02*Math.sin(t*2)});
  const x=u<0?lerp(-380,370,ss(TA,th,t)*.55+.45*Math.pow(cl((t-TA)/(th-TA)),3)):370-out(u/1.4)*150;
  ship(x,1330,1.05,{t:u<0?t*1.5:t*.3,oars:u<0,crew:1,rot:u>0?-.13*Math.exp(-u*1.2)*Math.cos(u*5)+(fire?.06:0):-.02});
  chain(1395,t,{sag:60,px:690,push:u>0?60*Math.exp(-u*2)*Math.cos(u*10):0});
  if(u>0&&u<1)for(let k=0;k<40;k++){const a=rnd(k+5)*PI*2,v=200+rnd(k+70)*620,p=u;X.globalAlpha=1-p;X.fillStyle=k%3?'#ffe9b0':'#b9794a';X.save();X.translate(770+Math.cos(a)*v*p,1290+Math.sin(a)*v*p+p*p*420);X.rotate(a+u*9);X.fillRect(-10,-4,k%3?10:34,8);X.restore()}X.globalAlpha=1;
  if(fire){for(let k=0;k<46;k++){const t0=Q(3,1)-.3+rnd(k+90)*2.4,p=(t-t0)/.75;if(p<0||p>1)continue;const x0=rnd(k+11)*W,x1=rnd(k+31)*W*.9,y1=1160+rnd(k+51)*300,f=q=>[lerp(x0,x1,q),lerp(850,y1,q)-Math.sin(q*PI)*170],[a,b]=f(p),[c,d]=f(Math.max(0,p-.08));X.strokeStyle='#ffb648';X.lineWidth=8;X.lineCap='round';X.beginPath();X.moveTo(a,b);X.lineTo(c,d);X.stroke();X.fillStyle='#fff2b8';X.beginPath();X.arc(a,b,8,0,7);X.fill()}
    X.globalCompositeOperation='lighter';for(let k=0;k<34;k++){const p=(t*1.3+rnd(k))%1,a=x-230+rnd(k+8)*420,g=cl((t-Q(3,1))/1),r=(70*(1-p)+14)*g;X.fillStyle=RG(a,1230-p*260,r+1,'rgba(255,210,90,.75)','rgba(240,90,30,.4)','rgba(160,20,10,0)');X.fillRect(a-r,1230-p*260-r,r*2,r*2)}X.globalCompositeOperation='source-over'}
  X.restore();top_();tag('1. YOL: ZİNCİR','#c9222f',t-TA);
  if(t<Q(3,0)-.05)text(['{r|ZİNCİRE} YÜKLENDİN'],405,120,t-S(3)+.05,{fade:Q(3,0)-.05-t});else if(t<Q(3,1)-.05)text(['ZİNCİR','{r|KOPMADI!}'],425,130,t-Q(3,0)-.5,{fade:Q(3,1)-.05-t});else text(['SURLARDAN','{r|ATEŞ YAĞIYOR!}'],400,128,t-Q(3,1)+.05)}
// ---------- 4: gece, tepe ----------
function hill(t){const td=Q(4,1)-.1,dk=ss(td,td+.5,t),zz=lerp(1,1.28,ss(td,TS,t));fill(LG(0,0,0,H,'#070b24','#14204c','#26305a'));stars();moon(190,640,62);
  X.save();X.translate(560,1230);X.scale(zz,zz);X.translate(-560,-1230);
  X.save();X.globalAlpha=.9;X.translate(620,0);walls(1060,.34,['#33406e','#1f2850','#2b3763'],{lit:1});X.restore();dome(900,985,38,'#1f2850');
  const sl=-.24,Y=x=>1490+(x-540)*Math.tan(sl),mv=(t-TB)*52;X.fillStyle=LG(0,1150,0,H,'#2c3a34','#141c20','#080b12');X.beginPath();X.moveTo(-200,Y(-200));X.lineTo(1300,Y(1300));X.lineTo(1300,2300);X.lineTo(-200,2300);X.fill();
  for(let k=0;k<12;k++){const x=((k*118-mv*1)%1416+1416)%1416-150;X.save();X.translate(x,Y(x));X.fillStyle='#1d100c';X.beginPath();X.arc(0,4,25,0,7);X.fill();X.fillStyle='#7d4c2b';X.beginPath();X.arc(0,0,20,0,7);X.fill();X.fillStyle='rgba(200,220,255,.5)';X.beginPath();X.ellipse(-4,-12,10,4,0,0,7);X.fill();X.restore()}
  const jig=Math.pow(Math.max(0,Math.sin(t*3.4)),3)*12,sx=330+jig,sy=Y(330)-40;ship(sx,sy,.98,{rot:sl,t,night:1,lamp:dk<.5});
  X.strokeStyle='#cdb68c';X.lineWidth=5;for(const q of[0,1]){X.beginPath();X.moveTo(sx+290,sy-170+q*26);X.lineTo(1120,Y(1120)-78+q*20);X.stroke()}
  for(let k=0;k<7;k++){const x=650+k*68+jig;puller(x,Y(x)+(k%2)*16+2,1.12,t*3.4+k*.5,k%2?'#0c0f1c':'#151a2c')}for(let k=0;k<5;k++){const x=20+k*84+jig;puller(x-30,Y(x)+62,1.25,t*3.4+k,'#090c16')}
  X.restore();
  // nobetci feneri
  if(t>td-.2){const a=Math.sin((t-td)*1.5)*.3+2.42;X.save();X.globalCompositeOperation='lighter';X.translate(930,930);X.rotate(a);X.fillStyle=(()=>{const g=X.createLinearGradient(0,0,1100,0);g.addColorStop(0,'rgba(255,226,140,.6)');g.addColorStop(1,'rgba(255,200,100,0)');return g})();X.beginPath();X.moveTo(0,0);X.lineTo(1150,-150);X.lineTo(1150,150);X.fill();X.restore();X.fillStyle='#fff0b8';X.beginPath();X.arc(930,930,13,0,7);X.fill()}
  if(dk>0){const g=X.createRadialGradient(540,1200,260,540,1200,1050);g.addColorStop(0,'rgba(2,3,12,0)');g.addColorStop(1,`rgba(2,3,12,${.88*dk})`);fill(g);const hb=Math.pow(Math.max(0,Math.sin((t-td)*7)),8);X.strokeStyle=`rgba(211,39,58,${hb*.7})`;X.lineWidth=46;X.strokeRect(0,0,W,H)}
  top_();tag('2. YOL: DAĞ','#2f479f',t-TB-.4);
  if(t<Q(4,0)-.05)text(['{g|DAĞI} SEÇTİN'],410,138,t-S(4));else if(t<Q(4,1)-.05)text(['{g|YAĞLI KIZAKLAR}','YÜZLERCE ADAM'],400,120,t-Q(4,0)+.05,{fade:Q(4,1)-.05-t});else text(['BİRİ BAĞIRIRSA','{r|HER ŞEY BİTER}'],400,126,t-Q(4,1)+.05)}
// ---------- 5: sabah ----------
function fleet(t,o={}){fill(LG(0,0,0,1120,'#3b6fb0','#8fc3de','#ffe2a6','#ffc879'));X.fillStyle=RG(300,960,520,'rgba(255,250,220,1)','rgba(255,220,140,.45)','rgba(255,200,110,0)');X.fillRect(-200,400,1100,1100);
  X.fillStyle='#6d9a78';X.beginPath();X.moveTo(0,1060);X.bezierCurveTo(250,860,520,880,700,960);X.bezierCurveTo(840,1010,980,930,1080,900);X.lineTo(1080,1100);X.lineTo(0,1100);X.fill();X.strokeStyle='#c99a5c';X.lineWidth=16;X.beginPath();X.moveTo(330,905);X.quadraticCurveTo(420,980,380,1060);X.stroke();
  water(1050,'#8fd0d6','#1f6a8f',t,'#fffbe0');
  for(const[x,y,s,d]of[[150,1085,.26,.1],[390,1078,.24,.2],[640,1086,.27,.3],[900,1080,.25,.15],[250,1165,.42,.45],[620,1172,.45,.55],[960,1160,.42,.5],[330,1325,.66,.75],[850,1345,.7,.9]]){const k=o.all?1:out((t-Q(5,0)-d*.5)/.9);if(k<=0&&!o.all)continue;ship(x+(1-k)*1100,y+Math.sin(t*1.7+x)*5,s,{t,sail:1,oars:s>.4,crew:s>.7,flip:0})}}
function morning(t){const u=t-TS,k=ss(0,Math.max(.6,Q(5,0)-TS),u);X.save();X.translate(0,(1-k)*-0);fleet(t);
  const y0=lerp(1180,1660,k);fill(LG(0,y0,0,y0+700,'#b7907f','#6e4b55'),0,y0,W,H-y0+10);for(let q=0;q<7;q++){fill('#c39c89',q*170-30,y0-62,92,64)}fill('#8d6767',0,y0+70,W,12);
  const j=t>Q(5,0)+.5?Math.abs(Math.sin((t-Q(5,0))*11))*22:0;for(const[x,s,p]of[[250,3.3,0],[820,3.5,1]]){X.save();X.translate(x,y0+190-(p?j:j*.7));X.scale(s,s);foot(X,BYZ,1,0);X.restore();if(j){X.font='150px Anton';X.textAlign='center';X.lineWidth=18;X.strokeStyle='#2a0f14';X.strokeText('!',x,y0-200-j);X.fillStyle='#ffc94d';X.fillText('!',x,y0-200-j);X.textAlign='start'}}
  X.restore();top_(.7);if(t<Q(5,0)-.05)text(['{g|SABAH OLDU}'],410,140,t-S(5)+.05,{fade:Q(5,0)-.05-t});else text(['GEMİLER','{g|HALİÇ\'TEYDİ!}'],400,148,t-Q(5,0)-.9)}
// ---------- 6: final ----------
function finale(t){const q=t-TF;fleet(t,{all:1});X.fillStyle='#1d1626';X.beginPath();X.moveTo(0,1560);X.bezierCurveTo(300,1430,620,1440,1080,1640);X.lineTo(1080,1920);X.lineTo(0,1920);X.fill();
  // at ustunde sultan silueti
  X.save();X.translate(390,1480);X.scale(1.25,1.25);X.fillStyle=X.strokeStyle='#1d1626';X.lineCap='round';X.lineJoin='round';X.beginPath();X.moveTo(-104,-128);X.bezierCurveTo(-104,-172,-52,-166,-6,-160);X.bezierCurveTo(30,-160,50,-172,72,-182);X.bezierCurveTo(90,-230,110,-262,130,-274);X.lineTo(136,-292);X.lineTo(146,-272);X.bezierCurveTo(168,-262,190,-226,194,-214);X.bezierCurveTo(194,-200,180,-198,170,-206);X.lineTo(146,-216);X.bezierCurveTo(136,-180,116,-130,86,-98);X.bezierCurveTo(30,-78,-20,-96,-56,-86);X.bezierCurveTo(-94,-78,-108,-100,-104,-128);X.fill();
  X.lineWidth=17;for(const[a,b]of[[-88,-92],[-64,-62],[62,60],[80,92]]){X.beginPath();X.moveTo(a,-104);X.lineTo((a+b)/2,-50);X.lineTo(b,22);X.stroke()}X.lineWidth=18;X.beginPath();X.moveTo(-98,-140);X.quadraticCurveTo(-140,-120,-132+Math.sin(t*2)*5,-50);X.stroke();
  X.beginPath();X.moveTo(-34,-150);X.bezierCurveTo(-46,-210,-30,-254,-16,-262);X.lineTo(20,-262);X.bezierCurveTo(36,-240,34,-190,28,-150);X.fill();X.beginPath();X.ellipse(4,-288,18,22,0,0,7);X.fill();X.beginPath();X.ellipse(2,-314,36,25,0,0,7);X.fill();X.beginPath();X.ellipse(2,-336,15,13,0,0,7);X.fill();X.lineWidth=15;X.beginPath();X.moveTo(18,-246);X.lineTo(62,-236);X.lineTo(118,-262);X.stroke();X.lineWidth=12;X.beginPath();X.moveTo(4,-156);X.lineTo(26,-110);X.lineTo(18,-70);X.stroke();X.restore();
  banner(150,1492,2.3,RED,t,1);top_(.75);const c=Q(6,0)-.05;
  if(t<c)text(['FATİH BUNU','{g|GERÇEKTEN YAPTI}'],400,128,q);
  else{fill('rgba(12,8,30,'+.5*cl((t-c)/.2)+')');text(['SEN OLSAN','{g|DENER MİYDİN?}'],410,142,t-c);
    [['DENERDİM','#23803f',300],['ASLA','#c9222f',780]].forEach(([s,col,x],i)=>{const d=t-c-.3-i*.2;if(d<0)return;const p=back(d/.22);X.save();X.translate(x,900);X.scale(p,p);X.fillStyle=col;X.beginPath();X.roundRect(-220,-90,440,180,22);X.fill();X.strokeStyle='#fff';X.lineWidth=7;X.beginPath();X.roundRect(-208,-78,416,156,14);X.stroke();X.font='100px Anton';X.fillStyle='#fff';X.textAlign='center';X.textBaseline='middle';X.fillText(s,0,4);X.restore()});
    text(['{g|YORUMA YAZ}, ABONE OL'],1170,86,t-c-.9)}}
const buf=document.createElement('canvas');buf.width=W;buf.height=H;const bx=buf.getContext('2d');
function slash(t,from,to){const q=(t-TB)/.55;from(TB-.001);bx.drawImage(cv,0,0);X.setTransform(1,0,0,1,0,0);to(t);X.setTransform(1,0,0,1,0,0);const k=q<.3?0:Math.pow((q-.3)/.7,2);
  for(const m of[-1,1]){X.save();X.translate(m*k*950,m*k*1400);X.beginPath();if(m<0){X.moveTo(-50,-50);X.lineTo(W+50,-50);X.lineTo(W+50,560);X.lineTo(-50,1360)}else{X.moveTo(-50,1360);X.lineTo(W+50,560);X.lineTo(W+50,H+50);X.lineTo(-50,H+50)}X.closePath();X.clip();X.drawImage(buf,0,0);X.restore()}
  const s=cl(q/.3);if(q<.6){X.globalAlpha=1-cl((q-.3)/.3);X.strokeStyle='#fff';X.lineWidth=18*(1-cl((q-.3)/.3))+3;X.beginPath();X.moveTo(-50,1360);X.lineTo(lerp(-50,W+50,s),lerp(1360,560,s));X.stroke();X.globalAlpha=1}}
function draw(t){TN=t;X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';X.textAlign='start';X.textBaseline='alphabetic';fill('#000');
  if(t<T1)hook(t);else if(t<TA)chainS(t);else if(t<TB)crash(t);else if(t<TB+.55)slash(t,crash,hill);else if(t<TS)hill(t);else if(t<TF)morning(t);else finale(t);
  for(const c of[T1,TA,TS,TF]){const f=t-c;if(f>=0&&f<.13){X.setTransform(1,0,0,1,0,0);X.globalAlpha=(1-f/.13)*.7;fill('#fff3da');X.globalAlpha=1}}}
window.shot=(t,q=.93)=>{draw(t);return cv.toDataURL('image/jpeg',q)};
window.ready=(async()=>{await document.fonts.load('100px Anton');try{C=await(await fetch('zaman.json')).json()}catch(e){}cues();mkDust();return true})();
