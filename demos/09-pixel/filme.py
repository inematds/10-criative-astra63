from mecanismo import *
import sys,subprocess
from pathlib import Path
def intro(t,title=True):
 q=out(-.1,1.03,t);e=ease(.96,2.42,t)
 f=ease(2.80,3.37,t)
 w=1-ease(.34,1.06,t)
 bx=204+68*(1-q);by=181-21*(1-q)
 x=112+85*(1-q);y=197-31*(1-q)
 im=world(t)
 cast(im,t,x,y,1-.25*(1-q),bx,by,1-.18*(1-q),'conf',.23+.51*e,w,.7*w,False,False,t<.45)
 if t>.72 and title:
  k=out(.72,.95,t)
  base=im.copy()
  im=draw(im)
  if t<2.81:
   u=295
   z=r(129-14*k)
   text('10×',u,z-76,7,yellow,2,1,3,4,sh='6c2341',shade='ff992a')
   star(u+51,z-78,5+2*sin(t*8))
   star(u-49,z-36,4+2*sin(t*8))
   if t>1.16:
    j=out(1.16,1.42,t)
    text('MAIS',u,108+14*(1-j),4,cream,1,o=3,shadow=3)
   if t>1.67:
    j=out(1.67,1.89,t)
    text('RÁPIDO?',u,155+12*(1-j),3,cream,1,o=3,shadow=3)
    path('f94637',u-63,184,u+57,180,u+29,185,w=3)
   if 1.67<t<2.56:
    k=ease(1.67,2,t)
    for j in range(3):
     star(74+j*13,46-11*j,3.5*(1+sin(j+t*9))*k)
   im=Image.blend(base,im,k*(1-ease(2.55,2.81,t)))
 scale=1+.020*e+.84*f
 if t>3.10:
  u=ease(3.10,3.4,t)
  scale+=.44*u
  return cam(im,scale,105-u*42,90+32*u)
 return cam(im,scale,mix(185,105,f),mix(105,90,f))
def strong(t):
 h=head(t,'shock',t>14.38,0,-6)
 im=draw(blank(384,216,'511648'))
 grad(0,0,383,215,['411744','be3552','ff8654','ae264d'],1,8)
 glow(116,91,190,220,'ffad32',.88)
 rays(92,102,.82+sin(t*33)*.14,seed=22,n=68,inner=44,color='ffb441')
 for i in range(22):
  star(31+i*41%345,(i*103-t*90)%216,2+sin(5*t+i)*2,cream)
 # cabeça em primeiro plano
 bevel(183,182,380,252,ink,24)
 bevel(191,185,373,249,'e33343',21)
 sprite(h,316,103+2*sin(t*10),2.38)
 # dedo em treino
 x=96+round(1.6*sin(67*t))
 p=sin(10*t)
 y=95-19*p
 bevel(x-31,181,x+73,267,ink,12);bevel(x-26,186,x+68,265,skin,10)
 rr(x-24,y-3,x+24,212,20,ink);rr(x-20,y+1,x+20,209,18,red)
 rr(x-19,y+1,x+14,205,16,skin);rr(x-16,y+3,x+3,200,10,lit)
 path(red,x-15,y+47,x-6,y+50,x+10,y+48,w=2)
 path(red,x-8,y+52,x-2,y+53,x+6,y+52)
 bevel(x-13,y+10,x+11,y+33,'d94d54',6);bevel(x-12,y+11,x+10,y+31,'ffb09c',6)
 line(x-8,y+14,x,y+14,'ffe7bd',2)
 for i in range(3):
  u=x+14+i*25;v=y+69+i*7
  rr(u,v,u+32,v+83,14,ink);rr(u+3,v+4,u+29,v+81,12,red);rr(u+5,v+5,u+23,v+77,9,skin)
  line(u+10,v+9,u+16,v+8,lit,2)
 # halter
 y-=11
 bevel(x-76,y-8,x+76,y+8,ink)
 grad(x-74,y-5,x+74,y+4,['e9fded','7393b8','334373'])
 for s in (-1,1):
  for j in range(2):
   u=x+s*(44+j*17);d=27-j*6
   bevel(u-11,y-d,u+11,y+d,ink,5)
   bevel(u-8,y-d+3,u+8,y+d-3,'463b66',3)
   box(u-6,y-d+5,u+1,y+d-6,'66578f')
   box(u-6,y-d+6,u+1,y-d+10,'aeabc8')
   line(u+7,y-d+6,u+7,y+d-6,'1d1b43',3)
  path(cream,x+s*70,y-13,x+s*78,y-20,x+s*74,y-26,w=2)
 star(x-46,y-14,6)
 if t>12.91:
  u=out(12.91,13.13,t)
  text('+1 FORÇA',103,172+66*(1-u),3,yellow,1,o=3,shadow=3)
 for i in range(3):
  v=30+(t*122+i*43)%122
  poly('59365a',191,v,186,v+9,188,v+14,195,v+14,197,v+9)
  el(191,v+9,3,4,ice)
 return im
def doubt(t):
 f=ease(25,25.83,t);m=ease(26.14,26.74,t);k=ease(27.47,28.21,t)
 im=world(t,0,True);cast(im,t,x=120,bx=219,m='huh' if t>25.78 else 'conf',face=t>25.78,reach=.52*(1-m),alert=t>26.27,sleep=t<26.23)
 im=draw(cam(im,1.16+.59*f-.43*k,175,92))
 if t>25.91:
  n=out(25.91,26.19,t)
  text('?',153,16+17*(1-n),4,yellow,2,o=3,shadow=3)
 if t>26.51:
  text('?',300,34,3,cream,1,o=2,shadow=2)
 return im
def rewind(t):
 k=ramp(28.31,30.34,t)
 v=1-k
 if v>.78:im=doubt(25.7+(v-.78)*8.9)
 elif v>.55:im=macro(2,v-.55,True)
 elif v>.34:im=hit(4.19-2*(.55-v))
 else:im=intro(.13+v*5,False)
 # rastreamento de fita
 arr=np.array(im)
 for j in range(3):
  y=r((j*99-245*t)%216)
  arr[y:y+5]=np.roll(arr[y:y+5],r(8*sin(j+t*18)),axis=1)
 arr[::3]=(arr[::3]*.66).astype('uint8')
 arr[:,:,1]=np.roll(arr[:,:,1],2,axis=1)
 im=draw(Image.fromarray(arr))
 bevel(10,11,158,39,ink,4)
 for x in (20,31):poly(cream,x,25,x+10,18,x+10,32)
 text('VOLTANDO',98,18,2,cream)
 return im
def reveal(t):
 q=ease(40.57,41.02,t)
 a=ease(41.91,42.68,t);c=ease(42.64,44.35,t)
 x=111+28*ease(41.44,41.95,t)-12*a
 y=197-2*sin(a*pi)
 bx=218-28*a;by=181+24*a
 im=world(t,c,t<42.59)
 if 40.41<t<42.79:
  curtain(im,t,ease(40.41,40.86,t)*(1-ease(42.59,42.79,t)), (bx-33,117) if a<.55 else None)
 h=hero(t,'shock' if t<41.68 else 'happy',0,sin(pi*a),ease(41.6,41.96,t),True)
 b=bag(t,t<41.89,False)
 draw(im)
 el(x,y-1,39,4,ink);el(bx,by-2,36,4,ink)
 sprite(b,bx,by,1+.09*a,ay=1)
 if t>41.9:
  u=bx-30;v=by-55
  path(ink,u,v,u-6,v-5,x+48,y-67,w=7);path(yellow,u,v,u-6,v-5,x+48,y-67,w=3)
 sprite(h,x+5,y+6,ay=1)
 if t<40.58:
  im=draw(cam(im,1.7+.23*ease(38,40.52,t),146,94))
  text('QUEM?',290,21,4,yellow,1,o=3,shadow=3)
  for j in range(3):
   star(68+j*24,155+12*j,3+sin(j*2+t*10)*1.8,ice)
 
 elif t<41.96:
  s=1+.09*sin(pi*q)
  im=draw(cam(im,s,201,117))
  rays(219,130,.86+.08*sin(t*20),n=33,inner=93)
  u=out(40.65,40.87,t)
  text('A MINHA',309,86-40*u,2,cream,1,o=2,shadow=2)
  text('MALA!',308,117-40*u,4,yellow,1,o=3,shadow=3,shade='ff9a36')
  for j in range(3):star(263+16*j,131+j*12,3+sin(j+t*9)*2)
 elif t>42.7:
  im=draw(cam(im,1+.18*ease(43.98,45,t),188,127))
  if t>=44.35:
   star(270,61,8*max(0,1-abs(t-44.55)*3))
   for x0,y0 in [(269,61),(294,42),(284,107)]:
    star(x0,y0,6*(1-abs(44.66-t)*2.5),cream)
 return im
def raw(t):
 if t<3.36:return intro(t)
 if t<5.21:return hit(t)
 if t<9.06:
  im=board(t)
  k=out(5.21,5.49,t)
  z=1.0+.96*(1-k)+.066*ease(5.5,6.9,t)+.10*ease(6.9,8.4,t)
  return cam(im,z,27+(192-27)*k,109)
 if t<12.43:return split(t)
 if t<14.55:return strong(t)
 if t<25.10:
  im=mechanism(t)
  return cam(im,1+.116*ease(22.27,23,t)*(1-ease(23.30,24.20,t)),192,110,192,110)
 if t<28.31:return doubt(t)
 if t<30.34:return rewind(t)
 if t<34.03:return beams(t)
 if t<38.10:return obstacle(t)
 return reveal(t)
# transições em degraus
cuts=[(3.36,.13,-1),(5.21,.19,1),(9.06,.13,-1),(12.43,.13,1),(14.55,.18,-1),(25.1,.18,1),(30.34,.10,-1),(34.03,.15,1),(38.10,.17,-1)]
def frame(t):
 im=raw(t)
 for cut,direction,s in cuts:
  if abs(t-cut)<direction:
   k=ease(cut-direction,cut+direction,t)
   alt=raw(cut-.033 if t>=cut else cut+.033)
   a,b=(im,alt) if t<cut else (alt,im)
   im=draw(a.copy())
   for y in range(0,216,6):
    x=r(-110+600*k-(y-108)*.31+4*sin(y*.16))
    X=max(0,min(384,x))
    if s>0:put(b.crop((0,y,X,y+6)),0,y)
    else:put(b.crop((384-X,y,384,y+6)),384-X,y)
    x=x if s>0 else 384-x
    box(x-5,y,x+5,y+5,ink)
    box(x-3,y,x+3,y+5, 'ff9b37' if cut<28 else '15adbc')
    box(x-1,y,x+1,y+5,cream)
   break
 # brilho local nas mudanças rápidas
 for start,level in [(4.20,.52),(6.90,.20),(11.9,.13),(24.48,.18),(28.31,.37),(35.51,.19),(40.6,.55),(44.36,.18)]:
  if start<=t<start+.12:im=Image.blend(im,blank(384,216,'fff3c6'),level*(1-(t-start)/.12)**2)
 return im
if __name__=='__main__':
 if len(sys.argv)>1:
  Path("provas").mkdir(exist_ok=True)
  for t in sys.argv[1:]:
   resize(frame(float(t)),768,432).save(f'provas/{t}.png')
 else:
  cmd=['ffmpeg','-nostdin','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size','384x216','-framerate','30','-i','-','-i','mix.wav','-vf','scale=1920:1080:flags=neighbor:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-threads','6','-preset','fast','-crf','14','-tune','animation','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','224k','-ar','48000','-t','45','-movflags','+faststart','demo.mp4']
  p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  for i in range(1350):
   im=frame(i/30)
   assert im.size==(384,216) and im.mode=='RGB'
   p.stdin.write(im.tobytes())
   if i%150==0:print(i,flush=True)
  p.stdin.close()
  sys.exit(p.wait())
