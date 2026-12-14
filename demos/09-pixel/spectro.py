from PIL import Image
import glob
import numpy as np
import scipy.signal as s
import scipy.io.wavfile as w
imgs=[]
for a in sorted(glob.glob('voz/*/generated.wav')):
 sr,y=w.read(a)
 f,t,p=s.stft(y/32768.,sr,nperseg=640,noverlap=520)
 im=np.uint8(np.clip((20*np.log10(abs(p[:145])+1e-6)+68)*5,0,255)[::-1,:])
 im=np.pad(im,((4,2),(0,1600-len(t))))
 im[-5:,::20]=255;im[:,::200]=110
 imgs.append(im)
Image.fromarray(np.concatenate(imgs)).save("vozes.png")
