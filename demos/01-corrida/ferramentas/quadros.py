import subprocess as sp, numpy as np
from PIL import Image
from pathlib import Path
Path('verificacao').mkdir(exist_ok=True)
q=[0,33,64,93,104,113,132,150,176,181,188,198,210,219,224,234,250,269,274,290,305,316,324,330,340,350,367,379,392,408,413,427,438,458,475,488,493,501,512,519,523,528,534,541,552,565,579,600,611,619,632,650,660,680,695,705,720,737,746,757,769,783,797,807,830,855,874]
p=sp.Popen(['ffmpeg','-loglevel','error','-i','demo.mp4','-vf','scale=640:360:flags=lanczos:in_color_matrix=bt709','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
prev=None;deltas=[];idx=0;li=[];tiles=[]
while True:
 b=p.stdout.read(640*360*3)
 if not b:break
 img=np.frombuffer(b,'u1').reshape((360,640,3))
 img1=img[66:320,80:560,::].astype('f')
 li.append(round(float(img1.mean()),1))
 if prev is not None:deltas.append(round(float(np.abs(img1-prev).mean()),3))
 if idx in q:
  tiles.append(Image.fromarray(img))
 prev=img1;idx+=1
p.wait()
print(idx,'quadros, brilho central',min(li),max(li),'diferença entre quadros',min(deltas),max(deltas),'perto da entrada',deltas[316:346],'perto da saída',deltas[503:531])
for i in range(0,len(tiles),12):
 im=Image.new('RGB',(1920,360*((len(tiles[i:i+12])+2)//3)))
 for k,frame in enumerate(tiles[i:i+12]):im.paste(frame,(k%3*640,k//3*360))
 im.save('verificacao/revisao'+str(i//12)+'.jpg',quality=95)
