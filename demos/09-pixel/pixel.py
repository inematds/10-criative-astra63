from PIL import Image, ImageDraw, ImageFilter,ImageChops
import numpy as np, math, random
from functools import lru_cache
from math import sin,cos,pi,exp,floor,ceil,sqrt
W,H=384,216
ink='100e27'
cream='fff4cc'
yellow='ffcf47'
mint='6dfed2'
pink='ff5461'
ice='a5f7ff'
def clamp(v,a=0,b=1):return min(b,max(a,v))
def ramp(a,b,x):return clamp((x-a)/(b-a))
def ease(a,b,x):
 k=ramp(a,b,x)
 return k*k*(3-2*k)
def out(a,b,x):return 1-(1-ramp(a,b,x))**3
def r(x):return round(x)
def mix(a,b,x):return a+(b-a)*x
@lru_cache(None)
def rgb(c):
 if isinstance(c,tuple):return c
 return tuple(bytes.fromhex(c))
def blank(w=W,h=H,c=None):
 return Image.new('RGB' if c else 'RGBA',(w,h),rgb(c) if c else (0,0,0,0))
def draw(im):
 global d,I
 I=im;d=ImageDraw.Draw(im)
 return im
def box(x,y,X,Y,c):
 x,y,X,Y=map(round,(x,y,X,Y))
 if X>=x and Y>=y:d.rectangle((x,y,X,Y),rgb(c))
def dot(x,y,c):d.point((r(x),r(y)),rgb(c))
def el(x,y,a,b,c):d.ellipse((r(x-a),r(y-b),r(x+a),r(y+b)),rgb(c))
def circ(x,y,a,c):el(x,y,a,a,c)
def line(x,y,X,Y,c,w=1):d.line((r(x),r(y),r(X),r(Y)),rgb(c),w)
def coords(p):return [(r(x),r(y)) for x,y in zip(p[::2],p[1::2])]
def path(c,*p,w=1):d.line(coords(p),rgb(c),w,joint='curve')
def poly(c,*p):d.polygon(coords(p),fill=rgb(c))
def bevel(x,y,X,Y,c,b=2):
 poly(c,x+b,y,X-b,y,X,y+b,X,Y-b,X-b,Y,x+b,Y,x,Y-b,x,y+b)
def rr(x,y,X,Y,rad,c):d.rounded_rectangle(tuple(map(r,(x,y,X,Y))),rad,rgb(c))
def put(im,x=0,y=0):
 I.paste(im,(r(x),r(y)),im if im.mode=='RGBA' else None)
def resize(im,w,h):return im.resize((r(w),r(h)),Image.Resampling.NEAREST)
def sprite(im,x,y,s=1,ax=.5,ay=.5,flip=False):
 if flip:im=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 if s!=1:im=resize(im,im.width*s,im.height*s)
 put(im,x-im.width*ax,y-im.height*ay)
def grad(x,y,X,Y,stops,axis=1,steps=0):
 x,y,X,Y=map(round,(x,y,X,Y))
 vals=np.array([rgb(c) for c in stops],float)
 n=(Y-y+1 if axis else X-x+1)
 a=np.linspace(0,len(stops)-1,n)
 if steps:a=np.round(a*steps)/steps
 j=np.minimum(a.astype(int),len(stops)-2)
 arr=np.uint8(np.round(vals[j]+(vals[j+1]-vals[j])*(a-j)[:,None]))
 im=Image.fromarray(arr[:,None,:] if axis else arr[None,:,:])
 put(resize(im,X-x+1,Y-y+1),x,y)
def darken(im,k=.5,c='150f29'):
 return Image.blend(im,blank(*im.size,c),clamp(k))
@lru_cache(200)
def halo(a,b,c):
 u,v=np.ogrid[-b:b+1,-a:a+1];v=v/a;u=u/b
 l=np.clip(1-np.sqrt(u*u+v*v),0,1)**1.75
 return Image.fromarray(np.uint8(l[:,:,None]*np.array(rgb(c))))
def glow(x,y,a,b,c,k=1):
 mask=halo(a,b,c)
 pos=(r(x)-a,r(y)-b,r(x)+a+1,r(y)+b+1)
 cut=I.crop(pos)
 g=ImageChops.add(cut,mask)
 I.paste(g if k==1 else Image.blend(cut,g,k),pos)
def cam(im,s=1,x=192,y=108,cx=192,cy=108):
 w,h=im.size
 left=clamp(x-cx/s,0,w-W/s);top=clamp(y-cy/s,0,h-H/s)
 return im.transform((W,H),Image.Transform.AFFINE,(1/s,0,left,0,1/s,top),Image.Resampling.NEAREST)
def star(x,y,n,c=cream):
 n=round(n)
 if n<1:return
 line(x-n,y,x+n,y,c);line(x,y-n,x,y+n,c)
 if n>3:
  poly(c,x-n+2,y,x,y-n+2,x+n-2,y,x,y+n-2)
  box(x-1,y-1,x+1,y+1,'ffffff')
def bolt(x,y,s=2):
 circ(x,y+1,s,'0a1026');circ(x,y,s,'567691');line(x-1,y-1,x+1,y-1,'9ac1c8');line(x-1,y+1,x+1,y-1,'27304c')
GL={
'A':'0e11111f111111','B':'1e11111e11111e','C':'0f10101010100f','D':'1e11111111111e','E':'1f10101e10101f','F':'1f10101e101010','G':'0f10101711110f','H':'1111111f111111','I':'07020202020207','J':'0701010111110e','K':'11121418141211','L':'1010101010101f','M':'111b1515111111','N':'11191915131311','O':'0e11111111110e','P':'1e11111e101010','Q':'0e11111115120d','R':'1e11111e141211','S':'0f10100e01011e','T':'1f040404040404','U':'1111111111110e','V':'111111110a0a04','W':'1111111515150a','X':'11110a040a1111','Y':'11110a04040404','Z':'1f01020408101f',
'0':'0e11131519110e','1':'02060202020207','2':'0e11010204081f','3':'1e01010e01011e','4':'02060a121f0202','5':'1f10101e01011e','6':'0e10101e11110e','7':'1f010204080808','8':'0e11110e11110e','9':'0e11110f01010e','?':'0e110102040004','!':'01010101010001','+':'0004041f040400','-':'0000000f000000','×':'0000110a040a11','/':'01010204081010','.':'00000000000001',',':'00000000000204',':':'00010000000100','º':'07050700000000',' ':'00000000000000','<':'01020408040201','>':'08040201020408','=':'00001f001f0000'
}
@lru_cache(None)
def glyph(c):
 import unicodedata as ud
 l=ud.normalize("NFD",c)
 rows=list(bytes.fromhex(GL[l[0]]))
 a=[0,0,0]+rows+[0,0]
 w=max(n.bit_length() for n in a) if c!=' ' else 3
 for m in l[1:]:
  if m=='\u0301':a[:2]=[2,4] if w==5 else [1,2]
  if m=='\u0303':a[:2]=[9,22]
  if m=='\u0302':a[:2]=[4,10]
  if m=='\u0327':a[-2:]=[2,4]
  if m=='\u0300':a[:2]=[8,4]
 return a,w
def tw(s,z=1,bold=0,sp=1):
 return sum((glyph(c)[1]+sp)*z+bold for c in s)-sp*z
@lru_cache(500)
def typeset(s,z,c,bold,sp,outline,shadow,edge,sh,shade):
 w=tw(s,z,bold,sp);hh=z*12
 a=Image.new('L',(w+outline*2,hh+outline*2));ad=ImageDraw.Draw(a)
 dx=outline
 for l in s:
  rows,n=glyph(l)
  for j,row in enumerate(rows):
   for i in range(n):
    if row&(1<<(n-1-i)):
     u,v=dx+z*i,outline+j*z
     ad.rectangle((u,v,u+z+bold-1,v+z-1),255)
  dx+=(n+sp)*z+bold
 res=blank(a.width,a.height+shadow)
 b=a.filter(ImageFilter.MaxFilter(2*outline+1)) if outline else a
 if shadow:res.paste(rgb(sh),(0,shadow,b.width,b.height+shadow),b)
 if outline:res.paste(rgb(edge),(0,0,*a.size),b)
 fg=blank(*a.size,c)
 if shade:
  fd=ImageDraw.Draw(fg)
  fd.rectangle((0,outline+8*z,fg.width,fg.height),rgb(shade))
 res.paste(fg,(0,0),a)
 return res
def text(s,x,y,z=1,c=cream,b=0,sp=1,o=0,shadow=0,edge=ink,sh='08081b',shade=None,anchor=.5):
 q=typeset(s,z,c,b,sp,o,shadow,edge,sh,shade)
 put(q,x-tw(s,z,b,sp)*anchor-o,y-3*z-o)
def caption(s,x,y,z=2,c=cream):
 text(s,x,y,z,c,1 if z>=3 else 0,o=2,shadow=2)
def rays(x,y,k,seed=7,n=50,inner=54,color='fff3bc'):
 rng=random.Random(seed)
 for i in range(n):
  a=i*2*pi/n+rng.random()*.07
  u,v=cos(a),sin(a)
  L=inner+rng.random()*100+(1-k)*150
  poly(color,x+L*u,y+L*v,x+440*u-4*v,y+440*v+4*u,x+440*u+4*v,y+440*v-4*u)
