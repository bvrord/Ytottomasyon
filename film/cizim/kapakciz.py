import cv2,sys
import cek
from cek import *
o=cek.ac
import playwright.sync_api
def main(w,h,n):
    g,p=ac(w,h);g.evaluate('window.film=()=>S_.kapak()');k=resim(g,p,0,n,w,h);cv2.imwrite('kapak_ham.png',k[...,::-1]);os._exit(0)
main(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
