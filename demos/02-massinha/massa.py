"""Carimbos, ranhuras de impressões digitais e pequenas imperfeições da argila."""
import numpy as np, cv2
n=1536
rnd=np.random.default_rng(127)
def noise(z):
 a=rnd.standard_normal((z,z),dtype=np.float32)
 b=np.pad(a,2,mode='wrap')
 f=n//z
 return cv2.resize(b,((z+4)*f,)*2,interpolation=cv2.INTER_CUBIC)[2*f:-2*f,2*f:-2*f]
y,x=np.indices((n,n),dtype='float32')
b=noise(12)*.08+noise(32)*.036+noise(128)*.014+noise(384)*.010+noise(768)*.008+noise(1536)*.008
wx=noise(12)*8+noise(48)*1.7+noise(128)*.28
wy=noise(12)*7+noise(48)*1.8+noise(128)*.25
for a in range(16):
 i,j=rnd.uniform(0,n,2)
 u,v=(x-i+n/2)%n-n/2+wx,(y-j+n/2)%n-n/2+wy
 t=rnd.random()*6.28
 r=u*np.cos(t)+v*np.sin(t)
 s=v*np.cos(t)-u*np.sin(t)
 d=np.hypot(r+s*s*.00065,s*.69)
 g=np.maximum(0,1-(r/270)**2-((s-130)/385)**2)**2
 w=.37*d+.9*np.sin(.035*r+.019*s)
 b+=(np.sin(w)+.27*np.cos(2*w+.7))*g*.046-g*.12
for _ in range(470):
 x0,y0=rnd.integers(5,n-5,2)
 cv2.circle(b,(x0,y0),int(rnd.choice([1,2,2,3,4])),float(b[y0,x0]-.11),-1)
cv2.imwrite('arte/massa.png',np.clip((cv2.GaussianBlur(b,(3,3),.56)+.52)*255,0,255).astype(np.uint8))
