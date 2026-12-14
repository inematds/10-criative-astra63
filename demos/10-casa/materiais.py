"""Campos de cor e relevo originais e periódicos para a casa."""
import numpy as np, cv2 as cv
from scipy.ndimage import gaussian_filter
rng=np.random.default_rng(5169)
def init(w,h):
 global W,H,X,Y
 W,H=w,h; Y,X=np.indices((H,W),dtype='f')
def n(w,h=0):
 z=rng.standard_normal((int(h or w),int(w))).astype('f')
 return cv.remap(z,X*(w/W),Y*((h or w)/H),cv.INTER_CUBIC,borderMode=cv.BORDER_WRAP)
def smooth(t):
 t=np.clip(t,0,1)
 return t*t*(3.-2*t)
def color(c):return np.array(c,dtype='f')
def mix(a,b,t):return a+(b-a)*t[...,None]
def save(name,img):
 cv.imwrite('arte/'+name+'.jpg',np.clip(img[:,:,::-1],0,255).astype('uint8'),[cv.IMWRITE_JPEG_QUALITY,95])
def normal(name,h,p):
 z=np.stack([(np.roll(h,1,axis=1)-np.roll(h,-1,axis=1))*p,(np.roll(h,-1,axis=0)-np.roll(h,1,axis=0))*p,np.ones_like(h)],axis=-1)
 save(name+'N',127.5+127.5*z/np.linalg.norm(z,axis=2)[...,None])
init(2048,1024)
def grain():
 y=Y+4*n(5,7)+1.3*n(11,20)+.6*n(22,30)
 knots=0
 for i in range(21):
  x0,y0=rng.random(2)*[W,H]
  dx=(X-x0+W/2)%W-W/2;dy=(Y-y0+H/2)%H-H/2
  r=np.hypot(dx*rng.uniform(.22,.54),dy)/(rng.uniform(.6,2.0))
  y+=dy*2.0*np.exp(-r/20)
  knots=knots+(np.cos(r*1.7)*27-23)*np.exp(-r/17)-66*np.exp(-r/6)
 def f(a,b):return cv.remap(n(a,b),X,y,cv.INTER_LINEAR,borderMode=cv.BORDER_WRAP)
 g=8*f(4,38)+5*f(6,120)+6*f(21,372)+11*f(48,880)+6*n(512)+4*n(1500,870)-10*np.maximum(0,np.sin(y*1.38+f(3,44)*3))**8+knots
 g-=np.clip(f(14,230)-1.59,0,1)*85
 g+=n(8,5)*5
 return g
g=grain()
save('madeira',color([183,119,69])+g[...,None]*color([1,1,.86]))
normal('madeira',g,.010)
for c,name in [([35,155,153],'tinta'),([235,221,185],'cal'),([225,152,54],'mel')]:
 chip=n(11,8)+.58*n(32,36)+.45*n(46,140)+.35*n(180,430)+.28*n(600,540)+.15*n(1280,800)-.016*g
 edge=smooth((chip-(1.75 if name=='tinta' else 2.05))*7)
 underneath=color([142,98,65])+g[...,None]
 base=color(c)+(g*.65+8*n(12,9)+4*n(4,28))[...,None]
 base+=smooth((chip-1.24)*3)[...,None]*color([44,26,16])
 save(name,mix(base,underneath,edge))
 normal(name,g*.6-42*edge,.014)
init(1024,1024)
sand=n(4)*6+n(15)*3+n(44)*3+n(155)*4+n(800)*14+n(1024)*7
sand+=np.sin(X*.13+n(8)+n(30)*.5)*2
sand-=np.clip(n(380)-1.52,0,1)*43
save('areia',color([215,177,130])+sand[...,None]); normal('areia',sand,.012)
tile=n(12)*7+n(80)*7+n(360)*11+n(768)*8
save('barro',color([190,89,51])+tile[...,None]);normal('barro',tile,.008)
cloth=4*n(30)+8*n(80)+n(640)*8+9*np.sin(X*np.pi*.5)+9*np.sin(Y*np.pi*.5)
save('linho',color([235,229,213])+cloth[...,None]);normal('linho',cloth,.01)
r=np.minimum.reduce([X,Y,W-1-X,W-1-Y])
rug=np.zeros((W,H,3))+[205,148,83]
for p,c in [(15,[69,64,57]),(22,[202,88,49]),(55,[238,204,151]),(70,[50,98,91]),(90,[172,61,36])]:rug[r>p]=c
for f in [1,2,4]:
 u=abs((X*f/512)%2-1)+abs((Y*f/512)%2-1)
 rug[(u<.90)&(r>90)]=[224,164,95]
 rug[(u<.78)&(r>90)]=[48,85,80]
 rug[(u<.66)&(r>90)]=[213,193,149]
 rug[(u<.50)&(r>90)]=[173,73,52]
 rug[(u<.24)&(r>90)]=[50,80,78]
rug[(r>22)&(r<55)&(np.sin((X+Y)*np.pi/8)>0)]=[240,200,152]
save('tapete',rug+cloth[...,None]*1.7)
u=X/W*2-1;v=Y/H*2-1
q=np.minimum(np.abs(u),np.abs(v))
pattern=(np.hypot(np.abs(u)-.64,np.abs(v)-.64)<.29) | (abs(u*v)<.048) | (abs(np.hypot(u,v)-.66)<.07)
az=mix(color([233,222,189]),color([33,104,125]),pattern.astype('f'))
az[np.hypot(u,v)<.22]=[225,158,67];az[r<19]=[106,100,79]
save('azulejo',az+tile[...,None]*.6)
# ondas sobrepostas com comprimentos diferentes
h=n(5)*.5+n(11,22)*.5+n(27,57)*.31+n(56,112)*.22+n(130,246)*.107+n(360,455)*.033
normal('agua',h,2.65)
# céu panorâmico, estratos de nuvens no plano superior
init(4096,1024)
a=(X/W-.5)*np.pi*2; b=(1-Y/H)*np.pi*.5
t=np.sin(b); d=np.clip(1/(t+.018),0,40)
xx=np.cos(a)*d;yy=np.sin(a)*d
def clouds(scale):
 f=rng.standard_normal((512,512)).astype('f')
 return cv.remap(f,xx*scale,yy*scale,cv.INTER_CUBIC,borderMode=cv.BORDER_WRAP)
cloud=clouds(1.45)*.66+clouds(3)*.42+clouds(7)*.21+clouds(14)*.12+clouds(29)*.07+clouds(58)*.042+clouds(112)*.03
m=smooth((cloud-.25-t*.8)*1.3)*smooth(t*24)
wisps=clouds(.8)*.3+clouds(6)*.23+clouds(18)*.12
img=np.stack([m,.5+cloud*.26,.5+wisps*.38],-1)
save('nuvens',img*255)
