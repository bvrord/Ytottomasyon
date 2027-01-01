import sys,subprocess,numpy as np,cv2,os
import birles;from ciz import poz;from yol import SURE
cv2.setNumThreads(1);a,b=int(sys.argv[1]),int(sys.argv[2])
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','18','-maxrate','14M','-bufsize','28M','-profile:v','high','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
for f in range(a,b): t=f/30;p.stdin.write(birles.kare(np.load(f'ham/{f:04d}.npy'),t,poz(t)['ip']).tobytes())
p.stdin.close();sys.exit(p.wait())
