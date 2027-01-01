import cv2,glob,numpy as np,sys
F=[cv2.imread(f) for f in sorted(glob.glob('x*.jpg'))];n=8;F+=[F[0]*0]*(-len(F)%n);cv2.imwrite('g.jpg',np.vstack([np.hstack(F[i:i+n]) for i in range(0,len(F),n)]))
