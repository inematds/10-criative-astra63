from pixel import *
@lru_cache(1)
def city():
 im=draw(blank(384,216,ink))
 grad(0,0,383,175,['231c5b','503f9d','bb609d','ff876a','ffd48d','a85089'],1,14)
 rng=random.Random(48);rand=rng.randint
 for i in range(115):
  x,y=rand(0,383),rand(0,87)
  if i%12:dot(x,y,'ffd1ae')
  else:star(x,y,2)
 for i in range(29):
  x,y=rand(20,397),rand(51,119)
  c='905092' if y<81 else 'd26489' if y<100 else 'ff9875'
  for j in range(6):
   w=rand(2,29);u=x+rand(-25,25);v=y+rand(-4,4)
   box(u,v,u+w,v+rand(0,2),c)
  line(x+2,y+4,x+18,y+4,'ffb680' if y>=89 else 'dc779e')
 glow(292,86,84,83,'ed6320',.88)
 circ(293,87,23,'ffe89f')
 for dy in [3,9,13,16,18,20]:line(270,87+dy,316,87+dy,'ffa172',1+(dy//16))
 for layer,(c,c2,y0) in enumerate([('ab537e','db6a7f',115),('643976','a24d85',127),('342258','673878',141),('211b44','41255d',157)]):
  x=5
  while x<384:
   w=rand(7+layer*2,16+layer*4)
   y=y0-rand(2,27+4*layer)
   if abs(x-286)<27:y+=15
   if rand(0,2):
    box(x+3,y-4,x+w-2,y,c);line(x+5,y-11,x+5,y,c);dot(x+5,y-11,'ffe099')
   if layer==2 and 212<x<237:
    y=66
    box(x+3,y-5,x+w-4,y,c);box(x+5,y-13,x+7,y,c);line(x+6,45,x+6,y,c);circ(x+6,46,1,'ff8554')
    line(x+4,y-4,x+4,104,'ffb675')
   box(x,y,x+w,172,c);box(x+w-3,y,x+w,166,c2);line(x,y,x+w,y,'fa9281' if layer<2 else 'b55488')
   if layer>=1:
    for u in range(x+2,x+w-4,4):
     for v in range(y+3,165,4):
      if rand(0,3)==0:box(u,v,u+1,v+1,rng.choice([c2,c2,'ffbd6e','ff9664','7ecacd','ffda85']))
    if rand(0,3)==0:line(x+1,y+2,x+1,y+rand(12,31),'e86192')
   x+=w+rand(0,2)
 for y in (130,132,144,146):line(0,y,383,y,'201734')
 for i in range(35,384,21):box(i,131,i+1,165,'231940')
 for x in [81,165,244,325,370]:
  box(x,0,x+4,155,'261939');line(x+5,28,x+5,149,'d36875');line(x,36,x,140,'8d4669')
 box(0,151,383,155,'231633');line(0,151,383,151,'f78c6f')
 grad(0,156,383,182,['694061','bd6472','593157','372344'],1,9)
 for x in range(-12,480,23):
  line(x,156,281+(x-281)*1.52,182,'341f45')
 for y in (158,163,172,173):line(0,y,383,y,'472143')
 for i in range(32):
  x=rand(255,308);y=rand(156,170);line(x,y,x+rand(2,17),y,'f28c6a' if i%2 else 'd47268')
 for x in (174,339):
  el(x,165,20,3,'281a40')
  poly('191731',x-11,145,x+11,145,x+7,165,x-7,165)
  box(x-5,146,x+6,160,'43305a');line(x-7,148,x-5,161,'945276',2)
  box(x-11,144,x+11,148,'291838');line(x-11,144,x+11,144,'fda36f')
  for i in range(14):
   dx=rand(-24,24);dy=rand(-44,-9)
   poly('1a173b',x,144,x+dx//2-5,145+dy//2,x+dx,144+dy,x+dx//2+4,144+dy//2)
   path('365166' if i%3 else '33828b',x,144,x+dx//2,141+dy//2,x+dx,145+dy)
 return im
def steel(x,y,X,Y,k=0):
 stops=[['151632','354065','637999','36385a','222242','54537b','20203e'],['101528','4c4165','a06075','4d3250','402443','221b3b','5d3e57'],['281733','a95148','ffb85e','ffde8d','c16d50','663147','301836'],['221a3d','414473','7484a6','52658c','393a68','414872','31385d']][k]
 grad(x,y,X,Y,stops,0,5)
def triangles(x,y,s,c):
 for k in (-1,1):
  poly(c,x+k*1.35*s,y-s,x+k*.23*s,y,x+k*1.35*s,y+s)
def littlebutton(x,y,on=False):
 for i,c in enumerate([ink,'f6ac6c' if on else '8593a7','25213c','ffb32f' if on else '49597c']):
  circ(x,y,7-i,c)
 triangles(x,y,2.8,'391b31' if on else 'e2d5c6')
 if on:glow(x,y,14,12,'ed6610',.65)
@lru_cache(1)
def cab():
 im=draw(blank(384,216,ink));rng=random.Random(223)
 # painéis envernizados e frisos
 for x,X in [(0,144),(367,383)]:
  grad(x,0,X,193,['130f2c','593055','502745','331b37','17152e','150f22'],1,9)
  for i in range(190):
   u=rng.randint(x,X);v=rng.randint(17,165)
   line(u,v,u,v+rng.randint(1,31),rng.choice(['402243','40203b','321937']))
  for u in range(x+11,X,31):
   box(u,10,u+3,185,'151329');line(u+2,10,u+2,184,'774055')
  for y in (28,31,143,146,183,186):line(x,y,X,y,'ad5552' if y in (31,146,183) else ink)
  box(x,153,X,163,ink)
  grad(x,151,X,159,['47305b','fad397','b86351','442240','251636'],1,5)
  for u in range(x+11,X,60):
   box(u,159,u+7,166,ink);line(u,159,u,164,'8e4b55')
 for x in (0,95,134,367):
  steel(x,0,x+12,187,1)
  line(x+2,0,x+2,180,'e08060');line(x+4,0,x+4,192,'714453')
  for j in [5,9,16,170,175]:box(x,j,x+12,j+2,'251632')
 # luminárias
 for x in (19,117,381):
  bevel(x-6,16,x+6,89,ink,5);bevel(x-4,18,x+4,86,'a45149',4)
  bevel(x-2,20,x+2,84,'ffb35e',2);box(x-1,23,x+1,82,'fff0b8')
  for y in (22,26,77,81):line(x-5,y,x+5,y,'5a2d42')
  glow(x,52,38,82,'fa6122',.7)
 # console
 bevel(30,33,77,149,ink,5);bevel(32,34,75,146,'b87766',4)
 steel(33,36,74,144,0)
 for x in (36,71):
  for y in (39,141):bolt(x,y,1)
 bevel(39,40,68,57,ink,2);text('12',54,42,2,'ff7945')
 for x in (47,61):
  for y in range(67,110,14):
   circ(x,y+1,6,ink);circ(x,y,5,'95a9bb');circ(x,y,4,'252c4a');dot(x-2,y-2,'eee2cd')
   text(str((109-y)//7+(x==61)+1),x,y-3,1,'ffe0b5')
 littlebutton(47,125)
 circ(62,125,7,ink);circ(62,125,5,'41486c')
 for k in [-1,1]:poly(cream,62+k,122,62+k*4,125,62+k,128)
 for y in (134,136,138):
  for x in range(45,66,3):dot(x,y,ink)
 # pé-direito
 grad(0,0,383,17,['120d23','653047','bb655e','201734','100e27'])
 box(0,11,383,12,'e99864');line(0,14,383,14,'713549')
 for x in (15,85,340):
  bevel(x,2,x+38,7,'261731');box(x+3,4,x+35,5,'ffda91');glow(x+19,4,38,21,'fb8726',.5)
 # piso espelhado
 grad(0,183,383,215,['2b1836','543457','382542','291938'],1,12)
 for x in range(-200,640,42):line(x,183,229+(x-229)*1.64,215,'16132e')
 for y in [185,193,205]:line(0,y,383,y,ink);line(0,y+1,383,y+1,'6e435d')
 for i in range(95):
  u=rng.choice([17,115,350,292])+rng.randint(-15,15)
  v=rng.randint(184,215);line(u,v,u+rng.randint(2,12),v,rng.choice(['a35766','8c5266','714563']))
 glow(280,190,94,39,'de5927',.45)
 # portal
 box(137,0,372,181,ink);steel(140,0,369,176)
 for x in (139,349):
  steel(x,0,x+20,180,3);line(x+2,0,x+2,181,'11132d');line(x+4,0,x+4,181,'fb9874')
  for y in (15,20,160,165):line(x+5,y,x+16,y,'252646')
  for y in (8,173):bolt(x+10,y)
 box(158,0,351,179,'191732')
 grad(160,0,349,29,['5d6685','303153','4c4865','232444','13152d'])
 line(155,1,355,1,'9892a3')
 bevel(224,2,285,23,'ad6f68',4);bevel(225,3,284,22,'120d28',4)
 for j in range(3):path('ff8957',232,9+j*3,236,13+j*3,240,9+j*3)
 text("12",259,6,2,'ffbe68',1)
 glow(255,12,42,17,'ff5a15',.38)
 box(162,26,347,179,ink)
 for x in (164,341):steel(x,27,x+6,178)
 line(165,27,344,27,'ffdd9b',2)
 for x in (169,341):line(x,30,x,178,'ee926d')
 grad(140,177,369,183,['19142d','998498','26233e','655274','241932'])
 return im
def wing(x,y,w,h,right=False):
 if w<1:return
 grad(x,y,x+w-1,y+h,['242445','4f5079','393b61','2a2e54','525278','404062','252443'][::(-1 if right else 1)],0,9)
 for q in (4,8,w-10,w-6):
  if 0<q<w:line(x+q,y,x+q,y+h,'bc7576' if q in (4,w-6) else '191d3c')
 for q in (20,25,h-24,h-19):line(x,y+q,x+w-1,y+q,'373659')
 edge=x if right else x+w-1
 line(edge,y,edge,y+h,'0c112d',2)
 if w>2:line(edge+(2 if right else -2),y,edge+(2 if right else -2),y+h,'f69b76')
def world(t,close=0,button=False):
 city();im=draw(cab().copy())
 put(city().crop((170,30,341,177)),170,30)
 # véhicule aérien
 x=(t*16+98)%315+80;y=71+3*sin(t*1.8)
 if 181<x<328:
  line(x-9,y+1,x+7,y+1,'4e254f',2);line(x-3,y-1,x+3,y-1,'472351',2)
  line(x-2,y-1,x+2,y-1,'7cfdec');line(x-14,y+1,x-9,y+1,'ff9580')
 for x,y in [(218,58),(224,46),(309,76),(196,96)]:
  glow(x,y,5,6,'ff674b',.7+.3*sin(t*7+x))
 w=r(86*close)
 if w:
  wing(170,30,w,146);wing(341-w,30,w,146,True)
 glow(255,28,117,10,'ffac64',.42)
 if button:littlebutton(47,125,True)
 for i in range(27):
  x=r((i*89+2*sin(i+2*t)+t*4)%384);y=r((i*99-t*(3+i%6))%216)
  if sin(i*6+2*t)>.2:dot(x,y,'ffc683' if i%3 else 'fff1c0')
 return im
if __name__=='__main__':resize(world(0),1152,648).save('fundo.png')
