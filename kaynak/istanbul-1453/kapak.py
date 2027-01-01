import base64,sys
from playwright.sync_api import sync_playwright
from render import serve,page
JS='''()=>{const t=0.9;TN=t;X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;
fill(LG(0,0,0,H,'#081034','#1b3a86','#4a5ca8'));stars();
X.fillStyle=RG(640,760,620,'rgba(255,236,180,.95)','rgba(255,200,110,.35)','rgba(120,130,220,0)');X.fillRect(0,0,W,H);X.fillStyle='#fff3cf';X.beginPath();X.arc(640,760,255,0,7);X.fill();
X.fillStyle='#14204e';X.beginPath();X.moveTo(0,1120);X.lineTo(240,930);X.lineTo(480,1080);X.lineTo(1080,980);X.lineTo(1080,1700);X.lineTo(0,1700);X.fill();
const sl=.36,Y=x=>1260+x*Math.tan(sl);X.fillStyle=LG(0,1200,0,1920,'#44552f','#1c261c','#0a0e14');X.beginPath();X.moveTo(-60,Y(-60));X.lineTo(W+60,Y(W+60));X.lineTo(W+60,H+60);X.lineTo(-60,H+60);X.fill();
for(let k=0;k<11;k++){const x=-40+k*118;X.save();X.translate(x,Y(x)-2);X.fillStyle='#2e190f';X.beginPath();X.arc(3,5,36,0,7);X.fill();X.fillStyle='#b8733f';X.beginPath();X.arc(0,0,32,0,7);X.fill();X.strokeStyle='#5f351b';X.lineWidth=5;for(const r of[11,21]){X.beginPath();X.arc(0,0,r,0,7);X.stroke()}X.restore()}
for(let k=0;k<16;k++){const q=180+rnd(k)*260,a=-40+rnd(k+5)*420;X.globalAlpha=.5;X.drawImage(dustS,a-q/2,Y(a)-q*.5,q,q)}X.globalAlpha=1;
ship(500,Y(500)-84,1.72,{rot:sl,t,night:0,lamp:1});
for(let k=0;k<40;k++){X.globalAlpha=.9;X.fillStyle='#ffcf70';X.beginPath();X.arc(rnd(k+2)*820,Y(rnd(k+2)*820)-rnd(k+33)*130,3+rnd(k)*6,0,7);X.fill()}X.globalAlpha=1;
fill(LG(0,0,0,760,'rgba(6,8,30,.85)','rgba(6,8,30,0)'),0,0,W,760);
const L=(s,y,z,c,r)=>{X.save();X.translate(540,y);X.rotate(r);X.font=z+'px Anton';const w=X.measureText(s).width,f=Math.min(1,960/w);X.scale(f,f);X.textAlign='center';X.textBaseline='alphabetic';X.lineJoin='round';X.strokeStyle='#1a0a14';X.lineWidth=z*.17;X.strokeText(s,0,0);X.strokeText(s,0,z*.05);X.fillStyle=c;X.fillText(s,0,0);X.restore()};
L('GEMİLER',420,235,'#fff',-.035);L('DAĞDA!',755,275,'#ffc94d',-.035);
X.save();X.translate(540,1690);X.rotate(-.035);X.fillStyle='#d3273a';X.beginPath();X.roundRect(-300,-78,600,150,20);X.fill();X.font='92px Anton';X.textAlign='center';X.textBaseline='middle';X.fillStyle='#fff';X.fillText('SEN YAPAR MIYDIN?',0,2,540);X.restore();
return cv.toDataURL('image/jpeg',.9)}'''
with sync_playwright() as p:
    b,g=page(p,serve());open('../out/Kilic Payi - Istanbul 1453 Kapak.jpg','wb').write(base64.b64decode(g.evaluate(JS).split(',')[1]));b.close()
