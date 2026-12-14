"""Texturas originais feitas de ruído periódico e formas matemáticas."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import map_coordinates
rng=np.random.default_rng(909)
def grid(w,h):
 global X,Y
 Y,X=np.mgrid[0:h,0:w].astype('f')
 X/=w
 Y/=h
def noise(u,v=None):
 if v is None:v=u
 return map_coordinates(rng.standard_normal((v,u)).astype('f'),[Y*v,X*u],order=1,mode='grid-wrap')
def save(a,name):
 Image.fromarray(np.uint8(np.clip(a,0,255))).save('assets/'+name+'.jpg',quality=94,subsampling=0)
def color(a,b,t):return np.array(a)+(np.array(b)-np.array(a))*t[...,None]
def sat(t):return np.clip(t,0,1)
grid(1024,2048)
grain=noise(1024,2048)*12+noise(512,1024)*7+noise(265,530)*5+noise(65,130)*3+noise(12,24)*3+noise(6,12)*2
grain+=noise(500,10)*2+noise(200,4)*2+noise(50,3)*2
d=abs(X-.5)
grain+=np.exp(-((d-.3)/.15)**2)*12-np.exp(-((d-.135)/.115)**2)*5
grain+=np.exp(-((d-.481)/.009)**2)*-25
grain-=np.exp(-((d-.245)/.002)**2)*12+np.exp(-((d-.246)/.0008)**2)*15
grain-=np.exp(-((Y-.6)/.001)**2)*7
for i in range(23):
 p=rng.uniform(.05,.95)
 start=rng.random()
 t=(Y-start)%1
 for dx in [0,.086]:
  a=(X-p-dx+.028*np.sin(t*7+i))
  grain-=(sat((.008-abs(a))*740)*sat((.4-t)*10)*sat(t*8))*(14+noise(128,10)*3)
save([83,85,91]+grain[...,None],'pista')
grid(512,512)
save([106,139,69]+(noise(512)*21+noise(130)*14+noise(32)*9+noise(7)*8+noise(4)*5)[...,None],'grama')
save([206,188,162]+(noise(512)*23+noise(160)*14+noise(42)*6+noise(11)*4+noise(3)*3)[...,None],'areia')
base=noise(7,3)*22+noise(24,11)*18+noise(80,40)*12+noise(150,112)*11+noise(512)*10
base+=12*np.sin(Y*120+X*6+noise(6)*2+noise(32))
save([193,175,152]+base[...,None],'pedra')
grid(2048,768)
# Panorama de nuvens, do horizonte ao zênite.
a=Y*np.pi*.5
u=(X-.5)*np.pi*2
s=sat(np.sin(a))
cloud=np.zeros(X.shape,'f')
fx=np.cos(u)/(s+.085)
fy=np.sin(u)/(s+.085)
for i in range(8):
 f=2.8*2**i
 cloud+=map_coordinates(rng.standard_normal((384,384)).astype('f'),[fy*f,fx*f],order=1,mode='grid-wrap')*(.60**i)
cl=sat((cloud-.45)*1.3)
cl=cl*cl*(3-2*cl)
shade=sat(.32+np.roll(cloud,-6,axis=0)*.17)
sky=color([255,232,198],[87,177,222],sat(s*4.5)**.56)
sky+=([np.array([-65,-113,-91])]*1)[0]*(s**.75)[...,None]
sky=color(sky,[255,249,228],sat(s*12)*cl*(.65+shade*.32))
dist=np.maximum(.0001,1-(np.cos(a)*np.cos(u+1.03)*np.cos(.49)+np.sin(a)*np.sin(.49)))
sky=color(sky,[255,225,160],.63*np.exp(-dist*4)+.2*np.exp(-dist*30))
sky=color(sky,[255,255,246],np.exp(-dist*131)*.78+sat((.00035-dist)*20000))
save(sky[::-1],'ceu')
