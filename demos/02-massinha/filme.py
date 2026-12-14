"""Câmera multiplano. As poses e cenários 3D são saídas RGBA do Cycles."""
import cv2 as cv, numpy as np, math, os,sys,time
from math import sin,cos,exp,pi,sqrt
from functools import lru_cache
cv.setNumThreads(3)
W,H=1920,1080
rng=np.random.default_rng(175)
def sat(t):return min(max(t,0),1)
def ramp(t,a,b):
 k=sat((t-a)/(b-a));return k*k*(3-2*k)
def mix(a,b,x):return a+(b-a)*x
def between(t,*keys):
 if t<keys[0][0]:return keys[0][1]
 for i,((a,x),(b,y)) in enumerate(zip(keys,keys[1:])):
  if t<=b:return mix(x,y,ramp(t,a,b))
 return keys[-1][1]
def point(t,keys):return [between(t,*zip([k[0] for k in keys],col)) for col in list(zip(*keys))[1:]]
def window(u):return sin(pi*sat(u))
def arr(a):return np.clip(a,0,255).astype('uint8')
def scale(a,s=1):return cv.convertScaleAbs(a,alpha=max(0,s))
def resize(a,w,h):return cv.resize(a,(int(w),int(h)),interpolation=cv.INTER_LINEAR)
def filt(a,b):return cv.GaussianBlur(a,(0,0),b)
def proc(a):
 rgb=a[:,:,:3].copy()
 rgb=cv.bilateralFilter(rgb,5,24,1.55)
 rgb=cv.addWeighted(rgb,1.24,filt(rgb,1.19),-.24,0)
 alpha=cv.cvtColor(a[:,:,3],cv.COLOR_GRAY2BGR)
 return np.dstack((cv.multiply(rgb,alpha,scale=1/255),a[:,:,3]))
@lru_cache(maxsize=180)
def asset(name):
 a=cv.imread('arte/'+name+'.png',-1)
 if a is None:raise ValueError(name)
 return proc(a)
@lru_cache(maxsize=28)
def plate(name,blur,tone):
 a=asset(name)
 if blur:
  h,w=a.shape[:2];k=2 if blur<6 else 5
  a=filt(resize(a,w//k,h//k),blur/k)
 if tone:
  a=a.copy()
  v=a[:,:,3,None].astype('float32')*(1/255)
  a[:,:,:3]=arr(a[:,:,:3]*(1-tone[3])+v*np.float32(tone[:3])*tone[3])
 return a
def addpatch(screen,layer,x,y,amount=1,mode=0):
 h,w=layer.shape[:2];x,y=round(x),round(y)
 x1=max(0,x);x2=min(W,x+w);y1=max(0,y);y2=min(H,y+h)
 if x1>=x2 or y1>=y2:return
 patch=layer[y1-y:y2-y,x1-x:x2-x];dest=screen[y1:y2,x1:x2]
 if mode==1:
  cv.addWeighted(dest,1,patch,amount,0,dst=dest)
  return
 if amount<.999:patch=scale(patch,amount)
 al=cv.cvtColor(cv.bitwise_not(patch[:,:,3]),cv.COLOR_GRAY2BGR)
 cv.multiply(dest,al,scale=1/255,dst=dest)
 cv.add(dest,cv.cvtColor(patch,cv.COLOR_BGRA2BGR),dst=dest)
def put(screen,name,x,y,w,ang=0,op=1,flip=False,blur=0,tone=None,squash=1):
 if w<=3 or op<.002:return
 a=plate(name,blur,tone) if type(name)==str and (blur or tone) else asset(name) if type(name)==str else name
 h0,w0=a.shape[:2];h=int(h0*w/w0*squash);w=int(w)
 if h<1 or x+w*.83<0 or x-w*.83>W or y+h*.88<0 or y-h*.88>H:return
 if abs(ang)>.1:
  if w0>w*2.7:a=resize(a,w*1.6,h*1.6);h0,w0=a.shape[:2]
  M=cv.getRotationMatrix2D((w0*.5,h0*.5),ang,w/w0)
  if flip:M[:,0]*=-1;M[:,2]+=M[:,0]*-w0
  M[:,1]*=squash
  dw=int(abs(M[0,0])*w0+abs(M[0,1])*h0+2);dh=int(abs(M[1,0])*w0+abs(M[1,1])*h0+2)
  M[:,2]+=[(dw-w0)/2,(dh-h0)/2]
  b=cv.warpAffine(a,M,(dw,dh),flags=cv.INTER_LINEAR)
 else:
  if w>2900:
   left=round(x-w/2);top=round(y-h/2)
   M=np.float32([[w/w0,0,left],[0,h/h0,top]])
   if flip:M[0,0]*=-1;M[0,2]+=w
   b=cv.warpAffine(a,M,(W,H));x=W//2;y=H//2
  else:
   b=cv.resize(a,(w,h),interpolation=cv.INTER_AREA if w<w0*.54 else cv.INTER_LINEAR)
   if flip:b=cv.flip(b,1)
 addpatch(screen,b,x-b.shape[1]/2,y-b.shape[0]/2,op)
@lru_cache(maxsize=36)
def mist(color):
 y,x=np.mgrid[-1:1:169j,-1:1:169j];r=(x*x+y*y)
 return arr(np.exp(-5.3*r)[:,:,None]*np.array(color))
def glow(a,x,y,d,c=(70,176,251),k=1,ar=1):
 if d>1 and k>.001:addpatch(a,resize(mist(c),d,d*ar),x-.5*d,y-.5*ar*d,k,1)
def shine(a,x,y,d,ang=0,op=1):
 if d<1:return
 glow(a,x,y,d*5,(88,216,254),op*.84)
 pp=[]
 for j in range(8):
  b=j*pi/4+ang;r=d*(.17 if j%2 else 1 if j%4 else .72)
  pp.append((round(x+r*cos(b)),round(y+r*sin(b))))
 cv.fillPoly(a,[np.int32(pp)],(202,252,255),lineType=cv.LINE_AA)
def twinkle(a,t,x,y,rad,n=8):
 for i in range(n):
  ph=i*2.399+t*.42;k=(sin(6*t+5.4*i)+1)*.5
  shine(a,x+rad*cos(ph),y+rad*sin(ph),k**2*18+.6,.22*sin(2*t+i))
Y,X=np.mgrid[0:1:270j,0:1:480j].astype('float32')
def water(t):
 x=X;y=Y
 spot=np.exp(-((x-.6-.063*sin(t*.565))**2*6.6+y*y*4.5))
 v=1-.33*(x-.5)**2
 lum=np.clip((1-y*.96)*v,0,1)
 rays=x+.30*y-.018*cos(t*.722)
 sl=(np.sin(48*rays+1.2*sin(.91*t))+np.cos(rays*78+.97*cos(t*.625))+np.sin(rays*133+.66*sin(.58*t)))*.333
 sl=np.maximum(0,sl+.55)**2*(1-y*.85)*(.46+.54*spot)
 p=x*13+.62*sin(t*.71)
 q=54*np.sqrt(y+.007)+.832*cos(t*.55)
 tex=np.exp(-6*abs(np.sin(p+2*np.sin(q))+.645*np.cos(2*p-q)+np.sin(q+2*np.sin(p*.6))))*np.exp(-y*17)
 glint=spot*.6+sl*.268+tex*.55
 a=np.dstack([76+91*lum+54*glint,29+117*lum+102*glint,10+6*lum+106*glint])
 return cv.resize(arr(a),(W,H),interpolation=cv.INTER_CUBIC)
grains=rng.uniform(0,1,(167,6))
def snow(a,t,micro=False):
 for i,(xx,yy,r,sp,an,ph) in enumerate(grains):
  x=int((xx*2110+36*sin(t*sp*1.14+ph*7)+t*(an*24-7))%2020-50)
  y=int((yy*1180-(sp*46+9)*t+13*sin(t+ph*3))%1180-50)
  d=2+12*r**4;k=(.1+.35*ph)*(.8+.2*sin(t*3+sp*6))
  if i<21:d=30+102*r;k*=.29
  if i>39 or x<326 or x>1580 or y<225:
   glow(a,x,y,d*2,(129,204,255) if micro else (248,238,147),k)
@lru_cache(maxsize=1)
def bubble():
 y,x=np.mgrid[-1:1:483j,-1:1:483j].astype('float32');r=np.hypot(x,y)/.93;ang=np.arctan2(y,x)
 upper=np.exp(-((ang+2.21)/.407)**2)
 lower=np.exp(-((ang-.78)/.659)**2)
 edge=np.exp(-((r-.98)/.026)**2)
 star=np.exp(-((r-.86)/.048)**2)*upper+np.exp(-((r-.883)/.068)**2)*lower*.72
 spec=np.exp(-((x+.289)**2+(y+.656)**2)/.003)
 al=np.clip(edge*(.43+.55*upper+.44*lower)+star+spec+.158*r**5*(r<1)+.054*(r<1),0,1)
 return arr(np.dstack([al*255,al*(231+24*star),al*(95+140*star+86*upper+92*lower+spec*74),al*255]))
def orb(a,x,y,d,op=1):put(a,bubble(),x,y,d,0,op)
def bubbles(a,t,x,y,span,num,d,phase=.0):
 for j in range(num):
  u=(.245*t+j*.627+phase)%1
  xx=x+.175*span*sin(9*u+j)+.39*span*cos(j*8.18)
  yy=y-(y+120)*u
  orb(a,xx,yy,d*(.28+.646*(sin(j*7.945)+1)/2)*(.85+.32*u),.73*min(u*8,1))
def shoal(a,t,x0,y0,n=9,flip=False,scale=1):
 # Silhuetas recortadas ao longe
 for i in range(n):
  x=int(x0+((i%4)*129+48*sin(i*7.46)+19*sin(t*3+i))*(1 if flip else -1)*scale)
  y=int(y0+(57*(i//4)+47*sin(i*7)+14*sin(t*3+i))*scale)
  k=(.62+.13*cos(i*2.17))*scale
  v=(-1 if flip else 1)*k
  col=(148,126,19)
  cv.ellipse(a,(x,y),(round(48*k),round(17*k)),0,0,360,col,-1,cv.LINE_AA)
  cv.fillConvexPoly(a,np.int32([[x-v*33,y],[x-v*68,y-18*k],[x-v*(65+6*cos(t*7+i)),y+18*k]]),col,cv.LINE_AA)
def sea(t,pan=0,zoom=1,crisp=False):
 a=water(t)
 put(a,'jardim',980+pan*.35,592,max(1925+2*abs(20+.35*pan),2030+110*cos(t*.239)),flip=True,blur=31,tone=(117,86,12,.835))
 shoal(a,t,((t*99+640)%2910)-380,156+46*sin(t*.61),scale=.755)
 put(a,'jardim',960+pan,540+19*cos(t*.845),max(1950+abs(pan)*2,2100*zoom),blur=1 if crisp else 7,tone=(125,71,6,.1 if crisp else .37))
 bubbles(a,t,1676,976,306,8,49)
 bubbles(a,t,203,1075,291,7,72,.17)
 return a
def shadow(a,x,y,w,h,dark=.45):
 col=resize(mist((255,255,255)),w,h)
 x0=int(x-w/2);y0=int(y-h/2);x1=max(x0,0);y1=max(0,y0)
 x2=min(W,x0+w);y2=min(H,y0+h)
 if x1<x2 and y1<y2:
  b=a[y1:y2,x1:x2]
  cv.multiply(b,cv.bitwise_not(scale(col[y1-y0:y2-y0,x1-x0:x2-x0],dark)),scale=1/255,dst=b)
def edge(a,t,x=0,z=1):
 put(a,'frente',960+x,519+12*sin(t*.846),2000*z,blur=3)
def actor(a,f,x,y,w,ang=0,mode=0,flip=False,op=1):
 idx=int(f)%24+mode*24 if mode<3 else 72+int(f)%12
 put(a,'peixe%02d'%idx,x,y,w,ang,op,flip)
def pol(a,f,x,y,w,ang=0,op=1):
 put(a,'polipo%02d'%int(f),x,y,w,ang,op)
def prey(a,f,x,y,w,ang=0,op=1):
 put(a,'pulo%02d'%(f%12),x,y,w*1.225,ang,op)
def colony(a,x,y,w):
 put(a,'colonia',x,y,w)
# Primeiro encontro e perseguição
def encontro(t,f):
 zoom=ramp(t,4.32,6.45);wide=ramp(t,7.12,10.08)
 a=sea(t,78*cos(t*.428),1.02+.15*zoom)
 x,y,w=point(t,[(0,1352,582,915),(2.02,1315,565,946),(3.45,1292,554,1016),(4.54,1279,570,1012),(6.6,1080,572,1218),(7.2,1075,562,1192),(10.1,1095,614,788)])
 fish_x,fish_y,size=point(t,[(0,457,488,992),(.91,573,430,1054),(1.93,575,471,1004),(2.78,461,432,901),(3.61,431,436,810),(4.08,366,365,719),(5,492,423,846),(6.65,292,409,648),(8.56,337,301,575),(9.88,466,259,523),(10.54,495,274,490)])
 if f<25:pf=24
 elif f<=52:pf=f-1
 else:pf=(f-49)%24
 if wide>0:
  for j,(xx,yy) in enumerate([(695,790),(1511,756),(1815,878),(348,920)]):
   y1=yy+440*(1-ramp(t,7.2+.28*j,8.49+.28*j))
   pol(a,(f+6*j)%24,xx,y1,574 if j<2 else 517,11 if j%2==0 else -12)
 pol(a,pf,x,y,w)
 colony(a,x+23,1027-86*wide,1560+671*wide)
 shadow(a,x-12,round(1027-86*wide-.102*(1560+671*wide)),round(.613*w),87,.305)
 tilt=between(t,(0,-11),(1.8,-4),(2.48,14),(3.8,-7),(4.11,9),(5.6,-3),(8.68,-14),(10.58,5))
 if 3<=f<21:
  j=int((f-3)*1.14)
  actor(a,j,fish_x,fish_y+15*sin(4*t),size,tilt,1)
 elif 47<=f<=51:actor(a,14+(f-47),fish_x,fish_y+15*sin(4*t),size,tilt,1)
 else:actor(a,(f+3)%24,fish_x,fish_y+15*sin(4*t),size,tilt)
 if .51<t<2.29:
  q=ramp(t,.51,.92)*(1-ramp(t,1.78,2.29))
  qx=1114+21*cos(t*6);qy=406-138*ramp(t,.53,1.97)
  glow(a,qx,qy,346,(62,138,245),.271*q)
  put(a,'pergunta',qx,qy,296*q,9*cos(5*t)-9)
 if 1.36<t<3.734:
  px,py,sw=point(t,[(1.36,569,-188,294),(2.16,817,151,291),(2.74,958,278,295),(3.11,1118,231,262),(3.38,1179,398,219),(3.584,1218,488,135),(3.75,1237,493,0)])
  prey(a,f,px,py+12*sin(t*15),sw,-18+22*sin(t*9))
 if 3.58<t<4.65:
  u=(t-3.58)/1.07
  for j in range(9):
   g=TAU*j/9;r=103+304*sqrt(u)
   shine(a,1246+r*cos(g),469+r*sin(g),22*window(u)**.8,g+u)
 if 4.5<t<5.8:bubbles(a,t,1352,539,180,5,43,.79)
 if 5.8<t<7.07:
  u=(t-5.8)/1.27
  for j in range(5):
   b=j*TAU/5+u*1.5
   shine(a,x-25+108*cos(b),y-66+82*sin(b),15*window(u))
 edge(a,t,48*sin(.93*t),1.022)
 return a
TAU=pi*2
def caca(t,f):
 u=t-10.5
 a=sea(t,105*cos(u*1.023),1.179)
 x,y,w=point(t,[(10.5,2139,694,927),(11.34,1634,649,1000),(12.43,1310,569,1018),(13.58,1178,572,1108),(14.5,1224,583,1053),(15.8,1235,554,1064),(17.26,978,451,1371),(18.6,864,-10,2321)])
 for j in range(2):
  pol(a,(f+7*j)%24,x+(.56 if j==0 else -.52*j)*w,y+w*(.29 if j<2 else .38),w*.59,12 if j else -14)
 pf=between(t,(10.5,26),(11.5,33),(12.3,35),(13.5,44),(14.22,51))
 pol(a,round(pf) if t<=14.22 else (f-168)%24,x,y,w)
 colony(a,x,1022+92*ramp(t,16.39,18.54),2010)
 shadow(a,x,round(817+92*ramp(t,16.39,18.54)),round(.619*min(w,1210)),87,.312)
 if u<3.13:
  px,py,sw=point(t,[(10.3,208,400,416),(10.89,832,491,426),(11.6,1132,209,346),(12.29,922,314,275),(12.85,997,397,268),(13.32,1145,493,154),(13.57,1152,510,9)])
  prey(a,f,px,py+sin(t*15)*16,sw,22*sin(u*6)-8)
 if 13.31<t<14.236:twinkle(a,t,1153,508,221,7)
 px,py,pw=point(t,[(10.15,-500,713,838),(10.68,95,584,752),(11.21,482,439,709),(12.17,465,379,700),(13.42,355,476,692),(14.7,445,512,778),(15.81,450,413,867),(16.88,334,522,862),(17.76,178,779,898),(18.61,-559,1101,1186)])
 actor(a,f,px,py+sin(3*u)*18,pw,8*sin(u*3.87)-7)
 edge(a,t)
 if t>16.37:
  k=ramp(t,16.38,17.89)
  glow(a,992,798,645*k,(18,188,255),.67*k)
  twinkle(a,t,992,798,117+22*cos(u*7))
 return a
def micro(t,f):
 u=t-18.33
 a=np.full((H,W,3),(74,14,67),dtype=np.uint8)
 put(a,'tecido',1002+138*cos(.6*u),546+53*sin(u*.678),2464+146*cos(u*.93),blur=13,tone=(71,8,70,.36))
 # reflexos âmbar dentro do tecido
 for i in range(11):
  x=1090+969*sin(4.39*i+.12*u);y=517+580*cos(i*9.645+.16*u)
  glow(a,x,y,286,(73,65,243),.335)
 px,py,pw=point(t,[(17.5,714,746,84),(18.4,554,439,625),(19.36,657,495,804),(21.46,651,513,796),(23.37,531,568,731),(26.77,257,514,527)])
 sun=ramp(t,19.74,21.6)
 sunbeam=np.exp(-((X-.285-.28*Y+.047*sin(u))**2)/.011)*(1-Y)**2
 sunbeam+=.38*np.exp(-((X-.196-.346*Y+.027*sin(u*.7))**2)/.0022)*(1-Y)
 sa=arr(sunbeam[:,:,None]*np.float32([98,208,254])*(sun*.88))
 cv.add(a,resize(sa,W,H),dst=a)
 glow(a,463,8,843,(115,219,255),sun*.923)
 for i,(x,y,d) in enumerate([(1232,275,439),(1203,793,367),(-104,113,429),(2249,516,409),(1864,1175,312)]):
  x+=60*cos(3*i+.48*u)-202*ramp(t,21,26)
  y+=38*sin(u*1.95+i)
  glow(a,x,y,d*1.53,(33,107,216),.573);put(a,'luz%02d'%((f+7*i)%24),x,y,d,6*sin(u+i),1-ramp(t,22.42,23.594) if i>0 else 1-ramp(t,21.2,22.4))
 glow(a,px,py,pw*1.53,(10,159,245),.644+.56*sun)
 put(a,'luz%02d'%(f%24),px,py+12*cos(t*3.8),pw,5*cos(u*3))
 if t<23.86:
  # O visitante permanece na janela circular da passagem
  x=1614+35*sin(2*u)+692*ramp(t,21.975,23.7);y=435+48*cos(u*1.68)
  d=531+36*cos(u*1.668)
  glow(a,x,y,d,(230,158,33),.6)
  actor(a,f,x,y,d*.981,7*sin(u*3),0,True)
  orb(a,x,y,d*1.112)
 k=ramp(t,22.21,23.713)
 if k>.002:
  pol(a,f%24,2026-484*k,1133-373*k,859,6)
  if k>.976:glow(a,1511,685,201,(21,118,239),.31*(1+cos(14.96*(t-23.556))))
  colony(a,1519,1486-352*k,1285)
 if t>20.14:
  for i in range(3):
   b=((t-20.14)*.86-.27*i)%1
   if t<22.78:shine(a,391+b*216+i*39,75+280*b,27*window(b),t)
 for j in range(8):
  b=sat((t-21.914-.42*j)/1.641)
  if 0<b<1:
   x=mix(px+109,1532,b);y=mix(py+37,681,b)-sin(pi*b)*(212+76*sin(j*7))
   s=window(b)**.55
   glow(a,x,y,235,(15,128,243),s*.9);put(a,'acucar',x,y,148*s,-123*b+12*j)
   shine(a,x-36*s,y-46*s,16*s,.861*b)
 return a
@lru_cache(maxsize=1)
def lip():
 a=asset('calice').copy();h,w=a.shape[:2]
 yy,xx=np.indices((h,w),np.float32)
 return arr(a*np.clip((yy-277+.00043*(xx-363)**2)/7,0,1)[:,:,None])
@lru_cache(maxsize=1)
def foot():
 a=asset('calice')
 return np.concatenate((a,resize(a[-2:],a.shape[1],795)))
def cup(a,f,x,y,w,bloom=1):
 put(a,foot(),x,y+w*795/1452,w)
 if bloom:
  pol(a,f%24,x+8,y-w*(.128+.425*bloom),w*.97)
  put(a,lip(),x,y,w)
  shadow(a,x,y-.152*w,int(.611*w),max(2,int(.086*w)),.265)
def building(t,f):
 u=t-26.7
 a=sea(t,68*cos(t*.85),1.123)
 px,py,pw=point(t,[(26.1,1291,588,664),(27.24,1212,582,779),(29.82,1159,404,759),(30.8,1120,411,688),(32.8,1056,452,573),(34.6,932,488,481)])
 y=py+.558*pw
 for j,(side,dt) in enumerate([(-1.31,31.623),(1.316,30.97),(-.68,30.34),(.69,29.822)]):
  q=ramp(t,dt,dt+1.14)
  if q>0:
   s=pw*(.692 if j>=2 else .541)
   xx=px+side*pw;yy=1399-(632-88*(j%2))*q
   cup(a,f+j*7,xx,yy,s)
   if q<.986:twinkle(a,t,xx,yy-.314*s,s*.29,6)
 cup(a,f,px,y,pw)
 if 27.16<t<31.76:
  for j in range(13):
   b=(.718*(t-27.14)-j*.241)%1
   phi=j*2.4
   x=px+pw*cos(phi)*(.342+.253*(1-b));z=y+(.643-.795*b)*pw
   d=38*window(b)
   glow(a,x,z,d*3,(158,232,253),.536)
   shine(a,x,z,d*.486,b*1.42)
 # Novos cálices surgem em primeiro plano
 for j in range(6):
  q=ramp(t,31.34+j*.127,32.58+j*.124)
  if q>0:cup(a,4*j+f,171+323*j+38*sin(2*j),1450-409*q+40*cos(j*2),511,0)
 px,py,pw=point(t,[(26.1,-379,529,774),(27.51,358,412,802),(28.78,489,606,793),(30.37,358,459,635),(31.41,306,212,505),(33.37,495,209,417),(34.45,706,245,307)])
 actor(a,f,px,py+16*sin(4*t),pw,9*sin(3*u)-6)
 edge(a,t,30*cos(u))
 return a
def reef(t,f):
 u=t-34
 z=between(t,(33,1.011),(35,1),(37.36,.966),(39.32,1.117),(41.36,1.495),(43,1.298),(44.99,1.19))
 a=sea(t,39*cos(t),max(z,1),True)
 ax=923+49*sin(t*.887);ay=550-(z-1)*527
 # Pingo passa atrás do arco, desaparece e volta de frente
 px,py,pw=point(t,[(33.24,204,243,361),(34.7,402,182,411),(36.4,1087,142,370),(37.71,1644,291,437),(38.31,1781,558,424),(38.82,1576,774,463),(39.75,1014,739,432),(40.85,563,659,526),(41.51,429,666,566),(42.24,876,642,857),(43.54,896,561,1014),(45.4,870,515,1109)])
 px+=11*sin(4*t);py+=17*cos(t*4)
 def arch_layer():
  put(a,'arco',ax,ay,2002*z)
 def visitor():
  turn=37.69<t<38.68
  flip=38.68<=t<=41.392
  theta=between(t,(33.4,11),(35.37,2),(37.37,-16),(38.31,-24),(38.97,-3),(39.91,11),(41.25,4),(42.43,4),(43.46,-5),(44.89,7))
  if turn or (42.15<t<42.96):
   k=((t-37.69) if turn else (t-42.15))*(24 if turn else 13)
   actor(a,min(11,int(k if k<=11.99 else 23.981-k)),px,py,pw,theta,3,k>=12)
  elif 42.96<=t<43.88:actor(a,round((t-42.96)*13),px,py,pw,theta,2)
  elif t>=43.88:actor(a,10+int(1.83*cos(7*t)),px,py,pw,theta,3)
  else:actor(a,f,px,py,pw,theta,0,flip)
 if t>=38.618 and t<42.117:visitor()
 arch_layer()
 if t<38.618 or t>=42.117:visitor()
 if t<38.7:
  for j in range(12):
   e=33.81+j*.334
   v=sat((t-e)/.939)
   if 0<v<1:
    ang=.14+j*.765
    shine(a,ax+636*cos(ang),688-456*abs(sin(ang))-134*v,25*window(v),.528)
 # Siri andando de lado na areia
 crab=between(t,(33.75,-301),(36.7,511),(38.28,571),(40,382),(41,282),(43.25,475),(45.23,510))
 cw=366+62*ramp(t,41.7,43.5)
 cy=911-14*abs(sin(4.7124*t))-39*ramp(t,41.7,43)
 shadow(a,crab,cy+cw*.278,round(cw*1.04),78,.595)
 put(a,'garra%02d'%(f%16),crab,cy,cw,3.9*sin(t*4.71))
 if t>=40.33:
  q=ramp(t,40.33,43.2)
  pos=1517+154*(1-q)
  pol(a,(f+9)%24,pos,1297-569*q,592,-9)
  colony(a,pos,1432-374*q,917)
 edge(a,t,44*sin(t*.6),1.048)
 if 41.2<t<42.65:bubbles(a,t,787,749,341,8,106,.13)
 if t>=42.49:
  twinkle(a,t,px,py,pw*.349,7)
  bubbles(a,t,1329,798,148,6,68,.46)
 return a
def transition(a,b,t,f,cx,cy,kind):
 yy,xx=np.mgrid[0:1080:541j,0:1920:961j].astype('float32')
 x=xx-cx;y=yy-cy
 ph=np.arctan2(y,x)
 mx=sqrt(max(cx,W-cx)**2+max(cy,H-cy)**2)+110
 r=mx*t**1.38
 d=np.hypot(x,y)-r-(16*np.sin(5*ph+t*9)+12*np.sin(8*ph-t*11))*sin(t*pi)
 mask=resize(arr(np.clip(1-d/21,0,1)*255),W,H)
 m=cv.cvtColor(mask,cv.COLOR_GRAY2BGR)
 a=cv.add(cv.multiply(a,cv.bitwise_not(m),scale=1/255),cv.multiply(b,m,scale=1/255))
 v=1.1*np.exp(-.017*d*d)+.483*np.exp(-.00053*d*d)
 col=(67,223,255) if kind else (255,234,79)
 cv.add(a,resize(arr(v[:,:,None]*np.array(col)),W,H),dst=a)
 for j in range(16):
  g=TAU*j/16+t*.46;R=r+31*sin(7.272*j+f*.21)
  x=cx+R*cos(g);y=cy+R*sin(g)
  if -75<x<W+75 and -75<y<H+75:
   if j%2==0:orb(a,x,y,window(t)*(116+41*cos(j*2.19)),.96)
   else:shine(a,x,y,window(t)*(18+8*sin(j)),t)
 return a
yy,xx=np.mgrid[-1:1:270j,-1:1:480j].astype(np.float32)
vign=cv.cvtColor(cv.resize(np.uint8(255-43*((xx**2+yy**2)*.5)**1.88),(W,H)),cv.COLOR_GRAY2BGR)
lut=arr(np.arange(256,dtype=np.float32)*1.062-5+np.sin(np.arange(256)*pi/255)*3.42)
def frame(f):
 t=f/12
 for start,end,one,two,cx,cy,warm in [(9.92,10.744,encontro,caca,460,255,0),(17.52,18.705,caca,micro,974,792,1),(26.01,27.039,micro,building,1480,613,1),(33.29,34.49,building,reef,960,590,0)]:
  if t<start:
   a=one(t,f);break
  if t<=end:
   a=transition(one(t,f),two(t,f),(t-start)/(end-start),f,cx,cy,warm);break
 else:a=reef(t,f)
 snow(a,t,18.3<t<26.61)
 a=cv.LUT(a,lut)
 # Ligeiro brilho ótico nos realces
 sm=resize(a,480,270)
 g=cv.subtract(sm,(188,188,188,0))
 a=cv.addWeighted(a,1,resize(filt(g,4.6),W,H),.305,0)
 cv.multiply(a,vign,scale=1/255,dst=a)
 return a
if __name__=='__main__':
 ids=[int(n) for n in sys.argv[1:] if n.isdigit()]
 if 'render' in sys.argv:
  for i in (ids if 'lista' in sys.argv else range(*ids)):
   path='quadros/%04d.jpg'%i
   if not os.path.isfile(path) or 'forcar' in sys.argv:
    b=frame(i)
    assert cv.imwrite(path,b,[cv.IMWRITE_JPEG_QUALITY,98,cv.IMWRITE_JPEG_SAMPLING_FACTOR,cv.IMWRITE_JPEG_SAMPLING_FACTOR_444])
    if i%12==0:print('Quadro',i,flush=True)
 else:
  for i in ids:
   b=frame(i);cv.imwrite('revisao/t%04d.jpg'%i,resize(b,880,495),[1,95])
