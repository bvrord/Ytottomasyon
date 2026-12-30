import sys,base64,subprocess,threading,http.server,functools,os,time
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
def serve():
    h=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=os.path.dirname(os.path.abspath(__file__))))
    threading.Thread(target=h.serve_forever,daemon=True).start();return h.server_address[1]
def page(p,port):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--no-proxy-server'])
    g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('LOG',m.text) if m.type=='error' else None)
    g.goto(f'http://127.0.0.1:{port}/index.html');g.evaluate('window.ready');return b,g
if __name__=='__main__':
    port=serve()
    with sync_playwright() as p:
        b,g=page(p,port)
        if sys.argv[1]=='stills':
            for t in sys.argv[2:]:
                a=time.time();d=g.evaluate(f'shot({t})');open(f's_{float(t):05.2f}.jpg','wb').write(base64.b64decode(d.split(',')[1]));print(t,round(time.time()-a,3))
        else:
            name,f0,f1=sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-crf','19','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-r','30',f'tmp_{name}.mp4'],stdin=subprocess.PIPE)
            for f in range(f0,f1): ff.stdin.write(base64.b64decode(g.evaluate(f'shot({f}/30)').split(',')[1]))
            ff.stdin.close();rc=ff.wait()
            if rc==0: os.replace(f'tmp_{name}.mp4',f'{name}.mp4')
            print(name,rc)
        b.close()
