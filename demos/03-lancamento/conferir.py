"""Verificação por decodificação completa e amostras para inspeção visual."""
import cv2,numpy as np,subprocess
from pathlib import Path
subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,r_frame_rate,pix_fmt,duration,sample_rate,channels,color_space:format=size,duration','demo.mp4'],check=True)
out=Path('revisao')
out.mkdir(exist_ok=True)
cam=cv2.VideoCapture('demo.mp4')
cv2.setNumThreads(3)
select=[0,9,17,33,42,53,68,81,91,96,106,112,117,123,128,133,138,143,149,154,160,170,188,203]+list(range(216,906,12))+[911,918,925,931,937,943,950,955,962,969,980,1001,1021,1042,1060,1079]
last=None; differences=[];luminosity=[];index=0;batch=[]
def save():
 global batch
 rows=[]
 while len(batch)<12:batch.append(np.zeros_like(batch[0]))
 for i in range(0,12,3):rows.append(np.hstack(batch[i:i+3]))
 cv2.imwrite(str(out/f'painel{select.index(index)//12}.jpg'),np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,94])
 batch=[]
while True:
 ok,im=cam.read()
 if not ok:break
 assert im.shape==(1080,1920,3)
 thumb=cv2.resize(im,(480,270),interpolation=cv2.INTER_AREA)
 gray=cv2.cvtColor(thumb,cv2.COLOR_BGR2GRAY)
 if last is not None:differences.append(np.mean(cv2.absdiff(last,gray)))
 last=gray
 luminosity.append(np.percentile(gray,99.95))
 if index in select:
  cv2.putText(thumb,str(index),(7,18),cv2.FONT_HERSHEY_SIMPLEX,.45,(169,203,216),1,cv2.LINE_AA)
  batch.append(thumb)
  if len(batch)==12 or index==select[-1]:save()
 index+=1
cam.release()
print('Quadros decodificados',index,'/ 1080. Percentil 99,95 mínimo',np.min(luminosity))
print('Pares consecutivos iguais',int(np.count_nonzero(np.array(differences)==0)))
print('Maior salto médio de luminância 0-255',round(max(differences),2),'no quadro',np.argmax(differences)+1)
print('Movimento médio por segundo',np.round(np.array([np.mean(differences[j:j+30]) for j in range(0,len(differences),30)]),2))
print(len(select),'amostras')
assert index==1080
