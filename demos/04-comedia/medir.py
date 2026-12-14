from scipy.io import wavfile
import glob,numpy as np
for p in sorted(glob.glob('vozes/*/generated.wav')):
 r,y=wavfile.read(p)
 vol=np.max(abs(y[:len(y)//240*240].reshape(-1,240).astype(float)),axis=1)
 v=np.where(vol>vol.max()*.04)[0]
 print(p.split('/')[1],len(y)/r, v[0]/100,v[-1]/100,' '.join(str((a/100,b/100)) for a,b in zip(v,v[1:]) if b-a>12))
