import glob,wave
import numpy as np
for file in sorted(glob.glob('voz/*/generated.wav')):
 a=wave.open(file)
 y=np.frombuffer(a.readframes(a.getnframes()),np.int16)/32768
 print(file[4:6],len(y)/24000)
 print("   "+''.join(str(i//20%10) if i%20==0 else ' ' for i in range(0,len(y)//1200)))
 print('   '+''.join(' .-^+=#@'[min(7,max(0,round(10+2.7*np.log10(np.mean(abs(y[f:f+1200]))+0.00001))))] for f in range(0,len(y),1200)))
