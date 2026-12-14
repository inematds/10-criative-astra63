import subprocess,math
import numpy as np
from scipy import signal,ndimage
from scipy.io import wavfile
from circuito import HITS,FIRST,LATCH
R=48000
N=R*45
rng=np.random.default_rng(93)
tau=np.pi*2
mus=np.zeros((N,2))
fx=np.zeros_like(mus)
voice=np.zeros_like(mus)
def tt(d):return np.arange(round(d*R))/R
def smooth(v):return np.minimum(1,np.maximum(0,v))
def env(t,up=.004,down=.023):
 return smooth(t/up)*smooth((t[-1]-t)/down)
def add(bus,at,y,gain=1,pan=0):
 i=round(at*R)
 if i<0:y=y[-i:];i=0
 if i>=N:return
 y=y[:N-i]
 p=np.linspace(*pan,len(y)) if isinstance(pan,tuple) else pan
 bus[i:i+len(y),0]+=y*np.sqrt(1-p)*gain
 bus[i:i+len(y),1]+=y*np.sqrt(1+p)*gain
def eq(y,f,typ='highpass',order=2):
 return signal.sosfilt(signal.butter(order,f,btype=typ,fs=R,output='sos'),y)
def clean(n,start,stop,rate):
 file=f'voz/{n:02}/generated.wav'
 raw=subprocess.check_output(['ffmpeg','-loglevel','error','-i',file,'-af',f'atrim=start={start}:end={stop},asetpts=PTS-STARTPTS,atempo={rate},aresample=48000','-f','f32le','-'])
 y=np.frombuffer(raw,dtype='<f4').astype(float)
 y=eq(y,94)
 y=eq(y,11700,'lowpass')
 # projeção da voz. compressor RMS e atenuação de sibilantes
 y+=eq(y,[1300,3650],'bandpass')*.14
 def rms(a,L):return np.sqrt(np.maximum(1e-9,ndimage.uniform_filter1d(a*a,L)))
 e=rms(y,3800)
 level=np.percentile(e,68)
 y/=level
 y*=np.minimum(1.85,np.maximum(e/level,.1)**(-.52))
 hi=eq(y,6200)
 y-=hi*.43*smooth((rms(hi,650)-.095)/.20)
 y=np.tanh(.31*y)
 y*=env(np.arange(len(y))/R,.009,.033)
 return y*.145/np.sqrt(np.mean(y**2))
# Os pontos de corte retiram as repetições que vieram depois das frases.
speech=[
 (1,.00,3.99, .975,.07),
 (2,.00,4.06, .957,4.48),
 (3,.00,1.711, .96,9.22),
 (3,1.715,3.836, .946,11.79),
 (4,.00,4.06, .965,14.68),
 (5,.00,4.83, .963,19.51),
 (6,.00,3.91, .957,25.50),
 (7,.00,2.96, .952,30.53),
 (8,.00,3.21, .934,34.24),
 (9,.00,1.73, .959,38.41),
 (9,1.753,2.82,.936,40.71)]
for n,a,b,rate,pos in speech:
 y=clean(n,a,b,rate)
 add(voice,pos,y)
 print('Voz',n,pos,round(pos+len(y)/R,3))
def freq(m):return 440*2**((m-69)/12)
def sound(m,d,kind,bend=0):
 t=tt(d); f=freq(m);p=tau*f*(t+bend*t*np.exp(-t*14))
 if kind=='bass':
  a=np.sin(p)*.79+np.sin(2*p)*.24+np.sin(3*p)*.11+np.sin(5*p)*.06
  a*=.68+.32*np.exp(-t*11)
 elif kind=='pluck':
  a=np.sin(p+.73*np.exp(-t*24)*np.sin(p*2.004))+.35*np.sin(2*p)+.22*np.sin(3.004*p)+.10*np.sin(4.78*p)
  a*=np.exp(-t*8)
 elif kind=='pulse':
  a=sum((np.sin(i*p)/i for i in [1,3,5,7,9]))*.76+.16*np.sin(2*p)
  a*=.56+.44*np.exp(-t*10)
 elif kind=='bell':
  a=(np.sin(p)+.27*np.sin(2.01*p)+.14*np.sin(4.1*p))*np.exp(-t*5.1)
 elif kind=='pad':
  a=(np.sin(p)+.48*np.sin(p*1.005)+.15*np.sin(2*p))*.55
  a*=env(t,.13,.22)
 return a*env(t,.003,.028)
def note(pos,m,d=.25,g=.03,kind='pluck',pan=0,delay=0,bus=mus):
 y=sound(m,d,kind,.015 if kind=='pluck' else 0)
 add(bus,pos,y,g,pan)
 if delay:
  add(bus,pos+delay,y,g*.21,-pan)
  add(bus,pos+2*delay,y,g*.09,pan)
def noise(d,l,h):
 t=tt(d)
 y=eq(rng.normal(size=len(t)),[l,h],'bandpass')
 return y/np.sqrt(np.mean(y*y))
def kick(at,g):
 t=tt(.29)
 y=np.sin(tau*(49*t+2.45*(1-np.exp(-t*47))))*np.exp(-t*16)*env(t,.001)
 add(mus,at,y,g)
def snare(at,g):
 t=tt(.20)
 y=(noise(.2,670,8700)*.55+np.sin(tau*185*t))*np.exp(-t*25)*env(t,.0005)
 add(mus,at,y,g,.06)
def hat(at,g,pan):
 t=tt(.09);add(mus,at,noise(.09,6700,13100)*env(t,.001)*np.exp(-t*53),g,pan)
# groove em 4/4, baixo sincopado, timbres de pulso e sinos
chords=[(38,[62,65,69,72,76]),(34,[62,65,69,70,74]),(41,[60,65,69,72,79]),(36,[60,64,67,70,74]),(31,[58,62,65,69,74]),(33,[61,64,67,69,76])]
def groove(start,end,seq,beat=.417,style='go'):
 for bar in range(300):
  B=start+4*beat*bar
  if B>=end:break
  root,C=chords[seq[bar%len(seq)]]
  mood=style=='quiet';drive=style=='go'
  for j,m in enumerate(C[:4]):note(B,m,min(beat*4,end-B)+.18,.013 if drive else .009,'pad',-.46+.29*j)
  for i in range(16):
   a=B+beat*i*.25
   if a>=end:break
   if i in (0,6,8,11,14):
    if not mood or i in (0,8):
     n=root+{0:0,6:12,8:7,11:12,14:7}[i]
     note(a,n,beat*(.77 if i in (0,8) else .4),.063 if drive else .046,'bass')
   if i in (0,6,8,14) and not mood:kick(a,.086 if drive else .063)
   if i in (4,12) and not mood:snare(a,.046)
   if i%2==0 and not mood:hat(a,.012 if i%4==2 else .007,-.31+.05*i)
   if i in (2,10,13) and drive:
    for j,m in enumerate(C[1:4]):note(a,m,.145,.018,'pluck',-.51+.38*j)
   if i in (0,3,6,9,11,14) and not drive:
    n=C[{0:1,3:2,6:4,9:3,11:1,14:2}[i]]
    note(a,n-(12 if mood else 0),.22,.022 if mood else .024,'pluck',.3*np.sin(i),.19)
   if drive and i in (1,4,7,10,14):
    m=C[[1,2,4,3,2][[1,4,7,10,14].index(i)]]+(12 if bar%2 else 0)
    note(a,m,.107 if i!=14 else .19,.019,'pulse',.38,.162)
groove(0,4.03,[0,1,2],.417)
groove(5.28,9.14,[0,4,5],.425,'tech')
groove(9.27,14.46,[0,1,5],.42)
groove(14.58,19.48,[4,5,0],.42,'quiet')
groove(19.50,25.07,[1,2,3],.46,'go')
groove(25.25,28.30,[4,5],.435,'quiet')
groove(30.37,35.58,[0,1,5],.433,'tech')
groove(35.60,39.93,[4,5,5],.46,'quiet')
groove(40.64,44.22,[1,2],.43,'go')
# tema de cinco notas
for a in [0,11.91,40.64]:
 for i,m in enumerate([77,81,84,81,86]):
  note(a+[0,.21,.312,.62,.83][i],m,.27,.024,'bell',-.32,.218)
for m in [38,62,65,69,76]:note(44.28,m,.65,.05 if m==38 else .025,'bass' if m==38 else 'bell')
def chirp(at,f0,f1,d,g=.06,pan=0,k=1):
 t=tt(d);u=t/d
 p=tau*np.cumsum(f0+(f1-f0)*(u**k))/R
 y=np.sin(p)+.18*np.sin(2*p)
 add(fx,at,y*env(t,.003,.018),g,pan)
def click(at,g=.90,pan=-.2,tone=1):
 for delay,f,gain in [(0,930,.112),(.038,620,.070)]:
  t=tt(.095)
  y=noise(.095,1250,9300)*.74+np.sin(tau*f*tone*t)+.45*np.sin(tau*f*t*2.73)
  add(fx,at+delay,y*env(t,.0005)*np.exp(-t*77),gain*g,pan)
 t=tt(.144);y=np.sin(tau*(120*t+.94*(1-np.exp(-t*62))))*np.exp(-t*28)*env(t,.001)
 add(fx,at,y,g*.152,pan)
def sweep(center,d=.31,g=.042,sign=1):
 t=tt(d); p=t/d
 y=noise(d,210,4000)*.44+noise(d,115,950)*.64
 add(fx,center-d*.52,y*(np.sin(p*np.pi)**2.7),g,(-sign*.79,sign*.79))
def chime(at,m,g=.066):
 note(at,m,.84,g,'bell',.22,.118,fx)
def steps(at,num):
 for i in range(num):
  t=tt(.138)
  a=at+i*.189
  y=noise(.138,120,800)*.51+np.sin(tau*(157-50*t)*t)
  add(fx,a,y*np.exp(-t*27)*env(t,.002),.073,-.32)
  add(fx,a+.025,noise(.138,2000,8300)*np.exp(-t*38)*env(t),.016,-.23)
steps(.04,5)
def roller(a,d):
 t=tt(d)
 y=noise(d,190,1130)*(.35+np.sin(t*72)**8)+.4*np.sin(tau*144*t)
 add(fx,a,y*env(t,.12,.12),.041,(.55,-.13))
roller(.01,.91)
for j,a in enumerate([.78,1.19,1.72]):chirp(a,300+j*170,550+j*230,.088,.048,.3,.5)
sweep(2.87,.47,.038)
for i,c in enumerate([3.36,5.21,9.06,12.43,14.55,25.10,30.34,34.03,38.10]):sweep(c,.30 if i%2 else .36,.052,1 if i%2 else -1)
sweep(4.058,.245,.045,-1)
click(FIRST,1.5)
chime(4.216,84,.096)
chirp(4.223,1060,162,.26,.067,-.1,.55)
for i in range(7):chirp(6.33+i*.078,380+71*i,470+94*i,.049,.041,-.8+i/10)
chime(LATCH,79);chime(LATCH+.088,86)
for i,a in enumerate(HITS):
 click(a,1.2,-.42,1+(.034*i))
 chirp(a+.015,680+i*44,718+i*44,.059,.038,.15)
chime(11.94,86)
for a in [12.70,13.32,13.95]:chirp(a,270,119,.117,.062,-.46)
for i,m in enumerate([76,81,84,88]):note(12.97+.094*i,m,.17,.055,'pulse',.26,.132,fx)
for j in range(10):
 a=15.17+j*.432
 t=tt(.063)
 y=(noise(.063,920,4100)*.59+np.sin(tau*(1460-j%2*225)*t))*np.exp(-t*88)*env(t,.0006)
 add(fx,a,y,.09,(-1)**j*.25)
click(20.56,1.1);sweep(20.9,.6,.045)
for i in range(6):chirp(20.56+i*.086,600*1.16**i,618*1.16**i,.05,.036,i*.1)
def door(a,b):
 t=tt(b-a);v=np.sin(np.pi*t/t[-1])**.54
 p=tau*np.cumsum(75+109*v)/R
 y=(np.sin(p)*.76+.36*np.sin(3*p)+.17*np.sin(7*p)+.52*noise(b-a,280,1310)+.15*noise(b-a,2400,7500))
 add(fx,a,y*v,.054)
 click(b,.87,.2,.42)
 chirp(b,144,54,.158,.093,.16,.35)
door(22.13,24.48)
chirp(25.96,496,856,.146,.048,-.38,1.8);chirp(26.57,600,1050,.13,.058,.32,1.8)
# fita rebobinando
sweep(28.36,.38,.058)
t=tt(1.92)
y=(noise(1.92,1500,5500)*.38+np.sin(tau*(524*t+173*t*t)+4*np.sin(t*71))*.67)
add(fx,28.35,y*env(t,.1,.20)*(.52+.23*np.sin(t*27)),.073,(.76,-.76))
for j in range(12):
 chirp(30.47+j*.093,610*1.073**j,590*1.075**j,.073,.031,-.65+j*.114)
for j in range(3):sweep(31.86+.67*j,.57,.021)
chime(32.18,90,.035)
roller(34.15,1.34)
for a in [35.05,35.36,35.65]:
 chirp(a,211,157,.158,.064,.23,.3)
 chirp(a,422,314,.128,.036,.23,.3)
for j in range(3):
 chirp(36.32+j*.65,715,712,.066,.035,.24)
for j in range(3):chirp(38.24+.128*j,353-j*54,161,.106,.057,-.25)
sweep(40.56,.272,.06)
click(40.62,1.15,.2,.49)
for j,m in enumerate([74,78,81,86]):note(40.63+j*.069,m,.297,.059,'pulse',.26,.12,fx)
roller(41.91,.81);steps(41.91,3)
chime(42.47,86,.063)
door(42.64,44.35)
chime(44.36,81,.087);chime(44.49,88,.069)
# espaço e inteligibilidade
def echo(bus):
 for tm,g in ((.048,.069),(.091,.046),(.168,.021)):
  j=round(R*tm);bus[j:]+=bus[:-j,::-1]*g
echo(fx);echo(voice)
lev=ndimage.uniform_filter1d(abs(voice[:,0]),9400)
duck=smooth(lev/.065)
mus*= (1.04-.41*duck)[:,None]
fx*= (1-.19*duck)[:,None]
t=tt(45)
mus*= (1-.94*smooth((t-39.76)/.2)*smooth((40.64-t)/.06))[:,None]
mix=(mus+fx+voice)*env(t,.006,.072)[:,None]
for a in (voice,fx,mus,mix):print('RMS, pico',round(20*np.log10(np.sqrt(np.mean(a*a))),2),np.max(abs(a)))
peak=ndimage.maximum_filter1d(np.max(abs(mix),axis=1),size=2553)
gain=ndimage.uniform_filter1d(np.minimum(1,.85/np.maximum(.001,peak)),size=1713)
mix*=gain[:,None]
wavfile.write('mix.wav',R,(mix*32767).astype(np.int16))
