"""Uma tarde — composição e síntese originais. Duração de oito compassos."""
import numpy as np, wave
from scipy.signal import butter,sosfilt,fftconvolve
R=np.random.default_rng(605)
sr=48000
secs=640/30
n=round(sr*secs)
mix=np.zeros((n,2))
def freq(m):return 440*2**((m-69)/12)
def put(at,x,pan=0):
 i=int(at*sr);j=min(i+len(x),n)
 if j<=i:return
 mix[i:j]+=x[:j-i,None]*np.array([np.sqrt(.5-.5*pan),np.sqrt(.5+.5*pan)])
def tone(at,m,v,pan,kind=0,len_s=2.9):
 f=freq(m)
 t=np.arange(round(sr*len_s))/sr
 p=2*np.pi*f*(t+.000023*np.sin(t*26)+.000079*(1-np.exp(-36*t)))
 a=np.zeros(len(t))
 if kind==0:
  for k,w in enumerate([1,.38,.29,.131,.097,.041,.023,.011],1):
   a+=w*np.sin(k*p*(1+.000025*k*k)+.02*k)*np.exp(-(1.38+.50*k**1.23)*t)
  a+=.06*sosfilt(butter(3,3100,fs=sr,output='sos'),R.standard_normal(len(t)))*np.exp(-61*t)
  a*=1-np.exp(-260*t)
 elif kind==1:
  for q in [-.0018,.0018]:
   a+=.49*np.sin((1+q)*p+.61*np.sin(2*p)*np.exp(-4.7*t))*np.exp(-1.25*t)
  a+=.091*np.sin(3.004*p)*np.exp(-2.9*t)+.079*np.sin(4.003*p)*np.exp(-4*t)
  a*=1-np.exp(-55*t)
 else:
  a=(np.sin(p)+.34*np.sin(2.001*p)+.086*np.sin(3*p))*np.exp(-1.72*t)*(1-np.exp(-40*t))
 a*=np.clip((len_s-t)/.23,0,1)
 put(at,v*a,pan)
# Voicings, baixos e melodia com pequenas diferenças de ataque.
song=[
 (38,45,[54,57,61,64],[(0,69),(3,66),(5.5,64)]),
 (37,44,[52,56,57,61],[(1,61),(3.5,64),(5,69),(7,71)]),
 (35,42,[50,54,57,61],[(.5,73),(3,69),(6,66)]),
 (40,47,[55,59,62,66],[(1,64),(4,62),(5.5,59),(7,62)]),
 (43,50,[54,57,59,62],[(0,66),(2.5,69),(4.5,71)]),
 (42,49,[52,57,61,64],[(0,69),(3.5,64),(6,61),(7,62)]),
 (40,45,[50,55,59,62],[(.5,59),(2,62),(4.5,64),(6,61)]),
 (38,45,[54,59,61,64],[(0,62),(1,66),(2,69)])]
for j,(b,b2,ch,mel) in enumerate(song):
 start=8*j/3+.054
 tone(start,b,.154,-.05,2,2.28)
 if j!=7:tone(start+1.37,b2,.086,-.05,2,1.25)
 for q,m in enumerate(ch):
  tone(start+.026*q+.006,m,.063,-.36+.14*q,1,3.5)
 if j!=7:
  for k,h in enumerate([0,1.5,3,4.5,6.25]):
   sub=[ch[0],ch[2],ch[1],ch[3],ch[1]]
   tone(start+h/3+R.uniform(.003,.02),sub[k],.067 if k%2==0 else .047,-.34)
  for q,m in enumerate(ch[1:]):
   tone(start+1.83+q*.023,m,.021,.52,1,1.5)
 for q,(h,m) in enumerate(mel):tone(start+h/3+R.uniform(.002,.021),m,.102 if q==0 else .084,.24,0,3.55)
# Resposta de sala sintetizada
for c in range(2):
 t=np.arange(sr*2)/sr
 ir=R.normal(size=len(t))*np.exp(-3.9*t)*(t>.034)
 ir=sosfilt(butter(1,3900,fs=sr,output='sos'),ir)
 ir*=.245/np.sqrt(np.sum(ir*ir))
 for i in [.013,.026,.037,.051,.069,.083]:ir[int((i+c*.001)*sr)]+=.105
 mix[:,c]+=fftconvolve(mix[:,c],ir)[:n]
 air=sosfilt(butter(2,[160,770],fs=sr,output='sos',btype='bandpass'),R.standard_normal(n))
 mix[:,c]+=air*.012
t=np.arange(n)/sr
mix*=np.minimum(np.clip(t/.065,0,1),np.clip((secs-t)/1.46,0,1))[:,None]
mix=np.tanh(mix*1.72);mix*=.814/np.max(abs(mix))
with wave.open('trabalho/tarde.wav','wb') as f:
 f.setnchannels(2);f.setsampwidth(2);f.setframerate(sr);f.writeframes((mix*32767).astype('<i2').tobytes())
