"""Síntese determinística dos instrumentos, mar, passos, pássaros e portas."""
import numpy as np, subprocess as sp, json, sys
from scipy.signal import butter,sosfilt
from scipy.io.wavfile import write
from pathlib import Path
sr=48000
rng=np.random.default_rng(439)
pi=np.pi
def t(seg):return np.arange(int(seg*sr))/sr
def tone(f,u):return np.sin(2*pi*f*u)
def noise(u,f1,f2):
 x=rng.normal(size=len(u))
 x=sosfilt(butter(2,[f1,f2],btype='bandpass',fs=sr,output='sos'),x)
 return x/max(np.std(x),1e-6)
def mix(a,b,time,amp,pan=0):
 i=int(time*sr);n=min(len(a)-i,len(b))
 if n<1:return
 x=b[:n]
 if x.ndim==1:x=x[:,None]
 a[i:i+n]+=x*amp*np.sqrt([1-pan,1+pan])
def out(name,a):
 a=np.clip(a,-.998,.998);print(name,'pico e RMS',round(abs(a).max(),3),round(np.mean(a**2)**.5,3))
 write('testes/'+name+'.wav',sr,(a*32767).astype(np.int16))
 if name!='mixagem':sp.run(['ffmpeg','-y','-v','error','-i','testes/'+name+'.wav','-c:a','libvorbis','-q:a','5','arte/'+name+'.ogg'],check=True)
def mar():
 u=t(40)
 a=np.zeros((len(u),2))
 for pan in [-.85,.85]:
  v=u+pan*.74
  foam=(.54+.39*tone(.154,v+.383*tone(.08,v))+.07*tone(.3,v))**1.5
  breaker=noise(v,119,1665)*(.014+foam*.019)+noise(v,1912,8280)*(.003+foam*.014)+noise(v,45,149)*.016
  mix(a,breaker,0,.58,pan)
 for sec,pan in [(1.146,.7),(2.89,-.41),(7.83,-.74),(10.06,.36),(30.563,-.66),(32.361,.09),(33.9,.4),(34.51,.61),(35.96,.67)]:
  for j in range(2):
   v=t(.327)
   freq=rng.uniform(1386,1870)+401*np.sin(v*13)+45*tone(28,v)-j*207
   snd=tone(1,np.cumsum(freq)/sr)*np.exp(-((v-.115)/.076)**2)
   mix(a,snd,sec+j*.273,.026,pan)
 a[:24000]*=np.linspace(0,1,24000)[:,None];a[-24000:]*=np.linspace(1,0,24000)[:,None]
 return a
def foot(i,wood):
 u=t(.326)
 if wood:
  f=[131,107,119][i]
  pcm=.113*tone(f,u)*np.exp(-u*28)+.069*tone(2.26*f,u)*np.exp(-u*34)+.02*tone(472,u)*np.exp(-u*23)
  pcm+=noise(u,167,1785)*.081*np.exp(-u*41)+.026*noise(u,500,4200)*np.exp(-((u-.069)/.027)**2)
 else:
  pcm=.051*noise(u,71,317)*np.exp(-u*14)+.027*noise(u,447,3782)*np.exp(-((u-.051)/.053)**2)
  pcm+=.006*noise(u,2210,9410)*np.exp(-((u-.098)/.085)**2)
 return pcm*np.minimum(1,u*460)
def door():
 a=t(1.18)*0
 for sec,f,h in [(0,938,.136),(.083,415,.201),(.132,133,.11),(.883,137,.16),(.904,637,.061)]:
  v=t(.21);b=int(sr*sec)
  a[b:b+len(v)]+=h*(tone(f,v)*np.exp(-v*49)+noise(v,180,2320)*np.exp(-v*55)*.63)*np.clip(v*920,0,1)
 v=t(.76);freq=246+74*tone(1.314,v+.32)+22*tone(5.7,v)+4*tone(27,v)+rng.normal(0,3,len(v))
 ph=np.cumsum(freq)/sr
 a[7000:7000+len(v)]+=(.057*tone(1,ph)+.023*tone(2.02,ph)+.013*tone(4,ph)+.012*noise(v,755,1911))*(.63+.37*tone(7,v))*np.sin(pi*v/.76)
 return a
def song():
 # Violão de náilon com parciais de decaimento independente
 def pluck(midi,leg=1):
  freq=440*2**((midi-69)/12)
  v=t(2.54*leg);u=v+(.0016*tone(4.41,v)*np.minimum(1,v*4)/24)
  a=np.zeros(len(u))
  for k in range(1,14):
   f=k*freq*(1+.000096*k*k)
   a+=np.sin(k*1.047)*k**(-1.215)*tone(f,u+.000036*rng.random())*np.exp(-v*(2.34+k*.549)/leg)
  a+=noise(u,1417,4378)*.035*np.exp(-v*56)
  return a*(1-np.exp(-v*380))
 bars=[
  [38,45,54,57,61,64],[37,44,52,57,59,64],[35,42,50,54,57,61],[33,40,49,54,57,61],
  [31,38,47,54,57,62],[30,37,45,49,54,57],[40,47,50,55,59,62],[33,40,49,55,59,64],
  [38,45,54,57,61,64],[42,49,52,57,61,66],[35,42,50,54,57,61],[33,40,49,54,57,61],
  [31,38,47,54,57,62],[33,40,49,55,59,64],[38,45,54,57,61,64],[38,45,54,57,61,64]]
 melody=[[69,73,76],[73,71,69],[66,69,73],[64,0,66],[67,71,74],[73,69,66],[67,64,59],[61,64,69],
         [76,73,69],[73,76,78],[78,76,73],[69,64,66],[67,71,74],[76,71,69],[66,64,62],[0,0,0]]
 a=np.zeros((40*sr,2));beat=.6
 for bar,notes in enumerate(bars):
  when=bar*beat*4+.072
  if bar==15:break
  for j in [0,2]:
   mix(a,pluck(notes[j//2],1.47),when+j*beat,.116,-.07)
  for j in ([0,1.5,2.75] if bar%2==0 else [.5,1.25,2.5,3.5]):
   if bar==14 and j>0:break
   for k,num in enumerate(notes[2:]):
    mix(a,pluck(num,1.67 if bar==14 else .9),when+j*beat+.014*k+rng.uniform(0,.007),.048 if j<2 else .036,-.28+.08*k)
  for j,num in enumerate(melody[bar]):
   if not num:continue
   mix(a,pluck(num,1.47),when+beat*[.49,1.54,2.38][j],.067,.27)
  if bar>1 and bar<14:
   v=t(.104)
   for j in range(8):
    mix(a,noise(v,5588,12835)*np.exp(-v*42)*np.clip(v*455,0,1),when+.3*j+rng.uniform(0,.01),.011 if j%2==1 else .005,.26)
   for j in [1.,3.]:
    mix(a,(tone(232,v)+tone(440,v)+noise(v,480,3604))*.33*np.exp(-v*67),when+j*beat,.059,-.48)
 for d,r in [(.053,.094),(.087,.086),(.135,.061),(.297,.067),(.459,.056),(.601,.044)]:
  mix(a,a[:,::-1],d,r)
 return a*.858
def render():
 waves=mar();music=song();fx={'porta':door()}
 for w,n in [(True,3),(False,2)]:
  for i in range(n):fx[('piso' if w else 'areia')+str(i)]=foot(i,w)
 if 'assets' in sys.argv:
  out('ondas',waves);out('cordas',music)
  for k,a in fx.items():out(k,a)
 if 'demo' not in sys.argv:return
 log=json.loads(Path('testes/partida.json').read_text())
 u=t(len(log)/30);n=len(u)
 z=np.interp(u,np.arange(len(log))/30,[x['z'] for x in log])
 amp=.91-.613*np.clip(np.minimum(4.4-z,z+5.5),0,1)
 a=waves[:n]*amp[:,None]+music[:n]*.782
 last=0;doors=0;w=s=0
 for i,q in enumerate(log):
  if q['stepCount']!=last:
   last=q['stepCount']
   if q['z']<10.45:name='piso'+str(w%3);w+=1
   else:name='areia'+str(s%2);s+=1
   mix(a,fx[name],i/30,.84+.14*rng.random(),.085*(-1)**last)
  num=sum(v>0 for v in q['doors'])
  if num>doors:
   mix(a,fx['porta'],i/30,1,.09);doors=num
 a*=np.clip((u[-1]-u)*.91,0,1)[:,None]
 out('mixagem',np.tanh(a*1.87))
render()
