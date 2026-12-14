"""Mar de estrelas. Música e efeitos estereofônicos, criados inteiramente por síntese."""
import numpy as np
from scipy import signal,ndimage
from scipy.io.wavfile import write
R=48000
T=36
N=R*T
bus=np.zeros((N,2),np.float64)
hall=np.zeros((N,2),np.float64)
echo=np.zeros((N,2),np.float64)
random=np.random.default_rng(63403)
rand=random.uniform
pi=np.pi
beat=.625
def tt(d):return np.arange(round(R*d))/R
def freq(n):return 440*2**((n-69)/12)
def db(x):return 20*np.log10(np.maximum(x,1e-8))
def sine(p):return np.sin(p*2*pi)
def integrate(f):return np.cumsum(f)/R
def smooth(y):
 y=np.clip(y,0,1)
 return y*y*(3-2*y)
def gate(t,at=.01,rl=.1):
 return smooth(t/at)*smooth((t[-1]-t)/rl)
def filter(x,f,mode='low',order=2):
 return signal.sosfilt(signal.butter(order,f,btype=mode,fs=R,output='sos'),x)
def band(t,low,hi):
 w=filter(random.normal(size=len(t)),[low,hi],'band')
 return w/np.std(w)
def add(start,x,pan=0,reverb=0,delay=0):
 i=round(start*R)
 k=min(len(x),N-i)
 if k<=0:return
 theta=(pan+1)*pi/4
 for ch,g in enumerate([np.cos(theta),np.sin(theta)]):
  b=x[:k]*(g if np.isscalar(g) else g[:k])
  bus[i:i+k,ch]+=b
  if reverb:hall[i:i+k,ch]+=b*reverb
  if delay:echo[i:i+k,ch]+=b*delay
def bell(at,note,vol=.13,pan=0,decay=1.,rv=.4,dl=.21):
 t=tt(5*decay)
 f=freq(note)
 p=f*t+.023*sine(4.1*t)+.0018*sine(6.24*t)
 x=(sine(p)+.39*sine(p*2.001)*np.exp(-t*2)+.113*sine(3.006*p+.02)*np.exp(-t*3.3)+.12*sine(4.011*p)*np.exp(-t*4.5)+.066*sine(6.82*p)*np.exp(-t*10))
 x+=.27*sine(p*.9982+.022)+.061*band(t,350,4330)*np.exp(-t*80)
 add(at,x*vol*gate(t,.005,.22)*np.exp(-t/decay),pan,rv,dl)
def harp(at,note,amp,pan,length=.82):
 t=tt(length); f=freq(note)
 u=t*f-.08*np.exp(-t*54.)
 x=sine(u+.092*np.exp(-t*14)*sine(2*u))+.35*sine(2.002*u)*np.exp(-t*4.4)+.13*sine(3*u)*np.exp(-t*7.)
 add(at,x*amp*np.exp(-t*5.1)*gate(t,.013,.23),pan,.48,.29)
def ensemble(at,notes,volume,duration,att=.52,tail=.77,bright=1):
 # Pequenos desvios de afinação e de arco em cada voz.
 t=tt(duration)
 env=gate(t,att,tail)
 for i,n in enumerate(notes):
  f=freq(n)
  place=np.sin(i*4.575)*.52
  for j in range(4):
   vibrato=sine(t*rand(4.08,5.1)+rand())*.0015+ .0008*sine(.51*t+rand())
   p=integrate(f*(1+rand(-.0038,.0038)+vibrato))+rand()
   v=.5+.21*sine(t*.4+rand())+.27*env
   tone=sine(p)
   for harmonic in range(2,10):
    tone+=sine(p*harmonic)*(v*bright)**.66*harmonic**(-1.33)*(.93+.11*sine(t*.44+.2*harmonic))
   add(at+rand(0,.019),tone*env*volume*(.38+.097*v)*(1.-.31*i/len(notes)),place+.26*(-1)**j,.46)
def bass(at,n,dur,volume):
 t=tt(dur)
 p=freq(n)*t+.02*sine(.36*t)
 c=sine(p)+.28*sine(p*2+.002*sine(.5*t))+.17*sine(p*3+.051*sine(1.25*t))+.08*sine(p*4.002)
 add(at,filter(c,266)*gate(t,.146,.416)*volume,0,.061)
def drum(at,amp,low=48,dur=1.6):
 t=tt(dur); p=low*t-.76*np.exp(-51*t)-.64*np.exp(-9*t)
 v=sine(p)+.47*sine(1.5*p+.12)*np.exp(-t*3.4)+.21*sine(2.4*p+.28)*np.exp(-t*9)
 v+=.54*band(t,66,163)*np.exp(-t*4.9)+.34*band(t,119,690)*np.exp(-t*16)+.16*band(t,880,3990)*np.exp(-t*52)
 add(at,amp*v*gate(t,.003,.39)*np.exp(-t*3.91),0,.33)
def brush(at,amp,pan):
 t=tt(.47)
 c=band(t,4310,12000)+.64*band(t,850,2210)
 add(at,c*amp*gate(t,.002,.21)*np.exp(-t*20),pan,.16,.125)
def passby(peak,attack,release,amp,pan,lo=105,hi=1300,tone=145):
 t=tt(attack+release)
 d=t-attack
 env=gate(t,attack,release)**2.44
 pan=np.tanh((d*4)/(attack+release))*pan
 wind=band(t,lo,hi)*.39+band(t,lo*.51,lo*1.6)*.54+.084*band(t,1960,8545)
 x=wind+.58*sine(integrate(tone*1.19**(-np.tanh(5*d))))
 add(peak-attack,amp*x*env,pan,.25)
def sea(at,duration,amp):
 t=tt(duration)
 for pan in [-.83,.81]:
  swell=.54+.29*sine(t*.24+pan*.05)+.17*sine(t*.431+.25*pan)
  air=band(t,610,1940)+.43*band(t,2000,8600)
  x=(.86*band(t,78,341)+.42*air*swell)*(.47+swell)
  add(at,x*gate(t,2.66,3.5)*amp,pan,.143)
def crystal(at,span,scale,count,vol):
 for i in range(count):
  q=rand()
  note=random.choice(scale)+random.choice([0,12])
  d=rand(.18,.59)
  t=tt(d)
  f=freq(note)
  phase=f*t-.2*np.exp(-t*63)
  x=sine(phase)+.37*sine(phase*2.44)*np.exp(-t*25)
  add(at+q*span,vol*x*gate(t,.006,.13)*np.exp(-t*14)*np.sin(pi*q)**.6,rand(-.93,.93),.83,.21)
def call(at,note,amp,pan):
 t=tt(2.8)
 p=integrate(freq(note)*(1-.097*np.exp(-t*6.)+.095*np.sin(t*2.7)-.28*smooth((t-1.23)/1.5)+.005*sine(4.5*t)))
 x=sine(p)+.38*sine(2.003*p)+.17*sine(3.012*p)+.19*band(t,490,1300)
 add(at,x*gate(t,.56,1.72)*amp,pan*.67*sine(t*.34),.87,.34)
def keyboard():
 for k in range(25):
  at=.374+k/8.47+rand(-.009,.009)
  body=rand(322,536)
  v=.097*rand(.75,1.23)*(1.22 if k in (0,10,24) else 1.)
  for i in range(2):
   t=tt(.11)
   x=.65*band(t,1390,5330)*np.exp(-t*266)+.49*band(t,425,1100)*np.exp(-t*147)
   x+=sine(t*body*(1+.42*i))*np.exp(-t*81)+.37*sine(t*body*2.47)*np.exp(-t*124)
   x+=.27*sine(t*260)*np.exp(-t*44)
   add(at+i*.051,x*v*gate(t,.0006,.027)*(.46 if i else 1.),-.35+.67*((k%10)/10),.163)
keyboard()
sea(3.19,11.7,.024)
ensemble(0,[50,57,64,69],.021,4.97,1.77,1.74,.33)
bell(.29,74,.066,-.32,.81)
bell(1.57,69,.055,.16,.63)
bell(2.31,76,.04,.46,.44)
bell(3.189,81,.127,.22,1.)
drum(3.19,.179,73.42,1.24)
crystal(3.62,1.49,[78,81,86,88,90],48,.051)
passby(4.53,1.068,.84,.116,.79,135,2346,294)
passby(5.13,1.49,1.77,.125,-.48,72,550,102)
# Em Ré maior. Dez compassos a partir da transformação do ponto em sol.
progression=[
 (38,[50,57,62,64,66],[62,69,76,78,81]),
 (37,[49,57,61,64,69],[61,64,69,73,76]),
 (35,[47,54,59,62,66,69],[59,66,69,74,78]),
 (31,[43,50,57,59,62,66],[55,62,69,71,78]),
 (33,[45,52,57,62,64],[57,64,69,74,76]),
 (31,[43,50,55,59,62,69],[55,62,67,71,74]),
 (35,[47,54,59,62,66,69],[59,66,69,74,78]),
 (33,[45,52,57,61,64,71],[57,64,69,73,76]),
 (31,[43,50,57,59,62,66],[55,62,69,71,78]),
 (33,[45,52,57,62,64,69],[57,64,69,74,76])
 ]
for i,(root,chord,arp) in enumerate(progression):
 at=5+2.5*i
 v=[.87,.85,1.,1.07,.66,1.04,1.13,1.04,1.2,1.21][i]
 end=2.59 if i==9 else 3.44
 ensemble(at-.287,chord,v*.044,end,.72,.89,.86 if i<4 else 1.36)
 bass(at,root,2.48 if i in (4,9) else 2.835,.178*v)
 if i in (0,2,3,5,6,8,9):drum(at,.30 if i in (0,5,8) else .204, freq(root))
 if i in (2,3,5,6,7,8,9):
  for k,g in [(3,.11),(4,.123),(6,.084)]:
   drum(at+beat*k*.5,g, freq(root)*1.5,.89)
  for k in [1,3,4.5,5,6.5,7]:
   brush(at+beat*k*.5,.023 if k%2==1 else .013,.45*(-1)**int(k*2.15))
 for k,j in enumerate([0,1,2,1,3,2,4,2]):
  if i==4 and k>2 or i==9 and k>5: continue
  harp(at+beat*k*.5,arp[j],(.048 if k%2 else .078)*v,.41*sine(k*.35+i*.3))
 if i in (2,3,6,7,8,9):
  for k in [0,1.5,2,3,3.5]:
   harp(at+beat*k,root+12,.089*v,0,.69)
# O motivo de quatro notas reaparece uma oitava acima no voo.
for k,n in [(0,78),(1.5,81),(2.5,76),(3,74),(5,73),(6.5,69),(8,74),(9,78),(10,81),(11.5,85),(12,86),(14,81),(15,78),(16,76),(18,74),(20,71),(21.5,74),(23,78),(24,81),(25.5,86),(26,85),(27,81),(28,88),(29.5,85),(31,81),(32,86),(33,81),(34,78),(35,74),(36,76),(37,81)]:
 bell(5+k*beat,n,.104*(1.18 if k%4==0 else .78),.32*sine(k*.238),.79,.51,.23)
call(7.09,66,.043,-1)
call(10.28,69,.054,1)
call(13.07,71,.048,-1)
crystal(8.25,6.17,[83,86,90,93],42,.034)
for a,p in [(7.87,-.71),(9.73,.65),(11.44,-.67),(13.26,.77),(15.38,-.67)]:
 passby(a,1.02,1.04,.051,p,160,1020,184)
crystal(15.32,2.21,[76,81,85,88,93],65,.061)
passby(16.72,1.17,1.11,.113,.93,297,3754,420)
passby(17.61,1.41,1.23,.156,-.55,49,220,68)
for a,p in [(18.47,-.88),(19.27,.81),(19.79,-.83),(20.35,.74),(20.88,-.89)]:
 passby(a,.55,.63,.099,p,87,645,rand(94,139))
bell(21.97,88,.139,-.21,.94)
passby(22.04,1.47,1.99,.072,-.47,374,4630,622)
crystal(24.8,5.4,[78,81,86,88,90],60,.047)
passby(26.96,2.57,1.92,.109,-.87,60,891,147)
passby(30.15,1.48,.44,.145,.59,190,2520,280)
# Cadência. O último toque coincide com a reaparição do ponto.
drum(30.84,.36,52.47,2.25)
ensemble(30.68,[38,50,57,62,66,69,76],.047,5.1,.69,3.48,.78)
bass(30.84,38,3.33,.153)
for t,n,v,p in [(30.815,62,.17,-.18),(30.868,69,.13,.35),(31.202,76,.134,-.44),(31.53,78,.115,.39),(31.855,86,.093,.09),(32.45,81,.079,-.16)]:
 bell(t,n,v,p,1.16,.69,.21)
for i in range(1,5):
 n=round(i*beat*.75*R)
 delayed=echo[:-n,::(-1 if i%2 else 1)]*.59**(i-1)
 bus[n:]+=delayed
 hall[n:]+=delayed*.46
for i in range(2):
 t=tt(3.74)
 ir=band(t,145,6790)*gate(t,.036,.23)*np.exp(-2.27*t)
 ir+=.87*band(t,153,1376)*gate(t,.056,.41)*np.exp(-1.44*t)
 ir/=np.linalg.norm(ir)
 reverberated=signal.oaconvolve(hall[:,i]*.77+hall[:,1-i]*.32,ir)[:N]
 bus[:,i]+=reverberated*.82
 bus[:,i]=filter(bus[:,i],27,'high')
# Compressão suave estéreo com a mesma curva nos dois canais.
level=ndimage.uniform_filter1d((bus**2).mean(1),round(.33*R))
gain=(np.maximum(.025,level)/.025)**(-.25)
mix=.93*np.tanh(bus*gain[:,None]*1.51)
mix*=gate(tt(T),.14,1.39)[:,None]
print('Picos',db(np.max(abs(mix),axis=0)),'RMS por segundo',np.round(db(np.sqrt((mix.reshape(T,-1)**2).mean(1))),1))
write('trilha.wav',R,np.int16(mix*32767))
