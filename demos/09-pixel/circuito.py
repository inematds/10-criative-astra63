from elenco import *
FIRST=4.2
HITS=[9.3,10.53,10.80,11.03,11.23,11.40,11.57,11.73,11.9]
LATCH=6.9
@lru_cache(1)
def panel():
 im=draw(blank(384,216,ink))
 steel(0,0,383,215,1)
 for x in (8,23,47,311,363):steel(x,0,x+13,215,2)
 steel(38,0,341,215,3)
 rng=random.Random(12)
 for j in range(600):
  x=rng.randint(40,332); y=rng.randint(0,216)
  line(x,y,x,y+rng.randint(2,30),rng.choice(['434776','494e76','424366','313259','636d8a']))
 for x in [39,43,52,323,331,336]:
  line(x,0,x,215,'20203a',2);line(x+2,0,x+2,215,'fca473')
 for x in (77,297):
  for y in (18,197):bolt(x,y,6)
 for x in (129,291):
  for y in (-45,264):
   circ(x,y+2,63,ink);circ(x,y,61,'60617e');circ(x,y,56,'253159')
 circ(291,113,68,ink);circ(291,110,65,'a3b1be');circ(291,112,62,'3a3a60');circ(291,113,56,ink);circ(291,113,50,'5a6485');circ(291,114,47,'323855')
 for k in (-1,1):
  poly('bcdbe0',291+k*25,110,291+4*k,91,291+4*k,129)
 for i in range(3):
  for j in range(2):
   circ(201+i*8,180+j*8,3,ink);circ(201+i*8,179+j*8,2,'adbdd4')
 glow(99,42,131,99,'ea8552',.62)
 return im
def finger(x,y):
 # indicador horizontal
 poly(ink,x,y-10,x+9,y-18,x+22,y-20,x+107,y-20,x+136,y-16,x+170,y,x+226,y+8,x+226,y+116,x+152,y+111,x+70,y+94,x+60,y+79,x+55,y+68,x+55,y+25,x+11,y+21,x,y+13)
 poly(low,x+3,y-9,x+12,y-15,x+24,y-17,x+106,y-17,x+131,y-14,x+170,y+3,x+223,y+10,x+223,y+108,x+154,y+108,x+72,y+91,x+58,y+67,x+58,y+19,x+12,y+18,x+3,y+11)
 poly(red,x+3,y-8,x+11,y-15,x+84,y-16,x+128,y-13,x+171,y+3,x+189,y+28,x+164,y+95,x+88,y+71,x+81,y+18,x+20,y+14,x+6,y+9)
 poly(skin,x+4,y-8,x+20,y-17,x+115,y-15,x+150,y-6,x+179,y+8,x+166,y+49,x+131,y+60,x+112,y+22,x+88,y+12,x+9,y+6)
 poly(lit,x+4,y-8,x+15,y-15,x+107,y-15,x+138,y-11,x+170,y+4,x+183,y+12,x+143,y+9,x+114,y-3,x+60,y-6,x+39,y+1,x+6,y+1)
 path(rim,x+3,y-6,x+12,y-14,x+24,y-16,x+106,y-16,x+130,y-13,x+150,y-6,w=3)
 # unha e articulações
 bevel(x+9,y-12,x+34,y+1,'c55650',4);bevel(x+10,y-12,x+33,y-1,'ffbaa0',3);line(x+16,y-10,x+27,y-10,'fff0bc',2)
 path(red,x+55,y-10,x+51,y-7,x+52,y-3,w=2);line(x+56,y-7,x+55,y-5,red,2)
 path(red,x+86,y-11,x+84,y-8,x+85,y-3,w=2)
 # dedos dobrados
 for j in (2,1,0):
  u=x+50+j*7;v=y+15+j*21
  bevel(u,v,u+58,v+33,deep,10);bevel(u+3,v+3,u+54,v+30,low,8)
  bevel(u+3,v+3,u+49,v+21,red,8);bevel(u+6,v+3,u+44,v+13,skin,4)
  line(u+12,v+4,u+35,v+4,lit,3)
 path(low,x+116,y+16,x+98,y+29,x+93,y+42,x+102,y+55,x+124,y+53,x+136,y+39,w=4)
 poly(skin,x+117,y+12,x+98,y+30,x+96,y+41,x+104,y+52,x+122,y+51,x+149,y+29,x+135,y+18)
 poly(lit,x+118,y+14,x+100,y+31,x+99,y+38,x+111,y+28,x+150,y+22,x+126,y+16)
 bevel(x+100,y+34,x+116,y+46,'ffaf90',4)
 # punho
 poly(ink,x+178,y-2,x+206,y,x+206,y+103,x+158,y+113,x+148,y+97)
 poly('9c2940',x+180,y+2,x+201,y+4,x+192,y+109,x+161,y+109,x+152,y+96)
 for i in range(5):line(x+183+i*5,y+4,x+154+i*5,y+101,'f04f39',2)
 poly(ink,x+198,y-7,x+310,y+3,x+310,y+130,x+172,y+120)
 poly('ffb62c',x+201,y-3,x+310,y+5,x+310,y+128,x+175,y+118)
 line(x+201,y,x+247,y+3,'fff18b',5)
def macro(t,push=0,on=False,flash=0,handx=0,hoty=0):
 im=draw(panel().copy());x=130;y=111;u=x+6-r(6*push)
 for rad,col,dy in [(70,ink,4),(68,'f7ae74',0),(66,'803f4c',1),(62,ink,1),(58,'e46024' if on else '526281',0),(55,cream if on else '99c1cf',0),(52,ink,0)]:
  circ(x,y+dy,rad,col)
 for i in range(38):
  a=i*pi/19
  line(x+63*cos(a),y+63*sin(a),x+65*cos(a),y+65*sin(a),'ffdb82' if i<25 else '4a2c4c',2)
 circ(u,y+3,49,'803240' if on else '25253e')
 circ(u,y,48,'ffcc39' if on else '9dbfca');circ(u,y,45,'ff9335' if on else '616c90')
 circ(u,y-2,43,'ffd750' if on else '40496a')
 if on:glow(x,y,107,104,'ff600c',.55+.14*sin(t*12))
 triangles(u,y,21,'652130' if on else '0c112b')
 triangles(u-1,y-2,20,'34102c' if on else 'e5ffff')
 line(u-31,y+28,u+31,y+28,'fff8b4' if on else '68799a',2)
 if flash:rays(150,109,flash,n=37,inner=41)
 hx=r(189-38*push+handx)
 finger(hx,116+hoty)
 if flash:
  glow(hx,115,62,60,'ff8220',flash*.85)
  for i in range(9):
   a=2*pi*i/9+.6
   star(hx+cos(a)*41,115+sin(a)*42,r((5+i%3)*flash))
  star(hx-1,114,10*flash)
 if on:glow(89,68,41,42,'ffb435',.7)
 return im
def hit(t):
 u=t-FIRST
 if u<0:return macro(t,ease(-.20,0,u),False,0,123*(1-out(-.88,-.21,u)),9*sin(u*10)*(1-ease(-.45,0,u)))
 im=macro(FIRST,1,True,1)
 draw(im)
 if u>.06:
  bevel(207,23,366,72,ink,7);bevel(209,25,364,70,'fc553d',7);bevel(211,27,362,68,'951e3a',6)
  for x in (220,231):box(x,37,x+6,58,'ffe6ac')
  text('1º TOQUE',300,40,2,cream,1,o=1,shadow=2)
 return im
@lru_cache(1)
def pcb():
 im=draw(blank(384,216,'0d2539'));rng=random.Random(834)
 grad(0,0,383,215,['181533','124053','0e3549','1d1b38'])
 for i in range(150):
  x=rng.randint(0,74)*5;y=rng.randint(0,41)*5
  a=rng.choice([-1,1]);b=rng.choice([-1,1]);z=rng.randint(1,6)*4
  u=x+a*z;v=y+b*z
  c=rng.choice(['23737a','144658','235167','145161'])
  path(c,x-34*a,y,x,y,u,v,u+27*a,v,w=rng.choice([1,1,2]))
  circ(u+27*a,v,2,c);dot(u+27*a,v,'192541')
 for i in range(64):
  x=rng.randrange(0,384);y=rng.randrange(0,216)
  if 66<x<310 and 19<y<196:continue
  if i%3:
   box(x-1,y,x+11,y+5,ink);box(x,y,x+10,y+3,'659795');box(x+2,y,x+8,y+3,'291f3c');line(x+3,y,x+7,y,'54394c')
  else:
   circ(x,y+4,8,ink);circ(x,y,7,'154560');circ(x,y,5,'7aaeb6');line(x-3,y-3,x+3,y+3,'253b55');line(x-3,y+3,x+3,y-3,'253b55')
 for x in (12,366):
  for y in (13,201):bolt(x,y,4)
 for x in (41,331):
  for y in (36,174):
   circ(x,y+6,16,ink);circ(x,y,15,'162945');circ(x,y,13,'355579')
   circ(x,y,11,'6388a7');circ(x-1,y-1,10,'aecfc8')
   path('456d8c',x-7,y-6,x,y,x+6,y-6,w=2);line(x,y,x,y+8,'456d8c',2)
   path('ecf7d1',x-8,y-4,x-5,y-8,x+2,y-9)
 for y in (61,154):
  for j in range(5):
   path(['321e37','e15d32','6a3249','ffad28','2a122d'][j],384,y-19+4*j,357,y-19+4*j,340,y+4*j,294,y+4*j,w=4)
 for i in range(19):
  x=84+i*12
  for y in (15,177):
   box(x-1,y,x+7,y+23,ink);box(x,y,x+5,y+20,'63828b');line(x+1,y,x+1,y+20,'e7dea9')
   line(x,y+3,x+5,y+3,'af936b',3)
 for i in range(10):
  y=47+13*i
  for x in (56,306):
   box(x-1,y-1,x+22,y+9,ink);box(x,y,x+21,y+5,'547788');line(x,y,x+21,y,'ffe7ad',2)
 bevel(65,29,318,192,'0b1025',12);bevel(67,25,316,186,'43677d',12)
 bevel(68,26,315,183,'758692',11);bevel(70,29,314,182,'1a2038',11)
 bevel(75,33,309,179,'30374d',9);bevel(77,34,307,178,'21273c',8)
 for x in [81,302]:
  for y in (39,172):bolt(x,y,3)
 bevel(86,71,297,161,'56516b',7);bevel(86,69,297,159,'080a1e',7)
 bevel(89,72,294,156,'0d1f30',5)
 for y in range(75,154,3):line(91,y,292,y,'0a192d')
 for y in [41,61]:line(103,y,280,y,'4f5768')
 text('CONTROLADOR',192,45,2,'ffdd8d',1,shadow=2)
 return im
def board(t,latch=LATCH):
 im=draw(pcb().copy())
 on=t>=latch
 for i in range(4):
  x=354;y=93+i*10
  active=(int(t*5)+i)%5<2
  box(x-5,y-3,x+5,y+3,ink);box(x-3,y-2,x+3,y+1,mint if active else '305565')
  if active:glow(x,y,14,11,'32e491',.68)
 for i in range(3):
  y=85+i*14
  path(ink,0,y,19,y,38,y+16,68,y+16,w=10)
  path(['534264','cf5527','314e6d'][i],0,y,19,y,38,y+16,68,y+16,w=6)
  path(['a4888f','ffbf55','528398'][i],0,y-2,19,y-2,38,y+14,68,y+14,w=1)
 for at in [latch]+[h+.15 for h in HITS]:
  d=(t-at+.56)/.56
  if 0<d<1:
   x=r(69*d);y=99+16*ease(15,40,x)
   glow(x,y,31,29,'ff861c');star(x,y,6)
  if 1<=d<1.55:glow(76,115,48,50,'fbac39',1-(d-1)/.55)
 text('PEDIDO DE FECHAR',192,82,2,'a9dee1')
 bevel(100,106,283,147,'12544e' if on else '222d42',4)
 if on:
  path('2ca78c',120,125,131,136,149,116,w=6);path(mint,120,123,131,134,149,114,w=5)
  text('SIM',207,113,4,mint,2,shadow=3)
  glow(192,128,117,54,'18ed9d',.30+.1*sin(t*7))
  if t-latch<.5:
   for i in range(7):star(93+i*33,102+(-1)**i*13*ramp(0,.5,t-latch),r(5*(1-ramp(0,.5,t-latch))))
 else:
  line(123,127,144,127,'93a2b7',4)
  text('NÃO',209,119,3,'a9bed0',1)
 return im
def split(t):
 n=sum(h<=t for h in HITS)
 dif=min([abs(t-h) for h in HITS])
 k=max(1-ease(0,.11,dif),0)
 left=macro(t,k,True,k*.94,0,1)
 right=board(t)
 im=draw(blank(384,216,'111026'))
 put(resize(left.crop((50,15,221,198)),184,197),-7,15)
 put(resize(right.crop((62,22,321,193)),210,139),173,37)
 # diagonal accent
 poly(ink,172,0,181,0,172,215,163,215)
 line(178,0,169,215,yellow,2)
 bevel(14,11,149,46,ink,5)
 text(str(n+1)+'º TOQUE',81,22,2,yellow,1,shadow=2)
 if n>=1:caption('MESMO PEDIDO',278,187,2,mint)
 return im
if __name__=='__main__':
 for j,a in enumerate([hit(4.4),board(6.5),board(8.0),split(10.54)]):resize(a,960,540).save(f'p{j}.png')
