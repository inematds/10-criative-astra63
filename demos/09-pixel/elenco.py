from mundo import *
skin='f99961';lit='ffc17e';rim='ffe3a4';red='cd5851';low='813555';deep='451e3c'
hair='211731';shade='362346';mid='563159';shine='9e4a61'; edge='fd9162'
def head(t,m='conf',blink=False,look=0,tilt=0):
 im=draw(blank(112,102));f=round(2*cos(t*5))
 # rabo de cavalo
 el(77,30,19,22,ink)
 poly(ink,86,12,96,20,99,35,96,49,99,58+f,108,62+f,103,68+f,91,70+f,80,62,78,51,72,28)
 poly(shade,82,11,92,18,96,26,94,47,96,57+f,101,63+f,105,63+f,98,67+f,91,66+f,83,59,80,41)
 poly(mid,76,10,85,12,92,19,94,32,91,46,93,54+f,87,47,87,34,80,22)
 path(edge,72,10,80,9,88,12,94,19,97,29,96,39)
 path(shine,80,13,87,15,92,23,92,26,w=2)
 path('ffad76',93,25,94,28,92,27)
 path(shade,86,53,87,63+f,94,72+f,101,73+f)
 el(69,24,10,16,ink);el(69,24,8,14,'ffb730');el(71,25,6,12,'ef5d32');el(72,26,3,11,'a9323e')
 line(65,14,71,13,rim,2)
 # volume pelo contorno
 el(44,49,36,35,ink);el(44,47,34,33,hair)
 poly(ink,10,45,4,54,8,54,4,62,20,59,32,36)
 poly(shade,10,47,6,55,13,50,7,60,17,58,20,44)
 # pescoço
 poly(ink,36,72,54,72,56,88,45,95,34,90)
 poly(red,38,75,51,75,53,87,40,90)
 # face
 poly(ink,16,41,55,34,68,60,65,74,54,81,43,86,30,85,19,79,13,72,12,60)
 poly(red,17,43,55,37,66,57,63,72,54,79,41,84,31,83,20,78,15,71,14,58)
 poly(skin,16,49,38,40,55,48,56,67,50,77,41,81,30,81,20,75,15,69)
 poly(lit,17,52,34,44,50,48,51,63,42,71,31,73,17,69,15,65)
 line(17,70,23,77,'ffce83')
 poly(red,15,56,21,46,42,41,52,45,58,61,51,54,44,46,29,52,32,47,18,55)
 # orelha e brinco
 el(62,64,8,9,ink);el(62,64,6,7,skin);el(62,65,4,4,red);path(low,60,65,63,62,65,64);line(65,59,67,61,rim)
 circ(62,73,4,ink);circ(62,73,3,'ffa32c');circ(61,72,1,cream);dot(63,75,red)
 # franja em degraus
 poly(hair,13,39,25,28,48,27,64,32,68,55,61,57,57,66,54,57,49,48,42,43,45,48,35,45,27,51,20,53,25,46,11,52)
 poly(mid,9,46,12,33,24,20,37,16,50,16,63,22,69,31,64,36,47,36,34,32,25,38,30,30,20,36)
 poly(shine,11,37,20,26,29,22,37,21,29,25,26,28,35,25,26,32,18,32,14,39)
 poly(shine,42,20,51,19,62,24,70,31,63,31,56,26,58,32,49,27)
 path('f98962',12,34,19,25,30,19,42,16,52,17)
 path('ffbc7c',13,31,21,23,28,20,w=2)
 path(mid,26,41,18,46,13,47,22,39);path(mid,41,31,39,37,29,45)
 path(shine,56,39,62,43,65,51,w=2)
 path(edge,57,40,64,45,66,52)
 # diadema vermelha
 poly(ink,49,16,56,16,68,23,75,37,74,49,68,56,67,43,63,33,58,24)
 poly('ac3046',51,17,57,18,66,23,73,37,72,48,69,51,68,39,62,28)
 path('ff6050',54,18,63,24,69,35,71,45,w=3);path('ffb874',55,18,63,22,70,32)
 path('ffb65d',52,47,57,42,w=2);path('fff4ae',54,50,59,45,w=2)
 # olhos
 wide=m in ('shock','oops')
 for j,x in enumerate([21,42]):
  y=61 if j else 60
  a=5 if j else 4
  el(x+1,69,5,2,'f47859')
  for u in (0,3,6):line(x+u-2,68,x+u-3,70,'ffaf71')
  if m=='happy' or blink:
   if m=='happy':path(ink,x-a,y+1,x-1,y-2,x+1,y-2,x+a,y+1,w=2)
   else:line(x-a,y+2,x+a,y+2,ink,2)
  else:
   h=8 if wide else 6
   el(x,y,a+1,h,deep);el(x,y+1,a+1,h-1,'fff5dc')
   px=x+look-1
   if wide:
    el(px,y+1,2,4,ink);dot(px,y,cream)
   else:
    el(px,y,4 if j else 3,6,ink)
    el(px,y+3,3 if j else 2,2,'a74b36');el(px,y,2,4,ink)
    line(px-1,y+5,px+1,y+5,'ffbe4d')
    box(px-2,y-3,px,y-1,'ffffff');dot(px+2,y+2,'ffffff')
   path(ink,x-a-1,y-h+3,x-2,y-h,x+a-2,y-h,x+a+2,y-h-2 if j else y-h+1,w=2)
  u=y-10-(3 if wide else 0)
  if m=='conf':
   path(deep,x-a,u+(0 if j else -2),x+a,u+( -4 if j else 2),w=2)
  elif m=='huh' and j:path(deep,x-6,u-4,x-1,u-6,x+6,u-4,w=2)
  else:path(deep,x-a,u,x,u-2,x+a,u,w=2)
 path(low,29,66,28,68,30,69);dot(28,67,'ffcc90')
 if m in ('shock','huh'):
  el(32,76,3,4 if m=='shock' else 2,deep);line(31,78 if m=='shock' else 77,33,78 if m=='shock' else 77,'ff7972')
 elif m=='oops':path(deep,26,76,37,76,39,78,w=2)
 elif m=='happy':
  poly(deep,25,73,41,72,38,79,35,81,30,80);line(27,74,39,73,'fff1c9',2);line(31,79,36,78,pink,2)
 else:path(deep,26,75,32,76,37,74,39,72,w=2);line(30,74,35,74,'fff6dd')
 if m in ('huh','oops'):
  dy=r((t*16)%10)
  poly(ink,69,48+dy,65,56+dy,67,59+dy,71,59+dy,73,56+dy)
  el(69,56+dy,2,2,'5bdaf8');line(69,52+dy,69,55+dy,ice)
 if tilt:im=im.rotate(tilt,center=(44,72),resample=Image.Resampling.NEAREST)
 return im
def hero(t,m='conf',reach=0,walk=0,pull=0,face=False):
 step=round(10*sin(15*t)*walk);jump=round(-abs(4*sin(15*t))*walk+1.3*sin(4*t))
 im=draw(blank(190,190))
 # pés e roupa
 for side in (1,-1):
  x=91+side*11+step*side;y=181+min(0,side*r(8*cos(15*t)*walk))
  u=91+side*10
  path(ink,u,141,u,153,x,y-5,w=19)
  path('2c2246',u,141,u,155,x,y-5,w=15)
  line(u+4,147,x+5,y-8,'654668',4);line(u+7,147,x+7,y-8,'f9925c')
  box(x-7,y-13,x+6,y-7,'bb3f42');box(x-7,y-12,x+5,y-11,'ff7544')
  bevel(x-15,y-8,x+9,y+2,ink,3)
  bevel(x-14,y-7,x+7,y,'e86546',2)
  box(x-13,y-3,x+7,y-1,'fdd694')
  box(x-10,y-7,x-6,y-4,cream);box(x+4,y-6,x+6,y-4,'873047')
  line(x-3,y-8,x-5,y-6,cream);line(x,y-8,x-2,y-6,cream)
 Y=jump
 # braço direito
 ex,ey=113+pull*25+walk*8,132-17*pull+Y
 path(ink,103,104+Y,114,119+Y,ex,ey,w=19)
 path('c4532a',103,104+Y,114,119+Y,ex,ey,w=15)
 path('ff9927',107,103+Y,118,118+Y,ex+3,ey,w=9)
 line(117,109+Y,ex+8,ey-2,'ffd653',3)
 el(ex,ey,8,8,ink);el(ex,ey,6,6,red);el(ex-1,ey-2,5,4,lit)
 poly(ink,70,99+Y,108,100+Y,114,130+Y,112,148+Y,68,148+Y,65,134+Y)
 bevel(69,106+Y,111,146+Y,'b75037',4);bevel(70,103+Y,107,139+Y,'f3861c',5)
 poly('ffbb23',78,105+Y,102,106+Y,103,135+Y,97,137+Y,91,134+Y,76,137+Y)
 box(81,108+Y,86,143+Y,'773338');line(83,110+Y,83,143+Y,'ffe486',2)
 line(93,133+Y,106,128+Y,'8a3930',3);line(94,134+Y,105,130+Y,'ffcd42',2)
 line(108,115+Y,111,131+Y,'ffd94e',2)
 for a in range(70,112,4):line(a,142+Y,a,145+Y,'793037')
 # brasão estrela
 star(98,118+Y,5,cream)
 # cachecol
 f=r(sin(6*t)*3)
 if t<41.48:
  poly(ink,100,95+Y,116,93+Y,130,99+Y,152,94+f,148,102+f,155,106+f,131,113+Y,106,106+Y)
  poly('d72749',102,97+Y,115,95+Y,131,101+Y,149,97+f,145,103+f,150,105+f,131,110+Y,106,104+Y)
  path('ff6250',113,96+Y,131,103+Y,148,98+f,w=3)
  path(rim,116,94+Y,131,100+Y,148,96+f)
 else:
  poly(ink,99,96+Y,118,98+Y,125,115+Y,121,132+Y,114,126+Y,107,131+Y,111,112+Y)
  poly('db2542',101,98+Y,117,101+Y,122,115+Y,120,127+Y,115,122+Y,110,127+Y,114,113+Y)
  path('ff7147',111,101+Y,119,107+Y,122,121+Y,w=2)
 # manga que alcança o botão
 hx=r(64-21*reach);hy=r(132-17*reach+Y)
 path(ink,73,106+Y,62,120+Y,hx,hy,w=22)
 path('cd5625',73,106+Y,62,120+Y,hx,hy,w=18)
 path('ffa422',73,104+Y,60,117+Y,hx,hy-3,w=12)
 path('ffe071',70,103+Y,60,113+Y,hx,hy-7,w=4)
 el(hx,hy,8,10,ink);el(hx,hy,6,8,'8e3943')
 if reach>.2:
  bevel(hx-12,hy-7,hx+2,hy+8,ink,3);bevel(hx-11,hy-5,hx,hy+6,red,2)
  bevel(hx-18,hy-7,hx-6,hy,ink);bevel(hx-17,hy-6,hx-4,hy-2,lit)
  line(hx-9,hy,hx-6,hy,'ffaf75',2);line(hx-9,hy+3,hx-7,hy+3,'ffaf75')
 else:
  circ(hx-3,hy+6,8,ink);circ(hx-3,hy+6,6,red);el(hx-4,hy+4,5,4,skin)
 bevel(66,91+Y,113,110+Y,ink,7);bevel(68,93+Y,111,108+Y,'c52444',6)
 path('ff4b3c',70,98+Y,80,104+Y,101,103+Y,110,96+Y,w=5)
 path('ff9c5b',71,97+Y,80,101+Y,93,101+Y,w=2)
 # cabeça
 blink=any(abs(t-i)<.065 for i in (1.05,3.03,14.3,16,19,24,25.68,28.27,31.1,38.3,41.7,43.15))
 h=head(t,m,blink,0 if m!='huh' else 2, 6 if m=='huh' else (-5 if m=='happy' else 0))
 draw(im)
 if face:
  put(h.transpose(Image.Transpose.FLIP_LEFT_RIGHT),90-68,9+Y)
 else:put(h,43,9+Y)
 return im
def pup(t,alert=False,sleep=False):
 im=draw(blank(70,68))
 b=round(sin(6*t));e=round(2*cos(10*t))
 el(36,56,18,11,ink);el(36,56,16,10,'f2a15b')
 el(37,57,13,9,'fff4c5');el(36,49,18,8,ink);el(36,49,16,6,'149591')
 line(23,51,47,53,mint,2);circ(36,55,4,ink);circ(36,55,3,yellow);dot(35,54,cream)
 for x in (24,47):
  el(x,62,7,5,ink);el(x,62,5,4,'fff1cb');line(x-2,63,x-2,65,'efab74');line(x+1,63,x+1,65,'efab74')
 y=32+b-(3 if alert else 0)
 for a in (-1,1):
  x=35+a*15
  poly(ink,x-a*13,y-12,x+a*6,y-30+e,x+a*10,y-30+e,x+a*13,y-23,x+a*9,y+3)
  poly('ed9143',x-a*9,y-12,x+a*7,y-28+e,x+a*10,y-24,x+a*9,y-5)
  poly('a94e46',x-a*5,y-11,x+a*6,y-23+e,x+a*8,y-10)
  line(x+a*10,y-23,x+a*10,y-10,cream,2)
 el(35,y,26,19,ink);el(35,y,24,17,'eba046')
 poly('ffbe60',12,y,17,y-10,26,y-15,45,y-15,54,y-9,58,y+1,47,y+9,24,y+9)
 poly('fff1cd',31,y-16,37,y-16,43,y+1,53,y+4,58,y+2,53,y+10,43,y+16,25,y+16,15,y+9,12,y+1,25,y+4)
 for x in [23,46]:
  if sleep or (t%2.7<.1):path(ink,x-3,y-1,x,y+1,x+3,y-1,w=2)
  else:
   el(x,y-2,4,5 if alert else 4,ink);box(x-2,y-4,x-1,y-3,cream);dot(x+1,y,'bc8384')
  line(x-2,y-9,x+2,y-10,cream,2);line(x-4,y+4,x+2,y+4,'ff9071',2)
 el(34,y+3,4,3,ink);line(32,y+2,34,y+2,'7e5872')
 if not sleep and not alert:
  el(34,y+10,4,5,ink);el(34,y+11,2,3,'ff6371')
 path(ink,27,y+7,30,y+9,34,y+7,38,y+9,41,y+7,w=2)
 if alert:el(34,y+10,2,3,ink)
 return im
def bag(t,alert=False,sleep=False):
 im=draw(blank(94,130))
 for x in (24,70):
  circ(x,124,5,ink);circ(x,124,2,'76638d')
 for x in (26,42):
  box(x-3,38,x+3,82,ink);box(x-1,38,x+1,82,'73648b');line(x-1,39,x-1,65,'bbf2e2')
 bevel(20,34,47,43,ink,3);line(25,37,44,37,'8e6378',2)
 bevel(13,65,81,121,ink,7);bevel(15,67,79,119,'8a2241',6)
 bevel(16,67,70,116,'e63743',5)
 bevel(18,69,70,111,'ff5948',5);line(21,68,72,68,'ffaa56',2)
 line(74,71,74,113,'501639',2)
 for x in range(21,70,9):
  line(x,76,x,108,'bb2c42',3);line(x+2,76,x+2,108,'ff8251',2)
 for x in (19,65):
  for y in (72,114):
   bevel(x-4,y-4,x+5,y+4,'55213c',2);box(x-2,y-3,x+3,y+2,'893048');dot(x,y,'ffba60')
 # etiqueta + emblema da mala
 poly(ink,50,76,63,81,56,101,42,96)
 poly('68e7ce',51,78,61,82,55,99,44,95)
 line(51,88,57,90,'19787f',3);line(49,92,55,94,'23777a')
 circ(32,100,10,cream);circ(32,100,8,'ffb21b');star(32,100,6,'fffde3')
 h=pup(t,alert,sleep)
 draw(im);sprite(h,50,72,.79,ay=1)
 return im
def cast(im,t,x=112,y=197,s=1,bx=217,by=181,bs=1,m='conf',reach=0,walk=0,pull=0,face=False,alert=False,sleep=False):
 b=bag(t,alert,sleep);h=hero(t,m,reach,walk,pull,face)
 draw(im)
 el(bx,by-1,bs*37,3,ink);el(x,y-1,s*39,5,ink)
 sprite(b,bx,by,bs,ay=1)
 sprite(h,x+5*s,y+6*s,s,ay=1)
 return im
if __name__=='__main__':
 for j,m in enumerate(['conf','huh','happy','shock']):
  im=cast(world(1),1.6,m=m,reach=1 if j==0 else 0,face=j>0,alert=j==1)
  resize(im,1152,648).save(f'c{j}.png')
