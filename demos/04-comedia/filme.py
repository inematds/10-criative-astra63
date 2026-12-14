import arte as a
from arte import *
import numpy as np
from tempo import subs
levels=dict(np.load('bocas.npz'))
def saying(who):
 amp=levels[who][frame]
 return amp,int(t*10+2*sin(t*5)),1 if amp>.09 else 0
a.saying=saying
def caption():
 for start,end,who,line in subs:
  if start<=t<end:
   col=dict(b=MINT,v='#ffcb66',p='#ff8c9a')[who]
   with tr(640,646+6*(1-S(start,start+.12))):
    c=a.c;c.select_font_face('DejaVu Sans',0,1);c.set_font_size(39)
    width=min(1096,c.text_extents(line).width)+57
    box(-width/2,-35,width,75,20,'#140f29f5','#ffffff40',2)
    txt(0,0,line,39,col,maxw=1096)
   break
keys=[(0,1.48,871,286),(1.69,1.34,841,292),(2.29,1.24,499,294),(3.66,1.3,487,296),(4.24,1,640,360),(5.8,1.04,622,350),(6.36,1.27,807,302),(7.6,1.28,800,299),(8.21,1,640,360),(10.25,1.1,627,318),(10.75,1.29,778,292),(11.66,1.31,789,290),(12.07,1.34,480,305),(13.85,1.38,466,303),(14.46,1,640,360),(15.62,1.03,633,348),(16.61,1.47,640,307),(17.23,1.45,640,308),(17.7,1.28,780,298),(19.33,1.31,786,291),(20.19,1.36,466,308),(21.17,1.23,537,326),(21.91,1,640,360),(23.45,1.09,640,327),(25.72,1,640,360),(26.23,1.25,782,310),(27.84,1.28,798,304),(28.35,1.04,640,348),(28.55,1.08,640,334),(29,.955,640,368),(30.51,.995,637,360),(31.09,1.07,640,335),(34.05,1.079,640,326),(34.56,1.08,666,334),(35.49,1.07,649,336),(36.17,1.01,640,357),(38.69,1.06,651,341),(39.28,1,640,360),(39.92,1.06,624,342),(40.96,1.06,624,342),(42.36,1.07,618,342),(42.86,1.02,640,359),(44.1,1.03,640,351),(44.25,1.09,612,335),(44.53,1.04,629,350),(45,1.04,629,350)]
def camera():
 for p,q in zip(keys,keys[1:]):
  if t<q[0]:
   u=S(p[0],q[0]);z,x,y=[j+(k-j)*u for j,k in zip(p[1:],q[1:])];break
 shake=sum(bump(k,.43) for k in [11.74,16.61,21.69,28.42,44.09])
 return z,x+shake*8*sin(74*t),y+shake*9*cos(63*t)
def render(f,k=1.5):
 global t,frame
 frame=f;a.t=t=f/30
 s=ca.ImageSurface(ca.FORMAT_RGB24,int(1280*k),int(720*k))
 setup(s,k)
 z,x,y=camera()
 with tr(640,360,0,z):
  with tr(-x,-y):
   space()
   intro()
   if 8.24<t<14.33:revolt()
   if 14.71<t<20.26:shop()
   if t>21.33:portal()
   actor(False);actor(True)
   if t>28.44:food()
   sparks();stamp()
 caption()
 return s
if __name__=='__main__':
 if sys.argv[1]=='video':
  for f in range(1350):
   s=render(f);sys.stdout.buffer.write(s.get_data())
 else:
  for x in sys.argv[1:]:
   render(round(float(x)*30),.75).write_to_png('amostra'+x+'.png')
