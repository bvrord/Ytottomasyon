import sys,os,time,threading,http.server,numpy as np,cv2
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__));SON={}
class S(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=D,**k)
    def do_POST(s): SON[0]=s.rfile.read(int(s.headers['Content-Length']));s.send_response(200);s.end_headers()
    def log_message(s,*a): pass
def ac(w=1280,h=720,port=0):
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',port),S);port=srv.server_address[1];threading.Thread(target=srv.serve_forever,daemon=True).start()
    pw=sync_playwright().start();yol=os.environ.get('CHROME') or pw.chromium.executable_path;b=pw.chromium.launch(executable_path=yol if os.path.exists(yol) else '/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-networking'])
    g=b.new_page();g.on('pageerror',lambda e:print('HATA',str(e)[:900],flush=True));g.on('console',lambda m:print('JS',m.text[:300],flush=True) if m.type=='error' else None);g.goto(f'http://127.0.0.1:{port}/film.html?w={w}&h={h}',timeout=400000);g.wait_for_function('window.HAZIR===1',timeout=400000);return g,port
def resim(g,port,t,n,w=1280,h=720):
    e=g.evaluate('([t,n,u])=>cek(t,n,u)',[t,n,f'http://127.0.0.1:{port}/k']);assert e==0,e
    return np.frombuffer(SON[0],np.uint8).reshape(h,w,3)
if __name__=='__main__':
    n=int(sys.argv[2]);g,p=ac();R=[]
    for t in map(float,sys.argv[3:]): a=time.time();R.append(cv2.resize(resim(g,p,t,n)[...,::-1],(800,450),interpolation=cv2.INTER_AREA));print(t,'%.1f'%(time.time()-a),flush=True)
    while len(R)%3 and len(R)>3: R.append(np.zeros_like(R[0]))
    K=3 if len(R)>3 else len(R)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+K]) for i in range(0,len(R),K)]));os._exit(0)
