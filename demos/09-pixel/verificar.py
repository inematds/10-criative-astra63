import numpy as np, subprocess,sys,os
from PIL import Image
from pathlib import Path
from pixel import draw,text,blank,put,box
import json
arq='demo.mp4'
pasta=Path('provas')
pasta.mkdir(exist_ok=True)
spec=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,codec_type,width,height,pix_fmt,r_frame_rate,sample_rate,channels,duration,nb_frames:format=duration,size','-of','json',arq]))
print(json.dumps(spec,indent=2))
v,a=spec['streams']
assert (v['width'],v['height'],v['r_frame_rate'],v['pix_fmt'],v['codec_name'],v['nb_frames'])==(1920,1080,'30/1','yuv420p','h264','1350')
assert a['codec_name']=='aac' and float(a['duration'])==45
samples=[0,.65,1.1,1.59,2.10,2.37,2.67,3.14,3.72,4.16667,4.50,5,5.53,6.8,7.1,8.54,9.31,10.73,11.03,12.22,12.8,13.66,14.84,15.36,16.64,18.8,19.6,20.6,21.46,22.7,23.5,24.63,25.61,26.34,27.55,28.53,29.63,30.66,31.55,32.75,33.82,34.55,35.60,36.37,37.74,38.4,39.53,40.39,40.86,41.43,41.87,42.26,42.76,43.47,44.34,44.94]
samples=list(map(lambda x:round(x*30),samples))
cmd=['ffmpeg','-loglevel','error','-i',arq,'-vf','scale=384:216:flags=area','-pix_fmt','rgb24','-f','rawvideo','-']
p=subprocess.Popen(cmd,stdout=subprocess.PIPE)
last=None; motion=[]; extract=[]
for j in range(1350):
 f=p.stdout.read(384*216*3)
 if j in samples:extract.append((j,Image.frombytes('RGB',(384,216),f)))
 img=np.frombuffer(f,dtype=np.uint8)
 assert (np.ptp(img)>80)
 if last is not None:motion.append(np.mean(np.abs(last.astype('int16')-img)))
 last=img.copy()
p.stdout.close();assert p.wait()==0
runs=[];k=0
for j,d in enumerate(motion):
 if d<.065:k+=1
 else:
  if k>=4:runs.append((round((j-k)/30,2),round(j/30,2)))
  k=0
print('Trechos com pouquíssimo movimento:',runs,'Total de amostras:',len(extract))
for page in range(0,len(samples),12):
 batch=extract[page:page+12]
 sheet=draw(blank(384*3,232*((len(batch)+2)//3),'080717'))
 for j,(n,f) in enumerate(batch):
  x=(j%3)*384;y=(j//3)*232
  put(f,x,y);text(f'{n/30:.2f}',x+192,y+221)
 sheet.save(pasta/f'quadros-{page//12}.png')
