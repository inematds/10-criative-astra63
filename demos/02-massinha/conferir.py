import json, cv2 as cv,numpy as np, os
cv.setNumThreads(4)
cap=cv.VideoCapture('demo.mp4')
n=0;prev=None;deltas=[];scores=[];poses=[];frames=[]
out='revisao/frames'
os.makedirs(out,exist_ok=True)
while True:
 ok,b=cap.read()
 if not ok: break
 assert b.shape==(1080,1920,3)
 sm=cv.resize(b,(320,180),interpolation=cv.INTER_AREA)
 if prev is not None:deltas.append(cv.mean(cv.absdiff(prev,sm))[:3])
 prev=sm
 if n%5 in (1,3):
  f=len(poses);poses.append(sm)
  scores.append((float(sm.mean()),float(sm.std())))
  if f in [13,16,30,32,36,37,55,59,63,68,72,77,86,101,108,114,137,150,187,191,195,198,232,254,274,299,329,358,383,398,432,443,478,510,514,517,519,521,527,530,534,537,539]:
   cv.imwrite('%s/%04d.jpg'%(out,f),b,[1,98,cv.IMWRITE_JPEG_SAMPLING_FACTOR,cv.IMWRITE_JPEG_SAMPLING_FACTOR_444])
 n+=1
cap.release()
cols=8;rows=8;w=208;h=117
for j in range(0,len(poses),cols*rows):
 sheet=np.zeros((h*rows,w*cols,3),np.uint8)
 for i,sm in enumerate(poses[j:j+cols*rows]):
  x=i%cols*w;y=i//cols*h;sheet[y:y+h,x:x+w]=cv.resize(sm,(w,h),interpolation=cv.INTER_AREA)
  cv.putText(sheet,str(i+j),(x+1,y+12),cv.FONT_HERSHEY_PLAIN,.73,(35,25,19),2,cv.LINE_AA)
  cv.putText(sheet,str(i+j),(x+1,y+12),cv.FONT_HERSHEY_PLAIN,.73,(255,255,255),1,cv.LINE_AA)
 cv.imwrite('revisao/prova%02d.jpg'%(j//(cols*rows)),sheet,[1,95])
d=np.mean(deltas,axis=1)
different=np.array([i%5 in (2,4) for i in range(n-1)])
report={'quadros':n,'poses':len(poses),'cortes_entre_poses':int(different.sum()),'menor_diferenca_poses':float(d[different].min()),'maior_diferenca_repetidas':float(d[~different].max()),'menor_luminancia_media':float(np.min(scores,axis=0)[0]),'menor_desvio_padrao':float(np.min(scores,axis=0)[1]),'maiores_mudancas_no_video_em_segundos':list(np.round(np.argsort(-d)[:20]/30,2).astype(float))}
print(json.dumps(report,indent=2))
open('revisao/prova.json','w').write(json.dumps(report,indent=2))
assert n==1350 and len(poses)==540
assert d[different].min()>d[~different].max() and min(scores)[0]>20
