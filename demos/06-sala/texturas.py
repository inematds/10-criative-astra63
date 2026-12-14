"""Texturas originais. Todas as medidas dos motivos do tapete estão em centímetros."""
import numpy as np, cv2
cv2.setNumThreads(4)
rng=np.random.default_rng(726)
def grid(h,w):
 global x,y
 y,x=np.mgrid[:h,:w].astype('float32')
def noise(h,w):
 return cv2.resize(rng.standard_normal((h,w),dtype='float32'),x.shape[::-1],interpolation=cv2.INTER_CUBIC)
def save(name,img):
 cv2.imwrite('materiais/'+name+'.png',np.clip(img,0,255).astype('uint8')[...,::-1] if img.ndim==3 else np.clip(img,0,255).astype('uint8'),[cv2.IMWRITE_PNG_COMPRESSION,3])
grid(2048,2048)
# Corte longitudinal com catedrais e poros ondulando na direção das fibras.
b=y+9*noise(12,3)+2.5*noise(40,8)+7*np.sin(x/235+y/69)+0.9*noise(135,16)
d=(b+9*noise(5,4))*.21+noise(55,7)*.45
warp=lambda a:cv2.remap(a,x,b,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
wood=128+warp(17*noise(48,4)+14*noise(180,4)+15*noise(750,10)+10*noise(1450,70))+6*noise(2048,2048)
wood+=13*np.sin(d)+16*np.sin(1.97*d+.5)+10*np.sin(b*1.2)+7*np.cos(b*2.4)
wood-=warp(20*np.clip(noise(1600,300)-.9,0,2))
save('nogueira',wood)
grid(768,768)
a=(x+.52*noise(50,34)+.15*noise(150,120))/5
b=(y+.43*noise(22,35)+.12*noise(130,125))/5.9
wave=np.cos(np.pi*a)*np.cos(np.pi*b)>0
u=np.where(wave,np.cos(2*np.pi*a),np.cos(2*np.pi*b))
save('linho',130+30*u+13*noise(680,680)+12*noise(90,680)+12*noise(560,90)+9*noise(33,25)+10*noise(72,121))
grid(960,960)
save('cal',127+31*noise(5,5)+19*noise(14,14)+12*noise(43,43)+11*noise(119,119)+9*noise(320,320)+6*noise(960,960))
grid(2048,1536)
X=(x+.95*noise(400,300))*.16-122.88
Y=(y+.8*noise(400,300))*.16
base='#e1c198';rust='#ad532e'; coal='#57341f';ochre='#cd8743';cocoa='#8d542d'
img=np.zeros((*X.shape,3),'float32')
def color(mask,c):img[mask]=list(bytes.fromhex(c[1:]))
color(X>-1000,base)
def dia(cx,cy,rx,ry,c):
 dx=np.round((X-cx)/2)*2
 color((abs(dx)/rx+abs(Y-cy)/ry)<1,c)
def band(y,h,w,c):color((abs(Y-y)<h/2)&(abs(X)>(122.88-w)),c)
for inv in range(2):
 if inv:Y=327.68-Y
 for yy,hh,ww,col in [(5,3,151,coal),(12,2,130,rust),(23,5,47,cocoa),(39,2,143,rust),(46,4,58,ochre),(65,3,155,rust),(73,3,147,coal),(81,2,132,cocoa),(147,4,48,rust),(154,9,44,ochre),(163,3,54,coal)]:
  band(yy,hh,ww,col)
 for cx in [-77,77]:
  dia(cx,119,19,20,rust);dia(cx,119,2,1,coal)
  dia(cx,91,16,4,coal);dia(cx,91,7,6,cocoa)
  dia(cx,136,15,5,coal);dia(cx,136,7,6,cocoa)
 for cy in (56,):
  for rad,c in [(39,rust),(25,base),(14,coal),(4,ochre)]:dia(0,cy,rad,rad*.42,c)
for rad,c in [(42,rust),(27,base),(16,coal),(5,ochre)]:dia(0,170,rad,rad*.41,c)
k=noise(1536,1536)*11+noise(480,620)*7+noise(100,120)*5+noise(15,16)*4
k+=10*np.sin(x*1.7+noise(150,120)*.42)+8*np.sin(y*2.3+.3*x)
save('kilim',img+k[...,None])
grid(1220,1680)
img=np.zeros((*x.shape,3),'float32')
color(x>=0,'#ecd4b0')
color((x-1240)**2+(y-398)**2<267**2,'#b64b23')
color((x-163)**2+(y-1550)**2<1090**2,'#786027')
color((x-1670)**2+(y-1650)**2<1020**2,'#3e3027')
color((x<24)|(y<24)|(x>1654)|(y>1194),'#f6e1c5')
save('gravura',img+(3*noise(400,520)+3.5*noise(1150,1500))[...,None])
