"""Confere todo o fluxo e organiza as amostras que serão inspecionadas visualmente."""
import sys,cv2,numpy as np, json,os,subprocess
cv2.setNumThreads(3)
fname=sys.argv[1] if len(sys.argv)>1 else 'demo.mp4'
test=fname!='demo.mp4';tag='parcial' if test else 'final'
v=cv2.VideoCapture(fname)
indices=[0,121,136,159,174,205,244,273,306,337,373,401,429,456,480,510,540,567,599,639]
if test:indices=[35,126,144,193,235,306]
imgs=[];ls=[];vel=[];last=None;f=0
while True:
 ok,a=v.read()
 if not ok:break
 if f in indices:
  cv2.imwrite(f'trabalho/{tag}{f:03}.jpg',a,[cv2.IMWRITE_JPEG_QUALITY,96])
  b=cv2.resize(a,(672,378),interpolation=cv2.INTER_AREA)
  imgs.append(b)
 if f==177 and not test:
  cv2.imwrite('capa.jpg',a,[cv2.IMWRITE_JPEG_QUALITY,98])
 b=cv2.cvtColor(cv2.resize(a,(480,270),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
 ls.append([b.mean(),b.std()])
 if last is not None:vel.append(float(cv2.absdiff(last,b).mean()))
 last=b
 f+=1
v.release()
for j in range(0,len(imgs),4):
 m=imgs[j:j+4]
 rows=[np.hstack(m[k:k+2]) for k in range(0,len(m),2)]
 cv2.imwrite(f'trabalho/{tag}-painel{j//4}.jpg',np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,96])
info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,pix_fmt,r_frame_rate,nb_frames,duration,sample_rate,channels:format=duration,size','-of','json',fname]))
print(json.dumps(info,indent=2))
print('Quadros lidos',f,'Intervalo de luminância',np.min(ls,axis=0),np.max(ls,axis=0))
print('Variação média por intervalo de 30 quadros')
print([round(np.mean(vel[i:i+30]),3) for i in range(0,len(vel),30)])
print('Repetições no movimento:', [i for i in range(195,min(f-1,594)) if vel[i]<.03])
if not test:
 assert f==640
 assert np.min(ls,axis=0)[0]>24
 assert np.min(ls,axis=0)[1]>15
 assert not any(vel[i]<.03 for i in range(195,594))
 assert info['streams'][0]['codec_name']=='h264' and info['streams'][0]['pix_fmt']=='yuv420p'
 assert info['streams'][0]['r_frame_rate']=='30/1' and (info['streams'][0]['width'],info['streams'][0]['height'])==(1920,1080)
 assert info['streams'][1]['codec_name']=='aac'
 with open('trabalho/video_verificado.json','w') as fp:json.dump(dict(ffprobe=info,delta=vel),fp,indent=2)
