import cairo as ca
from math import *
import random,sys,os
from functools import lru_cache
from contextlib import contextmanager
INK='#211633';W='#fffbe5';MINT='#4fffe2';Y='#ffdc42';R='#ff4458';VIO='#7e54ec'
@lru_cache(None)
def rgb(h):
 h=h.lstrip('#');h=h+'ff' if len(h)==6 else h
 return tuple(int(h[i:i+2],16)/255 for i in range(0,len(h),2))
def src(h):
 if type(h)==str: c.set_source_rgba(*rgb(h))
 else: c.set_source(h)
def grad(y,k,*colors):
 g=ca.LinearGradient(0,y,0,k)
 for i,col in enumerate(colors):g.add_color_stop_rgba(i/(len(colors)-1),*rgb(col))
 return g
def glow(x,y,r,color):
 g=ca.RadialGradient(x,y,0,x,y,r)
 g.add_color_stop_rgba(0,*rgb(color));g.add_color_stop_rgba(1,*rgb(color)[:3],0)
 E(x,y,r,r,g,None)
def paint(f,s,w):
 if f:src(f);c.fill_preserve()
 if s and w>0:src(s);c.set_line_width(w);c.stroke()
 else:c.new_path()
def E(x,y,w,h,f,s=INK,k=5):
 if min(w,h)<=0:return
 c.new_path();c.save();c.translate(x,y);c.scale(w,h);c.arc(0,0,1,0,tau);c.restore();c.close_path();paint(f,s,k)
def D(x,y,r,f,s=INK,k=5):E(x,y,r,r,f,s,k)
def box(x,y,w,h,r,f,s=INK,k=5):
 c.new_path();r=min(w/2,h/2,r)
 for i,(a,b) in enumerate(((x+w-r,y+r),(x+w-r,y+h-r),(x+r,y+h-r),(x+r,y+r))):c.arc(a,b,r,(i-1)*pi/2,i*pi/2)
 c.close_path();paint(f,s,k)
def path(p):
 c.new_path();c.move_to(*p[0])
 for q in p[1:]:
  if len(q)==2:c.line_to(*q)
  elif len(q)==4:
   a,b=c.get_current_point();i,j,x,y=q
   c.curve_to((a+2*i)/3,(b+2*j)/3,(x+2*i)/3,(y+2*j)/3,x,y)
  else:c.curve_to(*q)
def P(p,f=None,s=INK,w=5):
 path(p)
 if f:c.close_path()
 paint(f,s,w)
def L(p,col=INK,w=5):P(p,None,col,w)
def txt(x,y,t,size,f=W,s=None,w=0,maxw=1200,italic=False):
 c.select_font_face('DejaVu Sans',ca.FONT_SLANT_OBLIQUE if italic else 0,1);c.set_font_size(size)
 a,b,u,h,_,_=c.text_extents(t)
 with tr(x,y,0,min(1,maxw/max(1,u)),1):
  c.move_to(-a-u/2,size*.345);c.text_path(t);c.copy_path()
  if s:src(s);c.set_line_width(w);c.stroke_preserve()
  src(f);c.fill()
@contextmanager
def tr(x=0,y=0,r=0,z=1,zy=None):
 c.save();c.translate(x,y);c.rotate(r);c.scale(z or .0001,(z if zy is None else zy) or .0001);yield;c.restore()
@contextmanager
def clip(p):
 c.save();path(p);c.close_path();c.clip();yield;c.restore()
def cl(v):return min(1,max(0,v))
def ease(v):
 v=cl(v);return v*v*(3-2*v)
def S(a,b):return ease((t-a)/(b-a))
def gate(a,b,d=.22):return S(a,a+d)-S(b,b+d)
def pop(a,d=.34):
 u=cl((t-a)/d)
 return 1-(1-u)**2*cos(u*7)
def bump(a,d=.3):return sin(pi*cl((t-a)/d))**2
def star(x,y,r,f=W,n=4,ratio=.32,a=0,s=None,w=3):
 P([(x+cos(i*pi/n+a)*r*(ratio if i%2 else 1),y+sin(i*pi/n+a)*r*(ratio if i%2 else 1)) for i in range(2*n)],f,s,w)
def arc(x,y,r,a,b,col,w):
 c.new_path();c.arc(x,y,r,a,b);paint(None,col,w)
def setup(s,k):
 global c
 c=ca.Context(s);c.scale(k,k);c.set_line_cap(ca.LINE_CAP_ROUND);c.set_line_join(ca.LINE_JOIN_ROUND)
def background():
 rng=random.Random(334)
 box(-200,-130,1680,1040,0,grad(-10,670,'#261e4d','#594288','#ff926e'),None)
 glow(660,408,460,'#ff60aba0')
 for i in range(115):
  x,y=rng.randrange(-100,1400),rng.randrange(-70,435)
  star(x,y,rng.uniform(1,5),'#fffbeaaf')
 with tr(825,143,-.28):
  E(0,0,116,20,None,'#ffacaa',6)
  D(0,0,66,grad(-60,72,'#ffba7b','#ec558e','#8d4ba5'),None)
  with clip([(66,0),(66,88,-66,88,-66,0),(-66,-88,66,-88,66,0)]):
   for y,h in [(-39,7),(-27,4),(31,9),(48,5)]:box(-75,y,150,h,0,'#ffce9455',None)
  L([(-114,4),(-90,27,88,29,114,4)],'#ffc397',7)
 for j in range(2):
  for i in range(23):
   x=i*67-70;y=rng.randrange(265,445)+j*73;co=['#664487','#392e65'][j]
   box(x,y,64,590,9,co,None);L([(x+31,y),(x+31,y-42)],co,4);D(x+31,y-42,4,'#ffa367',None)
   for k in range(5):box(x+9,y+12+k*22,rng.choice([9,20,42]),7,3,rng.choice(['#ffbaa8a9','#8c72ca','#63d4f6']),None)
 for w,f in [(118,INK),(102,'#485181'),(78,'#262446'),(5,'#aca4f4')]:
  L([(-70,470),(180,-34),(288,-85),(955,-85),(1098,-35),(1350,460)],f,w)
 for sign in [1,-1]:
  with tr(0 if sign==1 else 1280,0,0,sign,1):
   P([(-120,-100),(420,-100),(194,42),(15,440),(-120,420)],'#34325c')
   L([(0,250),(100,36),(148,0)],'#69699d',16)
   for i in range(3):L([(185+i*28,12),(169+i*28,44)],MINT,8)
   box(-80,333,235,289,27,'#615581',INK,9)
   box(-25,354,153,205,18,'#191a39')
   for i in range(5):
    box(-19,374+i*35,110,16,5,'#44426c')
    D(105,382+i*35,5,[R,Y,MINT][i%3],None)
 box(-170,498,1630,335,0,'#333260',INK,10)
 box(-170,512,1630,10,0,'#aa7dd2',None)
 for i in range(12):box(122*i,547,90,130,14,'#232445')
def machine():
 # Placas de titânio e câmara de projeção
 x=640
 E(x,592,334,64,'#11122c89',None)
 for sign in [-1,1]:
  with tr(640,0,0,sign,1):
   for j,f in enumerate([R,MINT]):
    p=[(179,553+j*29),(299,493,230,671,381,593+j*24)]
    L(p,INK,24);L(p,f,11)
 box(407,505,466,176,45,'#554778',INK,8)
 box(431,535,418,108,22,'#262039')
 for i in range(5):box(461+i*21,592,10,31,5,'#686ba0',None)
 for i in range(3):D(742+33*i,606,10,[R,Y,MINT][i])
 box(572,579,131,49,11,'#66558b')
 txt(636,602,'IA',26,MINT)
 E(x,527,239,53,'#9893bc',INK,8);E(x,520,219,42,'#514984')
 E(x,516,200,33,'#201c3b');E(x,514,192,29,None,MINT,5)
 power=gate(7.86,14,.44)+gate(15.1,19.98,.38)+S(20.6,22.1)
 E(x,512,148,21,'#15607b',MINT,3)
 for i in range(14):
  a=t*.9+tau*i/14
  E(x+173*cos(a),516+26*sin(a),7,3,W,None)
 if power>.001:
  with tr(x,512,0,power):
   P([(-133,0),(-196,-305),(195,-305),(133,0),(20,21,-133,0)],grad(-305,0,'#50ffe400','#50ffe433','#7efffcbe'),None)
   E(0,0,132,19,'#acfffa',None)
   for i in range(27):
    y=(t*120+99*i)%320;xx=(i*73%249)-121
    star(xx,-y,4+2*cos(i+8*t),MINT)
def space():
 global bg,c
 if bg==None:
  old=c;bg=ca.ImageSurface(ca.FORMAT_RGB24,2520,1560);setup(bg,1.5);c.translate(200,130);background();c=old
 with tr(-200,-130,0,1/1.5):
  c.set_source_surface(bg);c.paint()
 for i in range(10):star(382+(i*179)%570,27+i*59%242,4+3*sin(t*4+i),'#fffecd')
 for i in range(2):
  with tr(((t*(92+32*i)+i*517)%1550)-145,243+82*i+8*sin(t*3+i),-.08,.7):
   E(0,0,24,14,'#7fe4ff');E(0,7,44,10,'#eb79ad')
   L([(-37,9),(-76,9)],'#ffe0a7',4)
 machine()
bg=None
def mouth(x,y,op,exp,phase=0,scale=1):
 with tr(x,y,0,scale):
  if op<.08:
   if exp=='smug':
    P([(-41,-12),(2,6,47,-11),(39,41,-19,32,-41,-12)],W)
    L([(-26,5),(11,15,42,1)],'#a77180',2)
   elif exp=='wow':E(6,4,11,15,INK)
   elif exp=='sad':L([(-27,9),(-6,-9,26,7)],INK,6)
   elif exp=='flat':L([(-22,4),(29,2)],INK,6)
   else:L([(-32,-5),(1,21,31,-7)],INK,6)
   return
  o=(phase%5==1 or phase%5==2)
  w=(17+op*8) if o else (31+op*15)
  h=6+op*(44 if o else 35)
  if exp=='sad' or exp=='wow' or o:p=[(-w,4),(-w,-14,w,-14,w,3),(w+2,h*1.33,-w+4,h*1.34,-w,4)]
  else:p=[(-w,-8),(-2,2,w,-8),(w+5,h*.94,-w*.42,h*1.7,-w,-8)]
  P(p,'#401933')
  with clip(p):
   E(6,h+2,29,15,'#ff6b7b',None)
   if not o or op<.6:box(-w-1,-22,w*2+5,28,9,W,None)
  P(p,None,INK,4)
def eye(x,y,w,h,look,up,blink,exp,who,index):
 b=max(.035,1-blink)
 if exp=='flat':b*=.72
 if exp=='wow':b*=1.12
 with tr(x,y):
  if b>.1:
   E(0,0,w,h*b,'#fffcef',INK,5)
   with tr(0,0,0,1,b):
    a=look*w*.46;d=up*h*.47
    u=12 if exp=='wow' else 17
    E(a,d,u,u*1.28,INK,None)
    E(a+3,d+7,u*.63,u*.48,'#452f63',None)
    D(a-5,d-7,4.7,W,None)
   if exp=='flat':
    P([(-w,-2),(-w,-h*1.05,w,-h*1.05,w,-2)],'#bd604c' if who else '#ff8c55',INK,4)
  else:L([(-w,3),(0,-11,w,3)],INK,6)
  if who:
   L([(-w,-7),(-w-10,-15)],INK,5)
   L([(-w+3,-16),(-w-5,-26)],INK,5)
  ang={'wow':-.04,'flat':.09,'sad':-.37,'smug':.32,'happy':-.12}[exp]
  with tr(0,-h-(27 if exp=='wow' or exp=='smug' and index else 8)-3*sin(t*6+index),ang*(1 if index==0 else -1)):
   P([(-w*.87,3),(-w*.2,-15,w*.84,-4),(w*.8,5),(2,-1,-w*.87,7)],INK,INK,4 if who else 8)
def bow():
 with tr(0,0,-.12):
  for sign in [-1,1]:
   with tr(0,0,0,sign,1):
    P([(0,0),(46,-60,97,-60,76,14),(67,44,29,10,0,0)],R,INK,6)
    L([(17,-3),(48,-17,56,-11)],'#ab164d',6)
    L([(53,-35),(64,-41,69,-30)],'#ff9581',6)
  box(-18,-16,36,32,10,'#ff715e')
def head(b,op,phase,exp,look,up,blink,wind):
 skin='#b8614b' if b else '#ffba80'
 shade='#8c4043' if b else '#f68156'
 hair='#251834'
 if b:
  # coque e presilhas
  D(-51,-47,139,hair,INK,8)
  with tr(-114,-148,.1*sin(4*t)+wind*.08):
   D(0,0,93,'#382453',INK,8)
   D(-50,7,58,'#382453',None)
   P([(-94,-12),(-105,-73,-31,-110,18,-75),(-32,-72,-40,-30),(-47,-47),(-85,-23,-94,-12)],'#70468e',None)
   P([(-75,50),(-14,72,41,9),(60,34),(12,96,-57,82)],Y,INK,6)
   for i in range(2):
    L([(34-i*24,28+i*21),(85-i*24,-64+i*15)],'#ff963d',9)
    star(85-i*24,-64+i*15,16,Y,5,.53,-.3,INK,3)
  face=[(-116,-42),(-108,-138,28,-174,90,-95),(134,-61,108,-3,129,31),(151,92,94,149,22,143),(-81,135,-117,74,-116,-42)]
 else:
  face=[(-111,-75),(-65,-135,67,-152,111,-83),(131,-51,106,11,126,56),(140,120,74,152,13,154),(-33,156,-75,95,-98,62)]
 P(face,skin,INK,8)
 with clip(face):
  P([(-154,-150),(120,-150),(102,-75),(4,-96,-56,-48),(-74,20,-57,138,62,142),(97,167),(-156,186)],shade,None)
  if not b:
   for i in range(8):L([(-26+i*15,109+17*sin(i*.46)),(-29+i*15,115+17*sin(i*.46))],'#ae5446',3)
  E(-46,51,26,12,'#ff895d' if not b else '#e96b62',None)
  E(114,48,19,11,'#ff895d' if not b else '#e96b62',None)
 if b:
  P([(-124,28),(-151,-16,-164,-127,-57,-159),(34,-185,117,-162,132,-88),(73,-102,24,-125),(-4,-66,-77,-48),(-70,0,-100,38)],'#392455',INK,6)
  P([(-132,-14),(-145,-125,-19,-186,61,-142),(-1,-145,-64,-93,-82,-44),(-92,-64)],'#57367b',None)
  for i in range(2):L([(-115+i*10,-70+i*18),(-79+i*10,-94+i*18)],MINT,7)
 else:
  with tr(-60,-42,-wind*.07):
   P([(-34,84),(-76,53,-82,8),(-117,13),(-103,-25,-76,-40),(-145,-68,-147,-126),(-107,-105,-70,-113),(-99,-148,-79,-197),(-35,-155,45,-159),(176,-167,210,-207),(213,-144,170,-119),(245,-140),(217,-17,121,-36,65,-55),(-8,-76,-10,-4),(-19,56)],'#ff6036',INK,8)
   P([(-71,-111),(-18,-118,50,-104),(166,-80,203,-159),(133,-131,42,-138),(-52,-145,-73,-174),(-80,-148,-59,-129)],'#ffa22e',None)
   P([(-130,-104),(-71,-54,16,-100),(72,-90,158,-46,211,-111),(182,-44,127,-44,63,-62),(-1,-81,-19,26),(-34,39),(-53,-7,-85,-4),(-54,-35)],'#c63843',None)
   L([(46,-124),(81,-117,106,-122)],'#ffe371',8)
   L([(127,-126),(136,-128)],'#ffe371',7)
 E(-102,34,31,35,skin,INK,6);L([(-114,35),(-108,14,-91,41),(-102,45)],shade,6)
 if b:
  D(-111,67,10,Y);E(-112,91,14,21,None,INK,12);E(-112,91,14,21,None,Y,6)
 for i,(x,y,w,h) in enumerate([(-17,-3,47,48),(78,-6,39,44)]):
  eye(x,y,w,h,look,up,blink,exp,b,i)
 if b:
  L([(-100,10),(-69,-8)],INK,8)
  for x,z in [(-16,57),(87,50)]:
   E(x,-1,z,55,'#5ffff614',INK,10);E(x,-1,z,55,None,'#80fff3',4)
   L([(x-z*.79,-21),(x-z*.50,-37)],'#ffffffad',5)
  L([(40,-5),(43,-12,47,-6)],INK,5)
  P([(39,27),(52,43,40,45),(28,46)],skin,INK,4)
  D(-43,72,3,INK,None)
 else:
  P([(44,6),(72,29,82,35),(84,48,36,46)],skin,INK,5);L([(49,39),(58,39)],shade,4)
  for i in range(3):D(-64+i*12,47+i%2*6,2.5,INK,None)
 mouth(39,78 if not b else 79,op,exp,phase,.95 if b else 1.03)
 if not b and t>39.48:
  with tr(-10,-188,.09*sin(7*t),pop(39.48,.43)):bow()
def hand(x,y,angle,f,style,size=1):
 with tr(x,y,angle,size):
  if style=='phone':
   E(-15,5,31,43,f)
   box(-31,-100,77,138,16,'#744eaa',INK,7)
   box(-24,-93,63,124,11,'#ae96ff',None)
   box(-17,-87,34,41,9,INK,None)
   D(-5,-75,6,MINT,None);D(6,-58,6,'#9088ff',None)
   for i in range(3):box(18-i*3,-24+17*i,42,20,10,f,INK,4)
   E(-33,0,13,28,f,INK,4)
   return
  if style=='point':
   P([(-18,23),(-38,6,-26,-42),(-27,-85,0,-91,0,-54),(3,-25),(26,-21,38,10),(27,38,-18,23)],f,INK,6)
  elif style=='open':
   P([(-17,26),(-30,17,-32,4),(-47,-21,-63,-30,-48,-39),(-39,-47,-26,-26),(-33,-67,-15,-69),(-6,-66,-6,-34),(0,-79,23,-68),(29,-58,16,-25),(34,-57,46,-42),(56,-34,29,13),(20,36,-17,26)],f,INK,6)
   L([(-20,-11),(1,-9,4,8)],INK,4)
   return
  else:E(0,0,33,34,f,INK,6)
  for i in range(3):box(0+i*11,-29+i*3,17,33,9,f,INK,4)
  P([(-27,6),(-38,-29,-18,-24),(8,-19),(24,-12,12,-1),(-6,-1),(-10,9)],f,INK,4)
def arm(p,f,shade,skin,style,angle):
 L(p,INK,67);L(p,shade,55)
 with tr(0,-6):L(p,f,43)
 x,y=p[-1][-2:]
 with tr(x,y,angle):box(-31,9,62,26,6,shade,INK,5)
 hand(x,y,angle,skin,style,1.09)
def actor(b):
 who='b' if b else 'v'
 op,phase,talk=saying(who)
 win=gate(28.94,31.28,.28)
 shock=gate(30.9,34.3,.3)
 present=S(39.53,39.93)
 jump=bump(29.1,.55)+bump(29.78,.51)
 wind=gate(21.34,28.82,.8)
 if b:
  clothes,shade,skin='#2fdabd','#15869c','#b8614b'
  exp='flat'
  if 5.96<t<8.4 or 35.15<t<36.1 or t>38:exp='smug'
  if 16.8<t<18.62 or 22<t<24.8 or 28.6<t<31.5 or 32.37<t<35.05:exp='wow'
  lean=gate(.1,1.98)+gate(11.04,11.9)+gate(17.27,19.97)+gate(25.8,28.1)+gate(34.3,35.4)
  tilt=-.15*lean+.16*gate(6.2,8)+.16*gate(38.6,41)+.09*gate(43.48,45.2)
  phone=gate(5.81,8.1,.33)
  look=1-.77*phone;up=.82*phone-.26*gate(11.1,13.87)-.4*gate(17,20)
  shift=23*lean-35*wind-27*gate(28.57,36.1,.34)+12*S(36.54,37.34)
  dy=10*lean-19*bump(28.64,.46)+6*phone
  blinks=[1.99,5.73,7.98,11.81,14.14,16.6,20.19,25.79,28.24,31.53,36,39.02,42.5,44.1]
  if t>40:up=-.28
 else:
  clothes,shade,skin='#fffae8','#9fa9df','#ffba80'
  exp='smug'
  if t<2.02 or 6.6<t<8 or 31<t<36.8:exp='wow'
  if 11.64<t<14.37 or 18.75<t<20.29 or t>39.58:exp='sad'
  if t>44.16:up=0;exp='wow'
  if 37.1<t<38.75:exp='flat'
  if 39.7<t<40.95:exp='wow'
  lean=gate(2.2,4.11)+gate(8.25,10.43)+gate(14.23,16.76)+gate(20.15,21.4)+gate(29.1,30.6)
  tilt=.13*lean-.15*win+.18*gate(12.1,14.1)+.22*present-.16*shock
  look=1-.98*gate(12.47,13.9)-1.18*gate(39.86,40.95)
  up=-.27*gate(9,11.61)+.64*gate(12.25,14.5)-.95*gate(39.85,40.9)+.3*gate(40.94,42.94)
  shift=24*lean-15*wind-33*shock-24*S(28.7,29.08)
  dy=-28*jump+9*lean+40*gate(12.1,14.01)+44*present-20*shock+20*bump(39.6,.51)
  blinks=[.77,2.12,4.12,6.48,7.84,11.94,14.2,16.77,19.25,21.33,25.72,28.55,30.71,36.71,39.54,40.78,42.29,43.99]
 blink=max(bump(j,.165) for j in blinks)
 nod=sin(5.27*t+int(b))*4+op*7+talk*sin(13*t)*3
 dy+=nod+wind*sin(25*t)*4
 tilt+=.028*sin(4.78*t+int(b))+.038*op-wind*.14
 baseX=(1011+13*S(28.24,28.73)) if b else (268-36*gate(28.22,30.66,.38)-13*S(30.66,31.1))
 with tr(baseX,303,0,-1 if b else 1,1):
  # braço distante
  with tr(shift*.37,dy*.51):
   if b:
    arm([(-78,227),(-185,249,-198,342,-103,365)],clothes,shade,skin,'fist',1.86)
   else:
    lift=win+gate(21.66,25.36,.35)
    arm([(-86,218),(-163,251,-189,345-155*lift,-139-68*lift,362-309*lift)],clothes,shade,skin,'fist',-.5)
   # tronco
   P([(-146,480),(-145,306,-156,197,-63,175),(30,155,109,179,120,247),(151,457)],clothes,INK,8)
   P([(-141,450),(-129,212),(-92,230,-79,360),(-69,428)],shade,None)
   if b:
    P([(-94,179),(-192,102,-206,219,-106,250),(-60,285,23,251),(88,231,102,163,57,160)],shade,INK,7)
    P([(-71,182),(-73,235,22,236),(71,196,56,171)],'#493474')
    for a in [-57,49]:
     L([(a,227),(a+9,301+9*sin(4*t+a))],INK,10);L([(a,227),(a+9,301+9*sin(4*t+a))],W,5)
    P([(-69,366),(-51,341),(51,341),(71,366)],None,shade)
   else:
    P([(-69,165),(51,169),(66,457),(-34,457)],'#473081')
    P([(-71,170),(-105,243),(-66,249),(-91,278),(0,402),(-36,187)],clothes)
    P([(55,176),(103,234),(77,246),(92,272),(23,397),(22,181)],clothes)
    L([(-117,319),(-63,316)],INK,5)
    for i in range(2):L([(-104+i*16,312),(-108+i*16,289)],[R,VIO][i],9)
   P([(-51,99),(-47,185),(-10,232,37,184),(39,93)],skin)
   if not b:box(-58,168,107,39,13,'#392466')
  with tr(shift,dy,tilt,1-.035*op+.04*blink,1+.04*op-.055*blink):
   head(b,op,phase,exp,look,up,blink,wind)
   if exp=='wow' and (b and t<28 or not b and 31<t<35):
    with tr(-164,31+17*sin(8*t),.42):P([(0,-17),(-36,30,32,29,0,-17)],'#82eaff',INK,4)
  # braço de gestos
  if b:
   gesture=gate(.39,2.1)+gate(11.04,11.9)+gate(17.4,19.16)+gate(26.11,28)+gate(34.43,35.4)+gate(38.21,38.84)
   x=171+gesture*10+phone*32-52*gate(38.05,39.08)-62*gate(34.32,35.5);y=355-gesture*184-phone*235
   style='phone' if 5.94<t<8.26 else 'open' if gesture>.14 else 'fist'
   a=.18+gesture*.87+.13*sin(t*6)
  else:
   point=gate(2.21,5.75)+gate(7.9,10.58)+gate(14.42,15.76)+gate(20.23,21.72)
   show=gate(15.94,18.4)+gate(21.87,25.58)+gate(41,42.89)
   x=170+14*show+15*point-3*win-43*gate(41.05,42.8)
   y=356-244*point-159*show-314*win
   a=.18+.09*sin(7*t)+show*.93+point*.26-.04*win
   style='point' if point>.25 else 'open' if show>.17 else 'fist'
  x+=shift*.59;y+=dy*.63+op*11+9*sin(t*4)
  arm([(81+shift*.38,233+dy*.47),(109,283+dy*.44,167,347+dy*.3,x,y)],clothes,shade,skin,style,a)
def slice_icon():
 P([(-77,-51),(-3,79),(17,44),(17,59,34,61,34,41),(34,17),(77,-51),(0,-98,-77,-51)],Y,INK,6)
 P([(-75,-43),(-16,-79,76,-42),(89,-46,83,-66),(0,-117,-89,-65),(-90,-45,-75,-43)],'#fa9540',INK,6)
 for x,y in [(-34,-26),(28,-35),(1,12)]:D(x,y,14,R,INK,4)
def intro():
 if t<2.4:
  z=pop(.18,.44)*(1-S(2,2.4))
  if z>.001:
   with tr(650,244+7*sin(t*4),-.12+.08*sin(t*5),z):
    D(154,81,11,W);D(129,61,18,W);E(0,0,126,122,W,INK,7)
    with tr(0,1,.15):slice_icon()
    for x,y in [(-80,42),(73,62),(91,-6)]:star(x,y,13,'#ff9149')
 if 2.2<t<6.31:
  with tr(641,245+12*sin(4*t),.14*cos(t*4),pop(2.2,.41)*(1-S(5.88,6.31))):
   box(-16,-136,32,44,5,'#a78ac8');box(-28,-142,56,20,5,Y)
   D(0,0,111,'#b65fc9',INK,8);D(0,0,94,W)
   for i in range(12):
    with tr(0,0,i*pi/6):L([(0,-80),(0,-70)],INK,5)
   with tr(0,0,(t-2)*6):L([(0,10),(0,-63)],R,9)
   D(0,0,9,INK)
   with tr(0,51,0,pop(3.82)):
    box(-126,-22,252,57,11,INK)
    txt(0,5,'IA × IA',40,Y)
 if 6.05<t<8.14:
  with tr(651,242+sin(t*5)*8,-.11,pop(6.05)*(1-S(7.73,8.14))):
   box(-124,-61,248,122,29,INK,MINT,6)
   L([(-15,-30),(-1,-15),(25,-41)],MINT,10)
   txt(0,19,'PEDIDO FEITO',28,W)
def tomato(x,y,z,r):
 with tr(x,y,r,z):
  E(0,0,59,53,'#e72a48',INK,6);E(-3,-8,51,38,'#ff5043',None)
  star(0,-43,37,'#69ed61',5,.34,-pi/2,INK,4)
  for i in [-1,1]:
   with tr(i*21,-3,-i*.32):E(0,0,12,15,W,INK,4);D(-i*3,2,6,INK,None);L([(-14,-15),(14,-15)],INK,6)
  E(0,25,16,9,INK);E(0,29,9,4,'#ff9a8c',None)
  L([(-48,-11),(-43,-19)],'#ffb097',5)
def revolt():
 u=(1-S(13.8,14.32))*pop(8.24,.64)
 if u<.001:return
 with tr(640,327,0,u*.94):
  glow(0,0,295,'#ffe75090')
  for j in range(3):
   n=[5,4,3][j]
   for i in range(n):
    x=(i-(n-1)/2)*(71+21*j)
    y=-90+85*j-abs(20*sin(t*8+i+j))
    tomato(x,y,.68+.2*j,sin(t*8+i+j)*.2)
  if t<11.16:
   with tr(0,-206,.035*sin(t*8),pop(8.6)*(1-S(10.84,11.16))):
    box(-165,-32,330,64,19,INK,MINT,5)
    number=round(1e9*S(8.72,10.1))
    txt(0,0,f'{number:,}'.replace(',','.'),37,MINT,maxw=309)
  if t>11.64:
   with tr(1,-74-16*sin(7*t),.1*sin(9*t),pop(11.64,.42)):
    box(-9,-45,18,194,2,'#db7e45')
    box(-121,-129,242,113,3,W,INK,7)
    txt(0,-67,'NÃO!',68,'#df2540',italic=True)
    for i in [-1,1]:
     with tr(i*138,-94,i*.24):
      for a in [-.42,.42]:L([(0,a*17),(i*26,a*52)],Y,8)
   tomato(0,93-19*abs(sin(t*8)),1.28,.05*sin(t*10))
def shop():
 # dobra a loja em sanfona
 progress=S(16.27,17.33)
 u=pop(14.71,.48)*(1-S(19.7,20.26))
 if u<.001:return
 with tr(640,294+11*cos(6*t)-95*S(19.52,20.19),-.14*cos(t*3)+S(19.56,20.25)*5,u):
  for i in range(4):
   with tr(0,0,t*1.1+i*pi/2):
    arc(0,0,202+i*5,.1,1.15,MINT,5)
    star(196,25,10,Y)
  with tr(0,0,0,1-progress*.19,1):
   for j in range(3):
    with tr((j-1)*100,0):
     c.transform(ca.Matrix(1,(1 if j==1 else -1)*progress*.81,0,1,0,0))
     box(-50,-72,100,183,2,['#ffbb65','#e0804d','#ffbb65'][j],INK,6)
     box(-35,3,70,107 if j==1 else 71,4,'#395187')
     L([(-23,43),(2,16)],'#87eee9',7);L([(-14,57),(15,26)],'#87eee9',5)
     if j==1:D(19,64,6,Y)
     for i in range(3):
      x=-50+i*33.33
      box(x,-66,34,53,11,[R,W][(i+j)%2],INK,4)
     box(-51,102,102,16,4,W,INK,4)
  with tr(-6,-125-19*progress,.19*progress):
   box(-143,-35,286,70,15,'#c73159',INK,7)
   txt(0,-2,'PIZZARIA',43,W,maxw=249)
  if progress>.32:
   for i in [-1,1]:
    star(i*150,96,26*progress,Y,7,.42,t*4,INK,4)
def portal():
 z=pop(21.33,1.06)*(1+.16*bump(22.25,.45)+.35*bump(28.35,.62)-.43*S(43.87,44.53))
 if z<.001:return
 with tr(640,293,0,z):
  glow(0,0,506,'#6bfff4c7')
  D(0,0,240,'#161037',INK,10)
  for i in range(18):
   h=(i/18+t*.53)%1
   r=20+211*h*h
   x=47*(1-h)*cos(t*3-4*h);y=47*(1-h)*sin(t*3-4*h)
   arc(x,y,r,i*3+t*2,i*3+5+t*2,['#38248d','#5246a9','#5a2992'][i%3],3+h*9)
  for i in range(56):
   a=i*81+t*.94;h=((i*27/56+t*1.1)%1);r=(18+205*h)
   L([(r*cos(a),r*sin(a)),(r*.88*cos(a-.063),r*.88*sin(a-.063))],MINT if i%3 else W,h*4)
  for i in range(3):
   D(0,0,241-i*7,None,['#8055ed','#59faf6','#fffdda'][i],9 if i<2 else 4)
  for i in range(9):
   a=i*tau/9+2*t;arc(0,0,254,a,a+.37,MINT,4)
   star(245*cos(a),245*sin(a),10+4*sin(i+t*7),W)
  if t<28.38:
   for i in range(6):
    a=t*2.1+i*tau/6;d=168+12*sin(t*4+i)
    with tr(cos(a)*d,sin(a)*d,a+1,.25):slice_icon()
   with tr(0,0,-.13*sin(t*3),pop(22.58,.36)*(1-S(27.86,28.35))):
    D(0,0,98,'#271757',MINT,6)
    for i in range(12):
     with tr(0,0,i*pi/6):L([(0,-83),(0,-73)],Y,5)
    with tr(0,0,-9*t):L([(0,0),(0,-65)],W,8)
    with tr(0,0,-2*t):L([(0,0),(0,-45)],R,12)
    D(0,0,10,Y)
    if t>26.34:
     with tr(0,0,.12,pop(26.34)):
      box(-141,-43,282,86,15,INK,Y,5)
      txt(0,-16,'ENTREGA',29,Y)
      for k in range(3):
       j=-62+k*61;L([(j-14,21),(j+16,21),(j+4,10),(j+16,21),(j+4,32)],MINT,6)
def food():
 z=pop(28.44,.66)
 if z<.001:return
 op,phase,talk=saying('p')
 lean=gate(31,34,.25)+gate(35.73,38.5,.29)+gate(42.9,44.14)
 with tr(640+6*sin(t*3)+10*gate(28.33,30.61,.27),298+10*sin(t*5)-20*lean+op*8,.062*sin(4*t)-.14*gate(42.89,44.3)+2*pi*(1-S(28.45,29.05)),z*(.93+.07*lean)):
  # luvas, canhotos e botinhas
  for i in [-1,1]:
   with tr(i*66,139,i*.25+.2*sin(9*t+i)):
    L([(0,0),(0,54)],INK,19)
    with tr(0,56,0,i,1):
     P([(-14,-8),(41,-23,54,15),(51,24,-14,24)],R,INK,7)
     box(-17,14,71,14,6,W)
  for sign in [-1,1]:
   with tr(0,0,0,sign,1):
    lift=(gate(35.39,38.87) if sign==1 else gate(31.12,33.21)+gate(39.03,40.28))
    x=173;y=77-lift*107+sin(8*t+sign)*12
    L([(123,21),(196,25,191,y+23,x,y)],INK,17)
    if sign==1 and t>30.78:
     with tr(x-3,y+29,.12*sin(t*6),pop(30.78)):
      P([(-38,-18),(37,-18),(37,100),(25,90),(13,100),(0,90),(-15,100),(-26,90),(-38,100)],W)
      for j in range(5):L([(-24,17+j*11),(22-(j%2)*12,17+j*11)],'#7d659b',4)
    hand(x,y,.22,'#fff5da','point' if lift>.2 else 'fist',.75)
  with tr(0,0,0,1-.035*op,1+.035*op):
   D(0,0,166,'#bd4a31',INK,9);D(0,-6,158,'#f38a33',None)
   for i in range(16):
    a=i*tau/16
    arc(0,-5,148,a,a+.164,'#ffbb57',9)
   D(0,-5,136,'#ed472b',INK,5)
   D(0,-6,127,'#ffce39',None)
   for x,y,l in [(-97,70,44),(-70,97,45),(47,95,59),(69,79,43),(103,48,49)]:
    box(x-10,y,21,l,10,'#ffce39',None)
   for i in range(7):
    a=i*tau/7-1.45
    with tr(cos(a)*105,sin(a)*104-5,a):
     D(0,0,23,'#e73b33','#a7332a',4)
     for x,y in [(8,2),(-8,-7),(-5,12)]:D(x,y,4,'#ff8360',None)
     P([(-12,34),(25,18,4,66),(-16,59,-12,34)],'#3cb753','#237550',3)
   look=1 if 34<t<38.84 else -1
   for i in [-1,1]:
    with tr(i*42,-18):
     E(0,0,38,45,W,INK,6);E(look*14,4,12,18,INK,None);D(look*14-4,-1,4,W,None)
     with tr(0,-5-10*op,i*.13):
      P([(-39,2),(-42,-62,42,-63,39,2)],'#f79a3c',INK,6)
     L([(-35,-54-i*look*9),(0,-68,34,-51+i*look*9)],INK,9)
   mouth(0,53,op,'flat' if t<35 or t>42.31 else 'smug',phase,1.1)
def sparks():
 for at,x,y in [(8.32,638,329),(16.8,644,312),(21.74,640,271),(28.51,642,307),(39.49,238,139)]:
  d=(t-at)/.63
  if 0<d<1:
   for i in range(18):
    if at==16.8 and 11<=i<=16:continue
    a=i*tau/18;r=(90+200*d**.55)*(.55 if at>39 else 1)
    star(x+r*cos(a),y+r*sin(a)+40*d*d,(1-d)*25,[W,Y,MINT][i%3],5,.47,a+t*5,INK,2)
def stamp():
 if t<44.07:return
 with tr(253,584,-.16,1+.23*(1-S(44.07,44.22))):
  box(-197,-46,394,92,12,W,INK,9)
  box(-190,-39,380,78,6,None,'#db2045',6)
  txt(0,-1,'DEVOLVIDO',51,'#db2045',maxw=349)
