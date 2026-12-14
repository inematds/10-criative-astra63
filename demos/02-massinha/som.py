"""Trilha original. Timbres por síntese aditiva, ruído filtrado e modulação."""
from falas import frases
import soundfile as sf,numpy as np,subprocess
import scipy.signal as sig
from scipy.ndimage import gaussian_filter1d
from math import pi,sqrt,sin,cos,log10
sr=48000;length=45;N=sr*length
rng=np.random.default_rng(29)
def buf():return np.zeros((N,2),np.float32)
music=buf();sfx=buf();voice=buf()
def tline(d):return np.arange(int(sr*d),dtype='float64')/sr
def place(dest,x,start,gain,pan=0):
 k=round(start*sr);n=min(len(x),N-k)
 if k<0:x=x[-k:];k=0;n=min(len(x),N)
 if n>0:
  dest[k:k+n,0]+=gain*np.sqrt(1-pan)*x[:n]
  dest[k:k+n,1]+=gain*np.sqrt(1+pan)*x[:n]
def filt(x,f,typ='lowpass'):
 return sig.sosfilt(sig.butter(2,f,typ,fs=sr,output='sos'),x)
def rms(x):return np.sqrt(np.mean(x*x)+1e-12)
def mixvoice():
 # instante, recorte, velocidade e altura relativa
 cfg={'oi':(.178,2.06,1.067,1.21),'sim':(5.001,4.72,.946,1),'pesca':(10.703,3.222,.879,1),
 'dentro':(14.803,2.79,.886,1),'algas':(18.67,6.123,.844,1),'ossos':(27.235,3.617,.81,1),
 'tempo':(33.18,3.05,.822,1),'abrigo':(38.977,1.83,.804,1),'eu':(42.899,.957,.985,1.21)}
 for name,(start,d,tempo,pitch) in cfg.items():
  cmd=['ffmpeg','-loglevel','error','-i','voz/'+name+'/generated.wav','-af',f'atrim=end={d},highpass=f=83,aresample=48000,rubberband=tempo={tempo}:pitch={pitch}:transients=mixed:window=long:pitchq=quality,lowpass=f=11700','-f','f32le','-ac','1','-']
  x=np.frombuffer(subprocess.check_output(cmd),dtype=np.float32).astype(float)
  t=np.arange(len(x))/sr
  x*=np.clip(t/.012,0,1)*np.clip((t[-1]-t)/.037,0,1)
  env=np.sqrt(np.maximum(0,sig.fftconvolve(x*x,np.ones(4500)/4500,mode='same')))
  target=np.percentile(env,72)
  x=x*(target/(target*.38+env))**.49
  x=x/rms(x[np.abs(x)>rms(x)*.22])*.183
  x=.78*np.tanh(x/.78)
  place(voice,x,start,1,0)
  for dt,g,p in [(.051,.038,.4),(.094,.03,-.67),(.157,.019,.77)]:
   place(voice,filt(x,4700),start+dt,g,p)
  t1,t2=np.where(abs(x)>.025)[0][[0,-1]]/sr+start
  print(name,round(t1,3),round(t2,3),round(rms(x),4))
def freq(note):return 440*2**((note-69)/12)
def play(note,at,kind,gain,dur=.85,pan=0,dest=music):
 t=tline(dur);hz=freq(note);ph=2*pi*hz*t
 if kind=='madeira':
  b=np.sin(ph)*np.exp(-6.1*t)+.315*np.sin(2.013*ph+.14)*np.exp(-10*t)+.168*np.sin(ph*4.036)*np.exp(-19*t)+.061*np.sin(7.4*ph)*np.exp(-26*t)
  b*=1-np.exp(-440*t)
 elif kind=='fundo':
  b=(np.sin(ph+.11*np.sin(ph*.985))+.211*np.sin(2*ph)+.107*np.sin(ph*3))*np.exp(-3.52*t)*(1-np.exp(-104*t))
 elif kind=='harpa':
  b=(np.sin(ph)+.281*np.sin(ph*2.003+.314)*np.exp(-3*t)+.086*np.sin(3.998*ph)*np.exp(-6*t))*np.exp(-3.838*t)*(1-np.exp(-142*t))
 elif kind=='sino':
  b=(np.sin(ph+.015*np.sin(15*t))+.226*np.sin(2.005*ph+.41)*np.exp(-4*t)+.125*np.sin(3.912*ph)*np.exp(-15*t))*np.exp(-3.5*t)*(1-np.exp(-240*t))
 else:
  b=((np.sin(ph+.15*np.sin(14*t))+.426*np.sin(ph*1.006)+.36*np.sin(1.998*ph))*.64)*np.sin(t*pi/dur)**1.7
 b*=np.minimum(1,(dur-t)/.081)
 place(dest,b,at,gain,pan)
def score():
 # 21 compassos em compasso quaternário
 beat=60/112
 chords=[(38,[54,57,61,64]),(35,[54,57,62,66]),(31,[55,59,62,69]),(33,[52,57,61,71]),
 (38,[54,57,62,64]),(30,[54,57,61,64]),(31,[55,59,62,66]),(33,[52,55,62,64]),
 (35,[54,57,62,69]),(31,[55,59,62,66]),(38,[54,57,61,64]),(33,[52,57,61,64]),
 (36,[52,55,59,62]),(31,[54,55,59,62]),(38,[54,57,62,69]),(33,[52,57,59,62]),
 (31,[55,59,62,66]),(35,[54,57,62,66]),(40,[55,59,62,66]),(33,[52,55,61,64]),(38,[54,57,62,64])]
 phrases=[[74,76,78,81,78],[74,71,69,66,69],[71,74,78,76,74],[69,71,73,76,81]]
 for j,(bass,ch) in enumerate(chords):
  at=beat*4*j;bridge=8<=j<12
  gain=.74 if bridge else 1
  if j==19:gain=.49
  for k,note in enumerate(ch):
   play(note,at-.179,'ar',.0125*gain,2.99,(-1)**k*.46)
  for k in (0,2,3.53):
   if k>2 and j%2 or j==20 and k>0:continue
   play(bass+(7 if k==2 else 0),at+k*beat,'fundo',.076*gain if k!=3.53 else .033,.971)
  for k in range(8):
   if j==20:break
   if k in (0,3,4,6) or bridge:
    play(ch[(k+j*2)%4]+(12 if bridge else 0),at+beat*(k*.5+.026*(k%2)),'harpa',.02*gain,.771,.297*cos(j+k))
   if k in [2,6] and not bridge:
    t=tline(.1)
    a=filt(rng.normal(size=len(t)),[1380,4600],'bandpass')*np.exp(-44*t)
    place(music,a,at+k*.5*beat,.023*gain,.1)
   if not bridge and j!=19:
    t=tline(.109)
    a=filt(rng.normal(size=len(t)),[6100,9570],'bandpass')*np.exp(-40*t)*(1-np.exp(-810*t))
    place(music,a,at+beat*(k*.5+.023*(k%2)),(.011+.01*(k%2))*gain,(-1)**k*.49)
  if j in (1,2,4,5,7,9,10,11,14,15,16,17,18):
   for k,note in enumerate(phrases[j%4]):
    if j%3==2 and k%2==0:continue
    play(note,at+beat*[0,.525,1.49,2.518,3.013][k],'madeira',.052*gain,.75,.28*sin(k+j))
 for at,note,dur in [(0,74,1),(.138,81,.81),(1.978,78,1),(2.251,81,1),(2.538,86,1),(3.72,69,.51),(4.11,74,.64),(4.37,81,.91),(4.62,86,1.3),(36.81,71,.84),(37.09,74,.881),(37.345,81,.763),(37.87,78,1.202),(38.132,76,.74),(38.36,74,.84),(41.54,69,.6),(41.846,73,.68),(42.267,76,.69),(42.6,81,.86),(43.808,74,1.14),(43.97,78,.98),(44.095,81,.905),(44.255,86,.744)]:
  play(note,at,'madeira' if note<84 else 'sino',.067,dur,.21*sin(at*3))
def bubble(at,hz,p,g=.069,d=.144):
 t=tline(d)
 b=np.sin(2*pi*hz*(t+2.16*t*t-.0014*np.sin(34*t)))*(1-np.exp(-530*t))*np.exp(-6.6*t/d)
 place(sfx,b,at,g,p)
def shimmer(at,bright=True):
 tone=[71,74,78,81,86,90,93] if bright else [86,81,78,76,74,71,69]
 for j,n in enumerate(tone):play(n,at+j*.088,'sino',.035,.91,-.56+j*.167,sfx)
 t=tline(.953)
 noise=filt(rng.normal(size=len(t)),[390,2600],'bandpass')
 place(sfx,noise*np.sin(pi*t/.953)**3,at-.018,.059,.245)
 for j in range(11):bubble(at+.065*j,rng.uniform(470,1700),rng.uniform(-.59,.59),.036,.153)
def fx():
 for j in range(2):
  x=filt(rng.normal(size=N),[94,462] if j else [250,1154],'bandpass')
  place(sfx,x,0,.044 if j else .022,.8*(-1)**j)
 for i in range(62):
  bubble(rng.uniform(0,44.95),rng.uniform(409,1340),rng.uniform(-.95,.95),rng.uniform(.009,.028),rng.uniform(.082,.283))
 for k in [1.941,2.081,2.38,2.58,2.81,3.03,3.349,3.637,4.0,4.13,4.278,7.777,8.203,8.488,8.74,10.842,11.179,11.661,12.249,13.394,13.62,13.817,14.212,18.877,19.08,21.009,26.93,27.19,38.45,38.64,39.294,39.6,41.26,41.44,42.21,42.515,43.902,44.235]:
  bubble(k,rng.uniform(317,968),sin(k*3)*.439,.082,.21)
 for at in [3.588,13.437,41.1]:
  t=tline(.312)
  x=np.sin(2*pi*142*(t+2.01*t*t+.01*np.sin(41*t)))*(1-np.exp(-248*t))*np.exp(-17*t)
  place(sfx,x,at,.115,.18)
 for j,t in enumerate([10.015,17.719,26.185,33.566]):shimmer(t,j%2==1)
 for j,k in enumerate([20.61,21.56,22.06,22.562,23.02,23.552,24.019,24.49,24.98,25.475]):
  play([86,90,93,88,86][j%5],k,'sino',.028,1.054,cos(k)*.51,sfx)
 for j,at in enumerate([28.176,28.417,28.603,28.907,29.264,29.653,30.2,30.702,31.213,31.637,32.033,32.372,32.61,32.883]):
  play([62,66,69,74,76,78,81][j%7],at,'madeira',.048,.327,sin(3*at)*.412,sfx)
def finish():
 # Espaço curto no ambiente, trilha rebaixada durante as falas
 for lag,g in [(0.145,.115),(.241,.118),(.399,.067)]:
  i=int(lag*sr);music[i:]+=music[:-i,::-1]*g
 speech=np.sqrt(np.mean(voice.reshape(-1,480,2)**2,axis=(1,2)))
 key=np.interp(np.arange(N)/480,np.arange(len(speech)),gaussian_filter1d(np.minimum(1,speech*17),11))
 t=np.arange(N)/sr
 master=voice+music*(1.12-.527*key[:,None])+sfx*(.925-.31*key[:,None])
 master*=np.minimum(1,t/.021)[:,None]*np.minimum(1,(45-t)/.333)[:,None]
 master=.93*np.tanh(master*1.36)
 sf.write('voz/mix.wav',master,sr,subtype='PCM_24')
 for a in [voice,music,sfx,master]:print('RMS',round(20*log10(rms(a)),2),'pico',round(20*log10(abs(a).max()),2))
if __name__=='__main__':
 mixvoice();score();fx();finish()
