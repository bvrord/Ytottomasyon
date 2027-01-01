import math
# (zaman, yon, tepe yuksekligi, aci)
U=[(-1.2,-1,4,50),(1.1,1,4,50),(3.0,-1,8,56),(5.0,1,19,62),(7.1,-1,62,66),(9.3,1,138,70),(11.6,-1,329,72),(14.0,1,827,74),(16.6,-1,1900,74),(19.3,1,4250,74),(22.3,-1,9900,70),(25.3,1,20050,66),(28.0,-1,4,50),(30.3,1,4,50)]
ETIKET=[(5.0,'7 KATLI BİNA'),(7.1,'GALATA KULESİ'),(9.3,'BÜYÜK PİRAMİT'),(11.6,'EYFEL KULESİ'),(14.0,'BURJ KHALIFA'),(16.6,'BULUTLARIN ÜSTÜ'),(19.3,'UÇAK YÜKSEKLİĞİ'),(22.3,'UZAYIN EŞİĞİ'),(25.3,'UZAY İSTASYONU')]
def goster(h):
    x=h-1
    return x if x<=2000 else x*(x/2000)**1.3
SURE=29.2
def durum(t):
    for a,b in zip(U,U[1:]):
        if a[0]<=t<=b[0]:
            u=(t-a[0])/(b[0]-a[0]);e=(1-math.cos(math.pi*u))/2;th=a[1]*a[3]+(b[1]*b[3]-a[1]*a[3])*e
            s=a if th*a[1]>0 else b;A=math.radians(s[3]);R=s[2]/(1-math.cos(A));r=math.radians(th)
            return dict(th=r,R=R,h=R*(1-math.cos(r))+2.0,z=-R*math.sin(r),w=math.radians(b[1]*b[3]-a[1]*a[3])*math.pi/2*math.sin(math.pi*u)/(b[0]-a[0]))
