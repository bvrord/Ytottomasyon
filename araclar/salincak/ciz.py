import sys,os,math,json,time,threading,http.server,numpy as np,cv2
from playwright.sync_api import sync_playwright
from yol import *
D=os.path.dirname(os.path.abspath(__file__));SON={}
class S(http.server.BaseHTTPRequestHandler):
    def do_GET(s): b=open(D+'/dunya.html','rb').read();s.send_response(200);s.send_header('Content-Type','text/html; charset=utf-8');s.end_headers();s.wfile.write(b)
    def do_POST(s): n=int(s.headers['Content-Length']);SON[0]=s.rfile.read(n);s.send_response(200);s.end_headers()
    def log_message(s,*a): pass
def uzay(t):
    L=[]
    if 24.25<t<26.0: u=(t-24.25)/1.75;L.append(dict(tip=0,x=1.35-1.05*u,y=.10+.42*u,z=-3.0,s=.50))
    if 21.35<t<23.15: u=(t-21.35)/1.8;L.append(dict(tip=1,x=-3.9+7.6*u,y=1.0+.5*u,z=-5.2,s=.30))
    return L
def poz(t):
    d=durum(t%SURE);h=d['h'];th=d['th'];p=.60*th-.16
    return dict(t=t,h=h,z=d['z'],x=.12*math.sin(t*.9),pitch=p,roll=.018*math.sin(t*1.3),ip=th-p,fov=math.radians(84),hiz=abs(d['w']*d['R']),uzay=uzay(t))
def ac(port):
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',port),S);threading.Thread(target=srv.serve_forever,daemon=True).start()
    pw=sync_playwright().start();b=pw.chromium.launch(executable_path=pw.chromium.executable_path if os.path.exists(pw.chromium.executable_path) else '/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page();g.on('console',lambda m:print('JS',m.text,file=sys.stderr));g.on('pageerror',lambda e:print('HATA',str(e)[:1500],file=sys.stderr));g.goto(f'http://127.0.0.1:{port}/');return g
def resim(g,port,t,n=4):
    L=[poz(t+(i/n-.5)*(1/30)*.55) for i in range(n)]
    for i,q in enumerate(L): q['pitch']+=((i*.618)%1-.5)*.0011;q['x']+=0;q['roll']+=((i*.382)%1-.5)*.0009
    e=g.evaluate('([l,u])=>cek(l,u)',[L,f'http://127.0.0.1:{port}/k']);assert e==0,e
    return np.frombuffer(SON[0],np.uint8).reshape(1280,720,3)
if __name__=='__main__':
    g=ac(8123);R=[]
    for t in map(float,sys.argv[1:]):
        a=time.time();k=resim(g,8123,t,4);R.append(k[...,::-1]);print(t,'%.1f sn'%(time.time()-a),round(poz(t)['h']),flush=True)
    cv2.imwrite('o.png',np.hstack([cv2.resize(r,(480,853),interpolation=cv2.INTER_AREA) for r in R]))
