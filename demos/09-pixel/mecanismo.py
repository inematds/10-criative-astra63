from circuito import *
def wheel(x,y,s,a):
 for j,c in [(0,ink),(2,'8f6674'),(3,'d29569'),(5,'513147'),(7,'282840')]:circ(x,y,s-j,c)
 for i in range(6):
  u=cos(a+pi*i/3);v=sin(a+pi*i/3)
  line(x,y,x+u*(s-4),y+v*(s-4),'a36558',3)
  dot(x+u*(s-3),y+v*(s-3),cream)
 circ(x,y,7,ink);circ(x,y,5,'6c8196');circ(x,y,3,'383857')
 line(x-cos(a)*3,y-sin(a)*3,x+cos(a)*3,y+sin(a)*3,'a5d5c6',2)
def pulley(t,dist):
 # lados da correia dentada, presos a folhas opostas
 for x in [51,333]:
  wheel(x,37,20,dist/20)
 for j,y in enumerate((17,57)):
  box(51,y-3,333,y+3,ink);line(51,y-1,333,y-1,'b75739',2)
  for x in range(51,329,7):
   u=x+round((dist*(1-2*j))%7)
   box(u,y-1,u+3,y+1,'ffbc55');line(u,y-1,u+3,y-1,'ffdf88')
 for x,y in [(84+dist,17),(300-dist,57)]:
  box(x-7,y,x+7,80,ink);steel(x-5,y,x+5,80)
  bevel(x-12,y-7,x+12,y+6,ink,3);bevel(x-10,y-5,x+10,y+4,'b34e35',2);line(x-8,y-4,x+8,y-4,'ffa355',2)
  for dx in (-6,6):bolt(x+dx,y)
  bevel(x-19,69,x+19,81,ink,4);bevel(x-17,71,x+17,79,'495475',3)
  for dx in (-11,11):bolt(x+dx,75)
 for i in range(6):
  x=142+i*7
  box(x,31,x+5,42,ink);box(x+1,33,x+3,39,mint if i<(int(t*3)%7) else '235065')
 glow(160,38,43,23,'1db485',.32)
@lru_cache(1)
def machine():
 im=draw(blank(384,216,ink))
 # gabinete de aço
 grad(0,0,383,215,['1a162e','373b64','282c47','12152a','34274e'])
 for y in [0,3,65,68,76,81,193,197,200,205,211]:
  line(0,y,383,y,'0f1529',3);line(0,y+1,383,y+1,'54607d')
 for x in range(12,384,50):
  for y in (6,65):bolt(x,y)
 for j in (0,1):
  u=58+j*244
  for i in range(3):
   y=30+i*7
   path(ink,u-19,y-10,u-6,y-10,u+5,y,u+40,y,w=6)
   path(['2d8198','b95140','1b6376'][i],u-19,y-10,u-6,y-10,u+5,y,u+40,y,w=3)
  for x in [u+9,u+15]:
   line(x,25,x,48,'0e142b',4);line(x,25,x,47,'708598')
 bevel(9,9,66,61,ink,4);bevel(12,12,63,58,'5b5169')
 for y in range(17,58,6):line(14,y,37,y,'10172a',3);line(14,y-2,35,y-2,'8ba4ad')
 bevel(117,24,271,49,ink,6);bevel(119,26,269,47,'272d48',5)
 for i in range(8):
  box(206+i*6,31,208+i*6,43,'14162c')
 for x in (128,260):bolt(x,36)
 for x in (0,286):
  pal=['201c3a','3d4269','55476a','211b38']
  grad(x,82,x+97,191,pal,0,6)
  for u in (x+7,x+22,x+63,x+81):steel(u,82,u+10,192,1)
  for y in (95,174):
   box(x,y,x+98,y+10,ink);line(x,y+1,x+97,y+1,'895869')
   for u in (x+16,x+74):bolt(u,y+5)
 for x in (8,366):
  bevel(x,100,x+9,169,ink);box(x+3,105,x+6,165,'ffb446');line(x+4,105,x+4,165,cream)
  glow(x+3,132,43,80,'ef6820',.62)
 box(93,80,290,193,ink)
 for x in (93,281):steel(x,83,x+9,189,2)
 for y in [193,195,201,208]:line(0,y,383,y,'8c6579')
 return im
def mechanism(t):
 city();im=draw(machine().copy())
 put(city().crop((170,57,348,170)),103,81)
 close=ease(22.13,24.48,t)
 for j in (-1,1):
  x=r(192+89*j*(1-close))
  if j<0:x-=89
  wing(x,81,89,110,j>0)
  if j==1:line(x+1,82,x+1,190,'efab77')
  else:line(x+87,82,x+87,190,'efab77')
  for q in (22,67):
   line(x+q,93,x+q,179,'2c2d51')
   line(x+q+1,93,x+q+1,179,'595579')
  path('9a6979',x+22,136,x+44,114,x+66,136,x+44,158,x+22,136)
  path('272449',x+27,136,x+44,119,x+61,136,x+44,153,x+27,136)
  line(x+44,116,x+44,156,'865c75')
 pulley(t,89*close)
 # fases didáticas
 if t<22.24:
  f=ease(14.6,15.0,t)*(1-ease(21.95,22.24,t))
  im=draw(darken(im,f*.40))
  x=192;y=r(114-13*(1-f))
  if f>0:
   circ(x,y,52,'131129');circ(x,y,50,'905463');circ(x,y,48,'372742');circ(x,y,44,'100f27')
   progress=ramp(15.14,19.38,t)*.72+.28*ease(20.56,21.25,t)
   for i in range(60):
    a=i/60*2*pi
    c=('ffbb3f' if i<43 else mint) if i<progress*60 else ('73505b' if i<43 else '244958')
    rad=44
    line(x+sin(a)*37,y-cos(a)*37,x+sin(a)*rad,y-cos(a)*rad,c,3)
   for i in range(12):
    a=i*pi/6
    line(x+sin(a)*29,y-cos(a)*29,x+sin(a)*32,y-cos(a)*32,'e0bca0',2)
   a=progress*2*pi
   line(x,y,x+sin(a)*35,y-cos(a)*35,'fff3cf',3);circ(x,y,5,yellow)
   star(x+sin(a)*41,y-cos(a)*41,5)
   if t<19.45:
    caption('EM MUITOS ELEVADORES',192,y-80,2,cream)
    text('TEMPO MÍNIMO',192,y+65,3,yellow,1,o=3,shadow=3)
   else:
    xx=r(84-(1-out(19.45,19.87,t))*25)
    circ(xx,118,30,ink);circ(xx,117,28,'fba02e');circ(xx,116,24,'803449');circ(xx,115,21,yellow if t>20.56 else '96a8c0')
    triangles(xx,114,12,ink)
    if t>20.56:glow(xx,114,55,62,'ff7615',.66);star(xx+16,94,4+2*cos(t*14))
    else:
     radius=(t-19.45)*.91
     for i in range(8):
      a=i*pi/4+radius*1.41
      star(xx+cos(a)*(42-8*radius),115+sin(a)*(42-8*radius),3+2*sin(a*2+t*9),yellow)
     glow(xx,116,58,62,'ee6721',.3+.16*sin(t*11))
    caption('1 TOQUE',xx,y-50,2)
    caption('PODE ENCURTAR',218,y-80,2,cream)
    text('A ESPERA',192,y+64,3,mint,1,o=3,shadow=3)
    if t>20.57:
     for j in range(3):
      u=275+j*16+wobble(t,2,14)
      path(mint,u,99,u+14,114,u,129,w=6)
 if t>22.24:
  a=out(22.24,22.6,t)
  u=round(192+13*(1-a))
  bevel(u-139,157,u+139,193,ink,6)
  text('VELOCIDADE NORMAL',u,168,2,cream,1,shadow=2)
  for j in range(3):
   x=u-127+6*j;line(x,171,x,179,mint,3)
  if t>=24.48:glow(192,132,65,108,'fe9056',.30*(1-ramp(24.48,25.07,t)))
 return im
def wobble(t,a,f):return r(a*sin(t*f))
def curtain(im,t,reveal=1,block=None,openup=0,lit=1):
 draw(im)
 for j in range(12):
  y=39+j*12
  if y>40+142*reveal:continue
  hot=block and y>=block[1]
  x1=171; x2=340
  for x in (168,343):
   box(x-3,y-4,x+3,y+4,'09172a');box(x-1,y-2,x+1,y+2,'125869')
   col='ff452e' if hot and x>300 else '29e9f5'
   circ(x,y,1,cream);glow(x,y,12,10,col,.88)
  end=r(block[0]) if hot else x2
  strength=.72+.20*cos(j*3+t*10)
  if not hot:
   glow(256,y,107,9,'09ebfb',.29*lit)
  line(x1,y,end,y,'8ffff6' if not hot else 'ff674b')
  h=(t*1.6+j*.044)%1
  x=r(x1+h*(end-x1))
  glow(x,y,23,5,'38cfef' if not hot else 'fe512b',strength)
  line(x,y,min(x+5,end),y,'ffffff')
  if hot:
   glow(end,y,20,16,'ff2014',.8)
   star(end,y,2+round(1.6*(1+sin(14*t+j))),yellow)
 return im
def beams(t):
 im=world(t)
 f=ease(30.4,31.22,t)
 im=draw(darken(im,.58*f,'071430'))
 curtain(im,t,ease(30.35,31.65,t))
 im=draw(cam(im,1.22+.12*ease(30.35,33.8,t),255,105))
 if t>30.95:
  y=r(33-13*(1-out(30.95,31.32,t)))
  text('CORTINA DE LUZ',192,y,3,cream,1,o=3,shadow=3)
 if t>32.04:
  text('INVISÍVEL',192,164,3,ice,1,o=3,shadow=3)
 return im
def obstacle(t):
 # detalhe de três feixes interrompidos pela lateral da mala
 m=ease(34.18,35.5,t)
 x=round(361-114*m)
 im=draw(darken(world(t),.65,'080e25'))
 curtain(im,t,1,(x,119) if x<340 else None)
 b=bag(t,True);draw(im)
 # simulação com parte da bagagem em contraluz
 mask=b.getchannel('A')
 shade=Image.blend(b.convert('RGB'),blank(*b.size,'14102b'),.89)
 shade.putalpha(mask)
 put(shade,x-13,52)
 for j in range(3):
  y=135+j*12
  if x<340:star(x,y,r(3+1.8*sin(t*21+j)),yellow)
 im=draw(cam(im,1.94+.45*ease(34,38,t),272,144))
 if t>35.62:
  x=192;y=r(31-15*(1-out(35.62,35.93,t)))
  bevel(45,y-11,339,y+31,ink,7);bevel(47,y-9,337,y+28,'b02849',7)
  text('FECHAMENTO BLOQUEADO',x,y+2,2,cream,1,shadow=2)
  if t>36.28:
   for x in [48,335]:
    y=155;bevel(x-18,y-15,x+18,y+15,ink,7);bevel(x-16,y-13,x+16,y+13,'fc4c35',7)
    text('!',x,y-10,3,cream,1)
 return im
if __name__=='__main__':
 for j,im in enumerate([mechanism(17.55),mechanism(21.18),mechanism(23.52),beams(32.6),obstacle(36.44)]):
  resize(im,768,432).save(f'm{j}.png')
