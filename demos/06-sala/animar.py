"""Acumula iluminação em pixels das mesmas superfícies 3D nos quadros próximos."""
import os,time,sys
from filtro import *
window=int(os.getenv('JANELA','11'))
@lru_cache(2*window+2)
def frame(i):
 return load(f'trabalho/mov/{i:04}.exr')
def process(i):
 image=frame(i)
 h,w=image.shape[:2]
 acc=np.empty((h,w,7),'f')
 acc[:,:,:3]=image[:,:,:3]*1.3
 acc[:,:,3]=1.3
 acc[:,:,4:7]=image[:,:,4:7]*1.3
 for j in range(max(i-window,0),min(i+window,N)+1):
  if i==j:continue
  contribute(image,frame(j),projection(i,j,w,h),math.exp(-.82*((j-i)/window)**2),acc)
 # Maior confiança no pixel central ao redor das oclusões.
 a=acc[:,:,:3]/acc[:,:,3:4]
 avg=acc[:,:,4:7]/acc[:,:,3:4]
 clean=image.copy()
 # Mescla parcial do albedo para conter a cintilação dos materiais translúcidos.
 clean[:,:,4:7]=image[:,:,4:7]*.38+avg*.62
 out=denoise(a,clean,i)
 return out
if __name__=='__main__':
 ini=int(os.getenv('A','0'));fim=int(os.getenv('B',str(N)))
 t0=time.time()
 for i in range(ini,fim+1):
  dest=f'quadros/{i:04}.png'
  if os.path.exists(dest) and not os.getenv('REFACAO'):continue
  path=f'trabalho/mov/{min(N,i+window):04}.exr'
  while not os.path.exists(path) or os.path.getsize(path)<os.path.getsize('trabalho/mov/0000.exr')-32:
   if time.time()-t0>=645:sys.exit(0)
   time.sleep(1)
  t=time.time()
  out=process(i)
  cv2.imwrite(dest,out,[cv2.IMWRITE_PNG_COMPRESSION,1])
  print('Filtrado',i,round(time.time()-t,3),flush=True)
  if time.time()-t0>=645:break
