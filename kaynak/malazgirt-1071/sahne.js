// ---------- zaman isaretleri (sesten gelir) ----------
let C={s:[.15,4.6,12.2,17.3,18.9,23.1,27.5,31,34.2],e:[4.4,9,17,18.6,22.9,27.2,30.8,34,37],k:[[2],[1.2,3.2],[1,3.2],[],[2],[2.2],[],[],[2]],D:39};
const S=i=>C.s[i],E_=i=>C.e[i],Q=(i,j)=>C.s[i]+(C.k[i][j]??0);
let TM,TASK,TCNT,TA,TB,TR,TF,TC;
function cues(){TM=E_(0)+.1;TASK=Q(1,0)-.05;TCNT=E_(1)+.1;TA=TCNT+3.1;TB=S(3)-.1;TR=S(6)-.12;TF=S(7)-.1;TC=S(8)-.1}
// ---------- yandan at, saga kosar ----------
function sideHorse(c,ph,P,o={}){
  const co=o.white?['#fffaf0','#d8cbb6','#a99a84']:o.dark?['#4b3a3c','#2b2024','#150e11']:['#9a5c34','#6b3a1d','#3d1e0d'];
  const bob=Math.sin(ph*1)*7,g=(x0,y0,x1,y1,...a)=>{const q=c.createLinearGradient(x0,y0,x1,y1);a.forEach((v,i)=>q.addColorStop(i/(a.length-1),v));return q};
  const leg=(x,y,off,front,far)=>{const p=ph+off,a=(front?.25:-.12)+Math.sin(p)*.85,b=front?-(.35+Math.max(0,Math.cos(p))*1.25):(.35+Math.max(0,Math.cos(p))*1.05),L1=50,L2=54;
    const kx=x+Math.sin(a)*L1,ky=y+Math.cos(a)*L1,a2=a+(front?b:-b),fx=kx+Math.sin(a2)*L2,fy=ky+Math.cos(a2)*L2;
    c.strokeStyle=far?co[2]:co[1];c.lineCap='round';c.lineJoin='round';c.lineWidth=20;c.beginPath();c.moveTo(x,y);c.lineTo(kx,ky);c.stroke();c.lineWidth=11;c.beginPath();c.moveTo(kx,ky);c.lineTo(fx,fy);c.stroke();
    c.strokeStyle='#1c1214';c.lineWidth=12;c.beginPath();c.moveTo(lerp(kx,fx,.9),lerp(ky,fy,.9));c.lineTo(fx,fy);c.stroke()};
  c.save();c.translate(0,bob);c.rotate(Math.sin(ph+.8)*.045);
  leg(62,-104,2.5,true,true);leg(-70,-106,.55,false,true);
  c.strokeStyle=co[2];c.lineWidth=19;c.lineCap='round';c.beginPath();c.moveTo(-98,-140);c.bezierCurveTo(-135,-160,-160,-130+Math.sin(ph)*12,-196,-128+Math.sin(ph+1)*20);c.stroke();
  c.fillStyle=g(0,-175,0,-75,co[0],co[1],co[2]);c.beginPath();c.moveTo(-104,-128);c.bezierCurveTo(-104,-172,-52,-166,-6,-160);c.bezierCurveTo(30,-160,58,-172,80,-168);c.bezierCurveTo(100,-150,98,-108,74,-92);c.bezierCurveTo(30,-78,-20,-96,-56,-86);c.bezierCurveTo(-94,-78,-108,-100,-104,-128);c.fill();
  // boyun + kafa
  const n=Math.sin(ph+.5)*.07;c.save();c.translate(72,-148);c.rotate(n);c.fillStyle=g(0,-90,40,20,co[0],co[1]);c.beginPath();c.moveTo(-34,-8);c.bezierCurveTo(-4,-40,26,-74,50,-92);c.lineTo(58,-106);c.lineTo(68,-90);c.bezierCurveTo(88,-82,112,-54,120,-42);c.bezierCurveTo(122,-28,106,-24,96,-32);c.bezierCurveTo(82,-44,74,-46,64,-46);c.bezierCurveTo(54,-20,40,10,22,40);c.lineTo(-20,34);c.fill();
  c.fillStyle='#120b0c';c.beginPath();c.arc(80,-69,4,0,7);c.fill();c.beginPath();c.arc(113,-38,2.6,0,7);c.fill();
  c.fillStyle=co[2];c.beginPath();c.moveTo(52,-100);for(let i=0;i<=6;i++){const u=i/6;c.lineTo(lerp(44,-36,u)-20-Math.sin(ph*1.3+i)*7,lerp(-96,-12,u)-14)}c.lineTo(-30,-8);c.bezierCurveTo(0,-40,26,-70,52,-92);c.fill();
  c.strokeStyle=P.a;c.lineWidth=4;c.beginPath();c.moveTo(64,-88);c.lineTo(70,-48);c.moveTo(100,-60);c.lineTo(90,-38);c.moveTo(92,-42);c.quadraticCurveTo(40,-20,-30,-26);c.stroke();c.restore();
  // eyer ortusu
  c.fillStyle=g(0,-170,0,-92,P.m,P.d);c.beginPath();c.moveTo(-52,-164);c.lineTo(34,-162);c.lineTo(42,-98);c.lineTo(-8,-88);c.lineTo(-58,-96);c.fill();c.strokeStyle=P.a;c.lineWidth=5;c.beginPath();c.moveTo(42,-98);c.lineTo(-8,-88);c.lineTo(-58,-96);c.stroke();
  leg(74,-110,3.1,true,false);leg(-78,-112,0,false,false);
  rider(c,ph,P,o);c.restore();
}
function rider(c,ph,P,o){
  c.save();c.translate(-6,-160+Math.sin(ph+2)*4);const lin=(a,b)=>{const q=c.createLinearGradient(-26,0,30,0);q.addColorStop(0,a);q.addColorStop(1,b);return q};
  c.strokeStyle='#2a1816';c.lineWidth=17;c.lineCap='round';c.lineJoin='round';c.beginPath();c.moveTo(6,-4);c.lineTo(34,30);c.lineTo(20,66);c.stroke();c.lineWidth=13;c.beginPath();c.moveTo(20,66);c.lineTo(36,70);c.stroke();
  if(o.crown){c.fillStyle=P.d;c.beginPath();c.moveTo(-14,-86);c.bezierCurveTo(-60,-70,-92,-40+Math.sin(ph)*10,-128,-34+Math.sin(ph+1)*16);c.bezierCurveTo(-104,-8,-60,0,-20,-6);c.fill();c.strokeStyle=P.a;c.lineWidth=5;c.beginPath();c.moveTo(-128,-34+Math.sin(ph+1)*16);c.bezierCurveTo(-104,-8,-60,0,-20,-6);c.stroke()}
  c.fillStyle=lin(P.d,P.m);c.beginPath();c.moveTo(-30,16);c.bezierCurveTo(-34,-20,-26,-60,-18,-88);c.lineTo(20,-88);c.bezierCurveTo(28,-60,28,-20,30,14);c.closePath();c.fill();
  c.fillStyle=P.a;c.fillRect(-29,-22,58,9);
  c.fillStyle='#c98f66';c.fillRect(-7,-100,14,16);
  const back=o.shoot;c.save();c.translate(0,-114);if(back)c.scale(-1,1);
  c.fillStyle='#d39a70';c.beginPath();c.moveTo(-15,-12);c.bezierCurveTo(-16,12,-4,22,8,18);c.bezierCurveTo(16,14,16,6,22,2);c.lineTo(16,-6);c.lineTo(16,-16);c.fill();c.fillStyle='#26130c';c.beginPath();c.arc(10,-5,2.6,0,7);c.fill();
  c.strokeStyle='#26130c';c.lineWidth=4;c.beginPath();c.moveTo(5,-12);c.lineTo(15,-11);c.stroke();
  if(o.crown){c.fillStyle='#4a2a18';c.beginPath();c.moveTo(-16,-14);c.bezierCurveTo(-20,8,-12,18,-4,18);c.lineTo(-6,-14);c.fill();c.beginPath();c.moveTo(-4,10);c.quadraticCurveTo(8,28,14,12);c.lineTo(4,8);c.fill();c.fillStyle='#ffd45e';c.beginPath();c.moveTo(-18,-12);c.lineTo(-21,-36);c.lineTo(-10,-24);c.lineTo(0,-42);c.lineTo(9,-24);c.lineTo(20,-36);c.lineTo(18,-12);c.fill();c.fillStyle='#d3273a';c.beginPath();c.arc(0,-20,4,0,7);c.fill()}
  else if(P===SEL){c.strokeStyle='#26130c';c.lineWidth=4;c.beginPath();c.moveTo(6,8);c.quadraticCurveTo(14,8,17,14);c.stroke();c.fillStyle='#e9eef2';c.beginPath();c.moveTo(-18,-12);c.quadraticCurveTo(-12,-30,0,-46);c.quadraticCurveTo(12,-30,18,-12);c.fill();c.fillStyle='#8a97a5';c.beginPath();c.moveTo(-18,-12);c.quadraticCurveTo(-12,-30,0,-46);c.quadraticCurveTo(-4,-26,-4,-12);c.fill();c.fillStyle=P.a;c.fillRect(-19,-15,38,6);c.fillStyle='#d3273a';c.beginPath();c.moveTo(0,-44);c.quadraticCurveTo(-14,-60,-34,-52);c.quadraticCurveTo(-16,-48,0,-40);c.fill()}
  else{c.fillStyle='#dfe4ea';c.beginPath();c.arc(0,-12,18,PI,0);c.fill();c.fillStyle=P.a;c.fillRect(-19,-15,38,6)}
  c.restore();
  if(back){ // geriye ok atan suvari
    const d=.5+.5*Math.sin(ph*.5+(o.sd||0));c.strokeStyle=P.m;c.lineWidth=15;c.beginPath();c.moveTo(-10,-78);c.lineTo(-62,-88);c.stroke();c.fillStyle='#d39a70';c.beginPath();c.arc(-66,-88,8,0,7);c.fill();
    c.strokeStyle='#7a4316';c.lineWidth=7;c.beginPath();c.moveTo(-50,-150);c.quadraticCurveTo(-92,-118,-70,-88);c.quadraticCurveTo(-92,-58,-50,-28);c.stroke();const px=lerp(-46,8,d);c.strokeStyle='#fff3da';c.lineWidth=2.5;c.beginPath();c.moveTo(-50,-150);c.lineTo(px,-88);c.lineTo(-50,-28);c.stroke();
    c.strokeStyle='#f6ead0';c.lineWidth=4;c.beginPath();c.moveTo(px,-88);c.lineTo(px-88,-88);c.stroke();c.fillStyle='#e9eef2';c.beginPath();c.moveTo(px-104,-88);c.lineTo(px-86,-95);c.lineTo(px-86,-81);c.fill();
    c.strokeStyle=P.d;c.lineWidth=15;c.beginPath();c.moveTo(12,-78);c.lineTo(34,-66);c.lineTo(px+6,-86);c.stroke();c.fillStyle='#d39a70';c.beginPath();c.arc(px+4,-87,8,0,7);c.fill()}
  else{const a=-.5+Math.sin(ph*.5)*.12;c.save();c.translate(10,-76);c.rotate(a);c.strokeStyle=P.m;c.lineWidth=16;c.beginPath();c.moveTo(0,0);c.lineTo(44,-20);c.stroke();c.translate(48,-22);c.rotate(-.35);c.fillStyle='#d39a70';c.beginPath();c.arc(0,0,9,0,7);c.fill();c.fillStyle='#ffd45e';c.fillRect(-5,-15,8,30);const q=c.createLinearGradient(0,-6,0,6);q.addColorStop(0,'#fff');q.addColorStop(1,'#93a0b2');c.fillStyle=q;c.beginPath();c.moveTo(4,-6);c.lineTo(108,-4);c.lineTo(124,0);c.lineTo(108,5);c.lineTo(4,6);c.fill();c.restore()}
  c.restore()
}
// ---------- sahne 1: kovalamaca ----------
function ridge(y,a,sd,sp,col,t){X.fillStyle=col;X.beginPath();X.moveTo(0,y+400);for(let x=0;x<=W;x+=12){const u=x+t*sp+sd*999;X.lineTo(x,y-a*(.6*Math.sin(u/211)+.3*Math.sin(u/83+sd)+.14*Math.sin(u/37)))}X.lineTo(W,y+400);X.fill()}
function hook(t){
  const z=t/TM;let g=X.createLinearGradient(0,0,0,1250);g.addColorStop(0,'#1d1640');g.addColorStop(.35,'#6a2a63');g.addColorStop(.66,'#e2584a');g.addColorStop(1,'#ffc163');X.fillStyle=g;X.fillRect(0,0,W,1300);
  g=X.createRadialGradient(300,1010,40,300,1010,560);g.addColorStop(0,'#fff3c4');g.addColorStop(.24,'#ffdc85');g.addColorStop(.26,'rgba(255,190,100,.5)');g.addColorStop(1,'rgba(255,130,80,0)');X.fillStyle=g;X.fillRect(0,300,W,1000);
  // Suphan: karli zirve
  X.fillStyle='#7c3560';X.beginPath();X.moveTo(300,1120);X.lineTo(640,850);X.lineTo(720,800);X.lineTo(790,812);X.lineTo(870,870);X.lineTo(1160,1120);X.fill();X.fillStyle='#ffd9c4';X.beginPath();X.moveTo(640,850);X.lineTo(720,800);X.lineTo(790,812);X.lineTo(870,870);X.lineTo(822,872);X.lineTo(792,850);X.lineTo(752,884);X.lineTo(712,848);X.lineTo(684,872);X.fill();
  ridge(1130,46,1,40,'#5f2a50',t);ridge(1200,34,2,110,'#47203f',t);
  g=X.createLinearGradient(0,1200,0,1920);g.addColorStop(0,'#a8683f');g.addColorStop(.4,'#7c4a34');g.addColorStop(1,'#2f1a24');X.fillStyle=g;X.fillRect(0,1225,W,700);
  for(let k=0;k<70;k++){const d=rnd(k+5),y=1245+d*d*660,s=.25+d*1.5,x=((rnd(k+77)*1500-t*(260+d*1250))%1500+1500)%1500-200;X.fillStyle=`rgba(${60+d*20},${30+d*10},35,.55)`;X.beginPath();X.ellipse(x,y,46*s,6*s,0,0,7);X.fill();if(k%3==0){X.strokeStyle='#c98d4e';X.lineWidth=3*s;for(let q=-2;q<3;q++){X.beginPath();X.moveTo(x+q*5*s,y);X.lineTo(x+q*11*s-7*s,y-24*s);X.stroke()}}}
  const R=(x,y,s,P,o,sd)=>{X.fillStyle='rgba(25,10,20,.45)';X.beginPath();X.ellipse(x-10*s,y+6,130*s,15*s,0,0,7);X.fill();for(let k=0;k<5;k++){const p=(t*1.7+k*.2+sd)%1;X.globalAlpha=(1-p)*.6;const q=(60+p*170)*s;X.drawImage(dustS,x-90*s-p*230*s-q/2,y-q*.6-p*26*s,q,q)}X.globalAlpha=1;X.save();X.translate(x,y);X.scale(s,s);sideHorse(X,t*11.5+sd*9,P,o);X.restore()};
  for(let k=0;k<7;k++)R(((k*190+t*22+40)%1330)-110,1262+(k%2)*14,.42,SEL,{shoot:k%2,dark:k%3==1,sd:k},k*.37);
  R(300+z*50,1400,.92,SEL,{shoot:1,dark:1,sd:1},.2);R(820+z*70,1440,1.08,SEL,{shoot:1,sd:3},.55);R(500+z*110,1560,1.42,SEL,{shoot:1,white:0,sd:5},.8);
  // geriye ucan oklar
  for(let k=0;k<9;k++){const p=((t*1.15+rnd(k+3))%1),x=lerp(820,-160,p)+rnd(k)*160,y=1180+rnd(k+9)*250-Math.sin(p*PI)*150;X.strokeStyle='#fbeacb';X.lineWidth=5;X.save();X.translate(x,y);X.rotate(-Math.cos(p*PI)*-.35);X.beginPath();X.moveTo(0,0);X.lineTo(70,0);X.stroke();X.restore()}
  R(lerp(-190,255,out(t/1.6))+Math.sin(t*2)*8,1850,2.05,BYZ,{white:1,crown:1},.1);
  g=X.createLinearGradient(0,0,0,700);g.addColorStop(0,'rgba(18,8,32,.7)');g.addColorStop(1,'rgba(18,8,32,0)');X.fillStyle=g;X.fillRect(0,0,W,700);
  text(['YIL {g|1071}, MALAZGİRT.'],290,104,9);
  text(['SEN {p|BİZANS İMPARATORUSUN}','VE {t|TÜRKLER KAÇIYOR!}'],448,104,t-Q(0,0)+.05);
}
// ---------- kusbakisi savas ----------
const ps=y=>1,U=[];
function block(g,team,kind,cx,y0,cols,rows,dx,dy){for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){const i=U.length;U.push({i,g,team,kind,hx:cx+(c-(cols-1)/2)*dx+(rnd(i)-.5)*9+(r%2)*dx*.3,hy:y0+r*dy+(rnd(i+500)-.5)*7,r,c,s:rnd(i+900),s2:rnd(i+1700)})}}
block('C','B','f',0,-90,13,5,34,42);block('L','B','h',-350,-80,5,4,42,54);block('R','B','h',350,-80,5,4,42,54);block('D','D','f',0,330,17,3,36,42);
U.push({i:9000,g:'K',team:'K',kind:'k',hx:0,hy:215,r:0,c:0,s:.5,s2:.5});
block('S0','S','h',0,-560,9,4,50,56);block('S1','S','h',-360,-500,6,4,48,56);block('S2','S','h',360,-500,6,4,48,56);
const nn={};U.forEach(u=>{u.n=nn[u.g]=(nn[u.g]||0)+1});
const wob=(u,t,a)=>[Math.sin(t*1.7+u.s*6.3)*a,Math.cos(t*1.3+u.s2*6.3)*a];
// ordunun yol boyunca ilerleyisi
function go(t){let d=0;const m=[[TM,TASK,250],[TASK,TA,42],[TA,TA+(E_(2)-TA)*.55,190]];for(const[a,b,v]of m)d+=cl(t-a,0,Math.max(0,b-a))*v;return d}
const baseY=t=>2500-go(t);
function chase(u,t){const y=baseY(t),w=wob(u,t,u.team==='S'?16:4),lag=u.team==='S'?-Math.sin(t*.9+u.s*3)*14:0;return{x:800+u.hx*(1+(u.team==='S'?.05*Math.sin(t+u.s):0))+w[0],y:y+u.hy+w[1]+lag,b:1,dead:0}}
function trap(u,t){ // devam etti: hilal kapanir
  const t1=Q(2,0),t2=Q(2,1),te=E_(2),p=chase(u,t),cy=baseY(te)+60;
  if(u.team==='S'){const k=ss(t1-.1+u.s*.35,te-.25+u.s*.2,t);let a;if(u.g==='S0')a=-PI/2+((u.n-1)/35-.5)*1.7;else{const m=u.g==='S1'?-1:1;a=-PI/2+m*lerp(.75,3.1,(u.n-1)/23)}
    const rr=1+.15*(u.n%2),tx=800+Math.cos(a)*455*rr,ty=cy+Math.sin(a)*400*rr,m=u.g==='S1'?-1:u.g==='S2'?1:0;p.x=lerp(p.x,tx,k)+Math.sin(k*PI)*m*170;p.y=lerp(p.y,ty,k);p.b=t<t1+u.s*.3?1:(Math.sin(a)>.35&&k>.75?1:0)}
  else{const k=ss(t2-.3,te,t);p.x=lerp(p.x,800+(p.x-800)*.72,k);p.y=lerp(p.y,cy+(p.y-cy)*.72-20,k);if(u.team!=='K'&&u.s2<.3){const d=t1+.8+u.s2*7;if(t>d)p.dead=cl((t-d)/.45)}}
  return p}
function night(u,t){ // geri dondu: karisiklik
  const t0=TB+.35,t1=Q(4,0),t2=S(5),t3=Q(5,0),te=TR,y0=baseY(TA)-0,w=wob(u,t,4);
  let x=800+u.hx,y=y0+u.hy,b=0,dead=0;
  if(u.team==='S'){const k=ss(t3-.35+u.s*.3,te-.1+u.s*.2,t);y-=330;x+=w[0]*3;y+=w[1]*3;b=t<t3-.3?1:0;
    const cy=y0+260;let a=u.g==='S0'?-PI/2+((u.n-1)/35-.5)*1.7:-PI/2+(u.g==='S1'?-1:1)*lerp(.75,2.7,(u.n-1)/23);const rr=1+.16*(u.n%2);x=lerp(x,800+Math.cos(a)*400*rr,k)+Math.sin(k*PI)*(u.g==='S1'?-150:u.g==='S2'?150:0);y=lerp(y,cy+Math.sin(a)*330*rr,k);if(Math.sin(a)>.35&&k>.8)b=1;return{x,y,b,dead:0}}
  const d=cl(t-t0,0,Math.max(0,t3-t0))*46;y+=d;
  if(u.g==='D'){const k=cl(t-(t2+.1+u.s*.25),0,9);y+=k*k*150+k*90;return{x:x+w[0],y,b:0,dead:0}}
  if(u.g==='R'||(u.g==='C'&&u.c>8)){const q=ss(t0+.3,t1,t)*(1-ss(t1,t1+.5,t));x+=Math.sin(t*2.6+u.s*7)*46*q;y+=Math.cos(t*2.1+u.s2*7)*40*q;b=Math.sin(t*2.6+u.s*7)>.2&&q>.3?1:0;
    const k=cl(t-(t1+.1+u.s*.7),0,9);x+=k*k*34*(u.s+.35)+k*20;y+=k*k*56+k*46;if(k>0)b=0}
  else if(u.g==='L'){const k=cl(t-(t1+.9+u.s*.6),0,9);x-=k*k*22*(u.s+.3);y+=k*30}
  if(u.g==='C'||u.g==='K'){const k=ss(t3,te,t),cy=y0+260;x=lerp(x,800+(x-800)*.75,k);y=lerp(y,cy+(y-cy)*.6,k);b=t>t3+.35&&u.g==='C'&&u.r<3?1:b}
  return{x:x+w[0],y:y+w[1],b,dead}}
function world(t,pos,c,o={}){
  X.save();cam(c[0]+(o.sx||0),c[1]+(o.sy||0),c[2]);X.drawImage(img.yer,0,0);X.save();X.translate(0,6400);X.scale(1,-1);X.drawImage(img.yer,0,0);X.restore();
  const L=U.map(u=>{const p=pos(u,t),q=pos(u,t-1/30);return[u,p,Math.hypot(p.x-q.x,p.y-q.y)*30]}).sort((a,b)=>a[1].y-b[1].y);
  X.fillStyle='rgba(30,16,30,.38)';for(const[u,p]of L){if(p.dead>=1)continue;const w=u.kind==='f'?22:28;X.beginPath();X.ellipse(p.x-w*.5,p.y+1,w,w*.3,0,0,7);X.fill()}
  const lights=[],qs=[];
  for(const[u,p,v]of L){const mv=v>16,Z=SP[(u.kind==='k'?'K':u.team+u.kind)+p.b],fr=mv?Math.floor(t*(u.kind==='f'?8:11)+u.s*4)%4:0;
    if(mv&&(u.kind!=='f'||u.i%3==0))for(let k=0;k<2;k++){const ph=(t*1.6+u.s+k*.5)%1;X.globalAlpha=(1-ph)*.5*cl(v/160)*(o.night?.5:1);const z=30+ph*74;X.drawImage(dustS,p.x-z/2+(u.s2-.5)*30,p.y-z*.65+(p.b?ph*36:-ph*36),z,z)}X.globalAlpha=1;
    X.save();X.translate(p.x,p.y);X.scale(1.04,1.04);if(p.dead){if(p.dead>=1)X.globalAlpha=.55;X.rotate((u.s>.5?1:-1)*p.dead*1.5);X.scale(1,1-.35*p.dead)}
    X.drawImage(Z[fr],-Z.w/2,-Z.h+6,Z.w,Z.h);X.restore();
    if(u.g==='C'&&u.r===2&&(u.c===2||u.c===10)&&!p.dead)banner(p.x,p.y,1,BYZ,TN,u.i);if(u.g==='S0'&&u.r===2&&(u.c===1||u.c===7))banner(p.x,p.y,1,SEL,TN,u.i);if(u.g==='D'&&u.r===1&&u.c===8)banner(p.x,p.y,1.1,DUK,TN,3);
    if(u.g==='K')banner(p.x-34,p.y-4,1.4,BYZ,TN,1);
    if(o.night&&(u.kind==='k'||(u.i%(u.team==='S'?7:6)===0)))lights.push([p.x+15,p.y-96,u.kind==='k'?1.5:1,u.s]);
    if(o.q&&u.g==='R'&&u.i%3==0)qs.push([u,p]);
  }
  (o.arrows||[]).forEach(a=>{const p=(t-a.t)/a.d;if(p<0||p>1.9)return;const f=q=>{q=cl(q);return[lerp(a.x0,a.x1,q),lerp(a.y0,a.y1,q)-Math.sin(q*PI)*a.h]};const A=f(p),B=f(Math.max(0,Math.min(p,1)-.055));X.globalAlpha=p>1?1-(p-1)/.9:1;X.strokeStyle='#1d1014';X.lineWidth=5;X.lineCap='round';X.beginPath();X.moveTo(...A);X.lineTo(...B);X.stroke();X.strokeStyle='#f4ead6';X.beginPath();X.moveTo(...B);X.lineTo(lerp(B[0],A[0],.25),lerp(B[1],A[1],.25));X.stroke();X.globalAlpha=1});
  X.restore();
  // isik: gun batimi -> gece
  X.save();X.globalCompositeOperation='multiply';X.fillStyle=o.night?'#56669f':o.dusk||'#fff';X.fillRect(0,0,W,H);X.restore();
  if(o.night){X.save();X.globalCompositeOperation='lighter';cam(...c);for(const[x,y,s,r]of lights){const f=s*(1+.1*Math.sin(TN*13+r*30));let g=X.createRadialGradient(x,y,2,x,y+20,150*f);g.addColorStop(0,'rgba(255,170,70,.42)');g.addColorStop(.25,'rgba(230,110,40,.17)');g.addColorStop(1,'rgba(160,50,20,0)');X.fillStyle=g;X.fillRect(x-160*f,y-160*f,320*f,340*f)}X.restore();
    X.save();cam(...c);for(const[x,y,s,r]of lights){X.fillStyle='#ffb23e';X.beginPath();X.ellipse(x,y+Math.sin(TN*15+r*9)*2,6*s,12*s,0,0,7);X.fill();X.fillStyle='#fff3c0';X.beginPath();X.ellipse(x,y+3,3*s,6*s,0,0,7);X.fill()}X.restore()}
  if(qs.length){X.save();cam(...c);for(const[u,p]of qs){const a=cl((t-o.q[0])/.2)*(1-cl((t-o.q[1])/.2));if(a>0){X.globalAlpha=a;X.font='76px Anton';X.textAlign='center';X.lineWidth=12;X.strokeStyle='#1a0d24';X.strokeText('?',p.x,p.y-120+Math.sin(TN*7+u.s*6)*8);X.fillStyle='#ffd45e';X.fillText('?',p.x,p.y-120+Math.sin(TN*7+u.s*6)*8);X.globalAlpha=1;X.textAlign='start'}}X.restore()}
  let g=X.createLinearGradient(0,0,0,620);g.addColorStop(0,'rgba(20,10,38,.88)');g.addColorStop(.6,'rgba(24,12,42,.5)');g.addColorStop(1,'rgba(24,12,42,0)');X.fillStyle=g;X.fillRect(0,0,W,620);
}
const mixc=(a,b,k)=>'rgb('+a.map((v,i)=>Math.round(lerp(v,b[i],k)))+')';
const camC=t=>[800,baseY(t)-205,.86];
function sen(t,pos,c,a){if(a<=0)return;const p=pos(U.find(u=>u.g==='K'),t);X.save();cam(...c);X.globalAlpha=a;X.translate(p.x+14,p.y-268+Math.sin(TN*6)*7);X.font='60px Anton';X.fillStyle='#fff';X.beginPath();X.roundRect(-62,-50,124,82,12);X.fill();X.beginPath();X.moveTo(-18,30);X.lineTo(18,30);X.lineTo(0,56);X.fill();X.fillStyle='#8a35a0';X.textAlign='center';X.fillText('SEN',0,14);X.restore()}
function mapS(t){const k=ss(TM,TASK+1,t),c=camC(t);world(t,chase,c,{dusk:mixc([255,214,170],[176,140,190],k)});
  if(t<TASK){sen(t,chase,c,cl((t-TM-.15)/.15));text(['{g|HAVA KARARIYOR}'],400,124,t-S(1)+.05);return}
  const q=t-TASK;X.fillStyle='rgba(16,8,30,'+.55*cl(q/.2)+')';X.fillRect(0,0,W,H);
  text(['DEVAM MI, DÖNMEK Mİ?'],420,122,q);text(['{g|3 SANİYEN VAR}'],550,84,t-Q(1,1)+.05);
  const btn=(y,s,col,d)=>{if(q<d)return;const p=back((q-d)/.25)*(1+.025*Math.sin(TN*9+y));X.save();X.translate(540,y);X.scale(p,p);X.fillStyle='rgba(0,0,0,.4)';X.beginPath();X.roundRect(-400,-78,800,172,24);X.fill();X.fillStyle=col;X.beginPath();X.roundRect(-400,-90,800,172,24);X.fill();X.strokeStyle='#fff';X.lineWidth=7;X.beginPath();X.roundRect(-388,-78,776,148,16);X.stroke();X.font='84px Anton';X.fillStyle='#fff';X.textAlign='center';X.textBaseline='middle';X.fillText(s,0,2);X.restore()};
  btn(1130,'KOVALAMAYA DEVAM','#c9222f',.1);btn(1345,'GERİ DÖN','#2f479f',(Q(1,1)-TASK)*.55);
  const n=t-TCNT;if(n>=0){const i=Math.min(2,Math.floor(n)),f=n-i;X.save();X.translate(540,805);X.lineWidth=26;X.strokeStyle='rgba(255,255,255,.22)';X.beginPath();X.arc(0,0,160,0,7);X.stroke();X.strokeStyle='#ffc94d';X.lineCap='round';X.beginPath();X.arc(0,0,160,-PI/2,-PI/2+2*PI*(1-cl(n/3)));X.stroke();const s=lerp(1.5,1,out(f/.22));X.scale(s,s);X.font='215px Anton';X.fillStyle='#fff';X.textAlign='center';X.textBaseline='middle';X.fillText(3-i,0,4);X.restore()}}
let arA=[],arB=[];
function arrows(){const m=(n,t0,t1,cy,r,sd)=>[...Array(n)].map((_,i)=>{const a=-PI/2+(rnd(i+sd)-.5)*4.4,x=800+Math.cos(a)*440,y=cy+Math.sin(a)*380;return{t:lerp(t0,t1,rnd(i+sd+300)),d:.65,x0:x,y0:y-60,x1:800+(rnd(i+sd+600)-.5)*r,y1:cy+(rnd(i+sd+900)-.5)*r*.9,h:190}});
  arA=m(110,Q(2,0)+.5,E_(2)+.1,baseY(E_(2))+60,560,3000);arB=m(60,Q(5,0)+.7,TR,baseY(TA)+260,420,5000)}
function camT(t){const k=ss(Q(2,0)-.2,E_(2),t),b=camC(t),cy=baseY(E_(2))+60;return[800,lerp(b[1],cy-70,k),lerp(.86,.93,k)]}
function sceneA(t){const c=camT(t),sh=t>Q(2,0)+.5&&t<E_(2)?3:0;world(t,trap,c,{dusk:'rgb(176,140,190)',arrows:arA,sx:Math.sin(t*47)*sh,sy:Math.cos(t*39)*sh});sen(t,trap,c,1-cl((t-Q(2,0))/.2));
  tag('1. YOL: DEVAM (VARSAYIM)','#c9222f',t-TA);
  if(t<Q(2,0)-.05)text(['{r|DEVAM ETTİN}'],410,132,t-S(2)+.05,{fade:Q(2,0)-.05-t});
  else if(t<Q(2,1)-.05)text(['KAÇMIYORLARDI','BU BİR {r|TUZAKTI!}'],398,116,t-Q(2,0)+.05,{fade:Q(2,1)-.05-t});
  else stamp('HİLAL KAPANDI',null,'#0f7f78',t-Q(2,1)+.02)}
function camN(t){const t2=S(5),t3=Q(5,0),y=baseY(TA)+60,a=ss(t2-.1,t2+.9,t)*(1-ss(t3-.35,t3+.7,t));return[800,y+a*330+ss(t3,TR,t)*110,.86+ss(t3,TR,t)*.08]}
function sceneB(t){const c=camN(t);world(t,night,c,{night:1,arrows:arB,q:[S(4)+.35,Q(4,0)]});sen(t,night,c,cl((t-S(4))/.2)*(1-cl((t-Q(5,0))/.2)));
  tag('2. YOL: GERİ DÖNDÜN','#2f479f',t-TB-.4);
  if(t<S(4)-.05)text(['PEKİ, {b|DÖNSEYDİN?}'],410,124,t-S(3));
  else if(t<Q(4,0)-.05)text(['EMRİN {g|YANLIŞ}','{g|ANLAŞILDI}'],398,118,t-S(4),{fade:Q(4,0)-.05-t});
  else if(t<S(5)-.05)text(['BOZGUN {r|SANDILAR}'],410,122,t-Q(4,0)+.05,{fade:S(5)-.05-t});
  else if(t<Q(5,0)-.05)text(['{g|DUKAS} SENİ','BIRAKIP GİTTİ'],398,118,t-S(5)+.02,{fade:Q(5,0)-.05-t});
  else text(['{t|SELÇUKLU ATLILARI}','GERİ DÖNDÜ!'],398,112,t-Q(5,0)+.05)}
// ---------- otag: siluetler ----------
function man(x,y,s,o){X.save();X.translate(x,y);X.scale(s*(o.f||1),s);X.fillStyle=o.col;const w=o.w||0;
  X.beginPath();X.moveTo(-34,-150);X.bezierCurveTo(-58,-110,-60,-40,-66,0);X.lineTo(62,0);X.bezierCurveTo(58,-50,56,-110,34,-150);X.fill();
  X.beginPath();X.moveTo(-40,-150);X.bezierCurveTo(-54,-216,-40,-252,-14,-258);X.lineTo(16,-258);X.bezierCurveTo(42,-250,52,-210,38,-150);X.fill();
  X.fillRect(-12,-276,24,26);X.beginPath();X.ellipse(0,-298,25,30,0,0,7);X.fill();X.beginPath();X.moveTo(22,-306);X.lineTo(35,-292);X.lineTo(22,-284);X.fill();X.beginPath();X.moveTo(-6,-282);X.quadraticCurveTo(4,-246,20,-252);X.quadraticCurveTo(30,-268,25,-288);X.fill();
  X.strokeStyle=o.col;X.lineCap='round';X.lineJoin='round';X.lineWidth=26;
  if(o.sultan){X.beginPath();X.ellipse(-3,-326,37,24,-.08,0,7);X.fill();X.beginPath();X.ellipse(-3,-342,24,20,0,0,7);X.fill();X.beginPath();X.moveTo(14,-340);X.quadraticCurveTo(8,-372,24,-392);X.quadraticCurveTo(34,-366,24,-336);X.fill();const a=o.arm||0;X.beginPath();X.moveTo(30,-236);X.lineTo(66,-200-a*14);X.lineTo(lerp(70,124,a),lerp(-150,-226,a));X.stroke();X.beginPath();X.moveTo(-30,-236);X.lineTo(-58,-184);X.lineTo(-30,-150);X.stroke();X.lineWidth=7;X.beginPath();X.moveTo(-24,-160);X.quadraticCurveTo(-70,-90,-98,-20);X.stroke()}
  else{if(!o.nocrown){X.beginPath();X.moveTo(-26,-312);X.lineTo(-29,-342);for(let k=0;k<5;k++){X.lineTo(-29+k*11.6+5.8,-332);X.lineTo(-29+(k+1)*11.6,-342)}X.lineTo(26,-312);X.fill();for(let k=0;k<6;k++){X.beginPath();X.arc(-29+k*11.6,-344,3.6,0,7);X.fill()}}
    X.beginPath();X.moveTo(-32,-236);X.lineTo(-50,-186);if(o.tied){X.lineTo(18,-160);X.moveTo(32,-236);X.lineTo(48,-190);X.lineTo(20,-158)}else{X.lineTo(-54+w*12,-132);X.moveTo(32,-236);X.lineTo(50,-186);X.lineTo(54-w*12,-132)}X.stroke();
    if(o.tied){X.strokeStyle='#ffcf6a';X.lineWidth=5;for(const q of[0,7,14]){X.beginPath();X.moveTo(8,-172+q);X.lineTo(34,-166+q);X.stroke()}}}
  X.restore()}
function tent(t){const f=ss(TF+.5,TC,t);
  let g=X.createRadialGradient(540,1120,60,540,1050,1100);g.addColorStop(0,mix2('#ffb457','#ffe9b8',f));g.addColorStop(.35,mix2('#c4552e','#f3a765',f));g.addColorStop(.75,mix2('#4b1730','#8a3f4c',f));g.addColorStop(1,mix2('#1b0a20','#3a1a34',f));X.fillStyle=g;X.fillRect(0,0,W,H);
  // cadir dikisleri
  X.strokeStyle='rgba(40,10,24,.35)';X.lineWidth=9;for(let k=-5;k<=5;k++){X.beginPath();X.moveTo(540+k*26,430);X.quadraticCurveTo(540+k*120,820,540+k*175,1500);X.stroke()}
  for(let r=0;r<2;r++)for(let k=0;k<12;k++){X.fillStyle=r?'rgba(23,163,152,.55)':'rgba(255,214,110,.5)';X.save();X.translate(45+k*90+r*45,1395+r*46);X.rotate(PI/4);X.fillRect(-17,-17,34,34);X.restore()}
  // acik kapi: safak
  if(f>0){X.save();X.globalAlpha=f;g=X.createLinearGradient(0,760,0,1500);g.addColorStop(0,'#8fd3ea');g.addColorStop(.6,'#ffe7b0');g.addColorStop(1,'#ffd07a');X.fillStyle=g;X.beginPath();const o=lerp(10,170,f);X.moveTo(860,800);X.quadraticCurveTo(860-o*1.2,1100,860-o,1500);X.lineTo(860+o,1500);X.quadraticCurveTo(860+o*1.2,1100,860,800);X.fill();X.restore()}
  X.fillStyle='#1f0c1c';X.fillRect(0,1500,W,420);g=X.createLinearGradient(0,1500,0,1700);g.addColorStop(0,'rgba(255,150,70,.5)');g.addColorStop(1,'rgba(255,150,70,0)');X.fillStyle=g;X.fillRect(0,1500,W,200);
  const col='#1a0817';
  // muhafizlar
  for(const x of[70,170]){X.strokeStyle=col;X.lineWidth=9;X.beginPath();X.moveTo(x+44,1500);X.lineTo(x+44,960);X.stroke();X.fillStyle=col;X.beginPath();X.moveTo(x+44,910);X.lineTo(x+58,966);X.lineTo(x+30,966);X.fill();man(x,1500,1.15,{col,nocrown:1})}
  const wk=cl((t-TF-1.1)/2.4),x=lerp(700,880,wk),s=lerp(1.75,1.4,wk);
  man(400,1520,1.95,{col,sultan:1,arm:ss(TF+.05,TF+.5,t)});
  man(x,1520-wk*22-(wk>0&&wk<1?Math.abs(Math.sin(t*7))*9:0),s,{col,f:t>TF+.9?1:-1,tied:t<TF+.45,leg:t>TF+1.1&&wk<1?t*9:null,w:Math.sin(t*9)*(wk>0&&wk<1?1:0)});
  // ates parcalari
  for(let k=0;k<26;k++){const p=(t*.32+rnd(k+8))%1;X.globalAlpha=(1-p)*.8;X.fillStyle='#ffca6b';X.beginPath();X.arc(rnd(k+60)*W+Math.sin(t*2+k)*22,1560-p*900,3+rnd(k)*3,0,7);X.fill()}X.globalAlpha=1;
  g=X.createLinearGradient(0,0,0,640);g.addColorStop(0,'rgba(18,6,24,.8)');g.addColorStop(1,'rgba(18,6,24,0)');X.fillStyle=g;X.fillRect(0,0,W,640)}
const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),mix2=(a,b,k)=>mixc(hx(a),hx(b),k);
function real(t){tent(t);tag('GERÇEKTE NE OLDU?','#a8701a',t-TR);
  if(t<TF)text(['İMPARATOR {b|DÖNDÜ}','VE {r|ESİR DÜŞTÜ}'],402,118,t-S(6));
  else text(['ALPARSLAN ONU','{t|SERBEST BIRAKTI!}'],402,118,t-S(7)-.05)}
function cta(t){tent(TC);X.fillStyle='rgba(18,6,24,.72)';X.fillRect(0,0,W,H);const q=t-TC;
  text(['EN BÜYÜK HATASI','NEYDİ?'],400,146,q);
  ['A  KOVALAMAK','B  GEÇ DÖNMEK',"C  DUKAS'A GÜVENMEK"].forEach((s,i)=>{const d=.35+i*.22;if(q<d)return;const p=back((q-d)/.22),y=830+i*165;X.save();X.translate(540,y);X.scale(p,p);X.fillStyle=['#c9222f','#2f479f','#a8701a'][i];X.beginPath();X.roundRect(-400,-66,800,132,18);X.fill();X.font='76px Anton';X.fillStyle='#fff';X.textBaseline='middle';X.textAlign='left';X.fillText(s,-350,4);X.restore()});
  text(['{g|YORUMA YAZ}, ABONE OL'],1370,82,t-Q(8,0)+.05)}
// kilic darbesiyle gecis: kare ikiye ayrilir
const buf=document.createElement('canvas');buf.width=W;buf.height=H;const bx=buf.getContext('2d');
function slash(t,from,to){const q=(t-TB)/.55;from(TB-.001);bx.drawImage(cv,0,0);X.setTransform(1,0,0,1,0,0);to(t);X.setTransform(1,0,0,1,0,0);const k=q<.3?0:Math.pow((q-.3)/.7,2);
  for(const m of[-1,1]){X.save();X.translate(m*k*950,m*k*1400);X.beginPath();if(m<0){X.moveTo(-50,-50);X.lineTo(W+50,-50);X.lineTo(W+50,560);X.lineTo(-50,1360)}else{X.moveTo(-50,1360);X.lineTo(W+50,560);X.lineTo(W+50,H+50);X.lineTo(-50,H+50)}X.closePath();X.clip();X.drawImage(buf,0,0);X.restore()}
  const s=cl(q/.3);if(q<.6){X.globalAlpha=1-cl((q-.3)/.3);X.strokeStyle='#fff';X.lineWidth=18*(1-cl((q-.3)/.3))+3;X.beginPath();X.moveTo(-50,1360);X.lineTo(lerp(-50,W+50,s),lerp(1360,560,s));X.stroke();X.globalAlpha=1}}
function draw(t){TN=t;X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.textAlign='start';X.fillStyle='#000';X.fillRect(0,0,W,H);
  if(t<TM)hook(t);else if(t<TA)mapS(t);else if(t<TB)sceneA(t);else if(t<TB+.55)slash(t,sceneA,sceneB);else if(t<TR)sceneB(t);else if(t<TC)real(t);else cta(t);
  for(const c of[TM,TA,TR]){const f=t-c;if(f>=0&&f<.13){X.setTransform(1,0,0,1,0,0);X.globalAlpha=(1-f/.13)*.7;X.fillStyle='#fff3da';X.fillRect(0,0,W,H);X.globalAlpha=1}}}
window.shot=(t,q=.93)=>{draw(t);return cv.toDataURL('image/jpeg',q)};
window.ready=(async()=>{await document.fonts.load('100px Anton');try{C=await(await fetch('zaman.json')).json()}catch(e){}cues();arrows();img.yer=new Image();img.yer.src='yer.jpg';await img.yer.decode();build();mkDust();return true})();
