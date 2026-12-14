from tempo import *
import numpy as np, subprocess
from scipy.signal import butter,sosfilt,resample_poly
from scipy.io import wavfile
from math import pi
R=48000
def v(d):return np.arange(round(R*d))/R
def zeros():return np.zeros(R*45)
music,fx,voice=zeros(),zeros(),zeros()
def put(dst,at,sound):
 a=round(R*at);b=min(len(dst),a+len(sound));dst[a:b]+=sound[:b-a]
rng=np.random.default_rng(81)
def tone(dst,t,hz,d,amp,kind='sine',end=None):
 x=v(d);u=x/d
 w=2*pi*(hz*x+((end or hz)-hz)*x*u/2)
 env=np.minimum(1,x/.007)*np.minimum(1,(d-x)/.021)
 a=np.sin(w)
 if kind=='pluck': a=(a+.33*np.sin(2*w)+.17*np.sin(3*w))*np.exp(-4*u)
 if kind=='jazz':a=(a+.44*np.sin(2*w+np.sin(x*31))+.14*np.sin(3*w))*np.exp(-2*u)
 if kind=='kick':a=np.sin(2*pi*53*x-8*np.exp(-x*48))*np.exp(-6*u)
 if kind=='noise':
  a=sosfilt(butter(2,[hz,hz*2.2],fs=R,btype='bandpass',output='sos'),rng.normal(0,1,len(x)))*np.exp(-4*u)
 if kind=='whip':a=np.sin(w+.8*np.sin(w*1.3))*np.sin(pi*u)**2
 if kind=='bell':a=(a+.2*np.sin(2.71*w))*np.exp(-4*u)
 put(dst,t,amp*env*a)
def f(n):return 440*2**((n-69)/12)
for i in range(188):
 at=i*.2142857
 if 11<at<14.15 or 30.51<at<31.67 or 38.68<at:continue
 bass=[38,43,41,45,38,46,43,40][i//8%8]
 amp=.82 if at<29 else .6
 if i%2==0:
  tone(music,at,f(bass+[0,12,7,12][i//2%4]),.26,.079*amp,'jazz')
 if i%4==0:tone(music,at,80,.21,.087*amp,'kick')
 if i%4==2:tone(music,at,1300,.18,.045*amp,'noise')
 tone(music,at+.01,6200,.083,.018*amp,'noise')
 if i%8 in (1,4,7):
  for n in [15,22,26]:tone(music,at,f(bass+n),.17,.018*amp,'jazz')
 if i%16 in [0,1,3,6,9,10,11,14]:
  n=[24,27,29,34,27,31,31,34,33,31,27,24,22,24,19,22][i%16]
  tone(music,at,f(bass+n),.22,.026*amp,'pluck')
def effect(at,hz,d=.22,end=None,amp=.10,kind='whip'):tone(fx,at,hz,d,amp,kind,end)
def ding(at,h):effect(at,h,.44,None,.084,'bell')
for at in [.19,2.26,6.12,8.18,11.72,14.6,20.16,21.37,28.29,30.82,39.42]:
 effect(at,220,.24,895);effect(at,1700,.3,None,.042,'noise')
for i in range(12):effect(2.58+i*.254,1280,.045,831,.044,'pluck')
ding(6.22,770);ding(6.38,1170)
for i in range(21):effect(8.38+i*.097,292+18*i,.13,600+30*i,.058)
for j in range(3):
 for i in range(4):effect(10.57+j*.53+i*.038,300+i*100,.24,159+i*61,.044,'jazz')
effect(11.86,100,.26,None,.17,'kick')
for i in range(3):effect(13.65+i*.137,370-i*64,.24,250-i*74,.077,'jazz')
for j in range(2):
 effect(15.05+j*.71,553,.68,103,.058)
for i in range(4):effect(16.48+i*.155,1700,.18,None,.113,'noise')
effect(17,98,.42,658,.11)
effect(19.53,1250,.69,130,.081)
effect(21.45,80,1.48,1010,.076)
for i in range(24):
 effect(21.81+i*.28,230+i*8,.5,560+i*9,.028)
for at,h in [(28.08,880),(28.39,660)]:effect(at,h,.76,None,.135,'bell')
effect(28.53,100,.5,514,.133)
for i,n in enumerate([60,64,67,72]):effect(29.83+i*.15,f(n),.38,None,.072,'jazz')
effect(30.56,839,.41,71,.112)
for j in range(2):
 effect(30.63+j*.15,3200,.15,None,.078,'noise')
for i in range(3):ding(37.37+i*.17,880+i*220)
effect(39.5,275,.28,1308,.116)
effect(40.07,460,.44,90,.078)
effect(42.38,904,.31,310,.067)
effect(44.16,140,.38,None,.218,'kick');effect(44.17,1560,.38,None,.17,'noise')
for i,n in enumerate([45,52,57,61,67,71]):effect(44.17+i*.045,f(n),.55,None,.068,'jazz')
levels={k:np.zeros(1350) for k in 'bvp'}
for key,(start,dur,cut,pitch) in cortes.items():
 # Tom e duração independentes, com filtro de graves e nivelamento de voz
 args=['ffmpeg','-v','error','-i','vozes/'+key+'/generated.wav','-af',f'atrim=end={cut},highpass=f=84,asetrate={round(24000*pitch)},aresample={R},atempo={cut/pitch/dur:.6f}','-ar',str(R),'-f','f32le','-']
 y=np.frombuffer(subprocess.check_output(args),np.float32).astype(float)
 num=round(R*dur)
 y=resample_poly(y,1000,round(len(y)/num*1000))[:num]
 y*=np.minimum(1,np.arange(len(y))/320)*np.minimum(1,np.arange(len(y))[::-1]/1700)
 y=.53*np.tanh(y*.31/np.std(y))
 if key.startswith('p'):
  y=.91*y+.14*np.r_[np.zeros(510),y[:-510]]+.08*np.r_[np.zeros(1150),y[:-1150]]
 put(voice,start,y)
 for i in range(round(start*30),round((start+dur)*30)):
  off=round((i/30-start)*R)
  sample=y[max(0,off-550):off+2100]
  levels[key[0]][i]=min(1,max(0,(np.std(sample)-.013)*5.5))
for key in levels:
 levels[key]=np.convolve(levels[key],[.16,.69,.15],'same')
np.savez('bocas.npz',**levels)
sound=np.stack([voice+fx+music,voice+np.roll(fx,240)+np.roll(music,386)],axis=1)
sound=np.tanh(sound*1.34)*.954
sound[round(40.505*R):round(41.005*R)]=0
sound[-4800:]*=np.linspace(1,0,4800)[:,None]
wavfile.write('mix.wav',R,np.int16(sound*32767))
