from ciz import *
import ciz
g=ac(8125);n=int(SURE*30)
for f in range(n):
    if os.path.exists(f'ham/{f:04d}.npy'): continue
    t=f/30;v=ciz.poz(t)['hiz'];h=ciz.poz(t)['h'];k=resim(g,8125,t,6 if v/max(h,2)>1.2 else 4);np.save(f'ham/{f:04d}.tmp.npy',k);os.replace(f'ham/{f:04d}.tmp.npy',f'ham/{f:04d}.npy')
print('BITTI')
