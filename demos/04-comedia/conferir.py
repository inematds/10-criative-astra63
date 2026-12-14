import cv2
import numpy as np
from PIL import Image,ImageDraw
import subprocess,json,os
os.makedirs('revisao',exist_ok=True)
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json','demo.mp4']))
for s in probe['streams']:
 print({key:s[key] for key in ['codec_name','width','height','pix_fmt','r_frame_rate','nb_frames','duration','sample_rate','channels'] if key in s})
v,a=probe['streams']
assert (v['codec_name'],v['width'],v['height'],v['pix_fmt'],v['r_frame_rate'],v['nb_frames'],v['duration'],a['codec_name'])==('h264',1920,1080,'yuv420p','30/1','1350','45.000000','aac')
video=cv2.VideoCapture('demo.mp4')
prev=None;diff=[];std=[];all_frames=[]
selected=sorted(set([int(30*x+10) for x in range(45)]+[0,66,180,234,343,499,619,733,845,857,865,878,891,913,920,936,1010,1049,1100,1157,1186,1204,1215,1223,1229,1245,1291,1327,1349]))
for i in range(1350):
 ok,arr=video.read()
 assert ok
 small=cv2.resize(arr,(256,144),interpolation=cv2.INTER_AREA)
 std.append(small.std())
 if prev is not None:diff.append(cv2.absdiff(small,prev).mean())
 prev=small
 if i in selected:
  pic=Image.fromarray(cv2.cvtColor(cv2.resize(arr,(400,225),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB))
  all_frames.append((i,pic))
video.release()
print('desvio mínimo',min(std),'diferença mínima',min(diff),'pico',max(diff),'quadros iguais',np.sum(np.array(diff)==0))
for k in range(0,len(all_frames),12):
 sheet=Image.new('RGB',(1200,980),'#131027')
 for n,(i,pic) in enumerate(all_frames[k:k+12]):
  x=(n%3)*400;y=n//3*245
  sheet.paste(pic,(x,y));ImageDraw.Draw(sheet).text((x+9,y+226),'%d   %.2f s'%(i,i/30),fill='white')
 sheet.save(f'revisao/painel{k//12}.jpg',quality=92)
audio=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','demo.mp4','-map','0:a','-f','f32le','-']),dtype=np.float32).reshape(-1,2)
pause=audio[int(40.505*48000):int(41.005*48000)]
print('pico na pausa de 500 ms',float(np.max(abs(pause))),'pico total',float(np.max(abs(audio))))
