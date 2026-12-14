"""Desfoque de movimento pela velocidade da projeção 3D por pixel."""
from percurso import N
from filtro import projection
import cv2
import numpy as np
from functools import lru_cache
from pathlib import Path
@lru_cache(maxsize=2)
def xy(w,h):
 v,u=np.mgrid[:h,:w].astype('f');return u,v
def motion_blur(a,i):
 h,w=a.shape[:2]
 # Exr linear com 10 camadas de cores, normal e Z. No arquivo gravado por filme.py
 # passam 8 bytes por pixel de RGBA antes do início de cada linha de Z.
 p=Path('trabalho/mov/%04d.exr'%i)
 view=np.memmap(p,mode='r',dtype='u1')
 z=np.ndarray((h,w),dtype='<f4',buffer=view,offset=view.size-h*(w*30+8)+8+w*8,strides=(w*30+8,4))
 if not np.isfinite(z).all() or z.min()<.01:raise ValueError(p)
 m=projection(i,min(N,i+1),w,h)
 x,y=xy(w,h)
 u=z*(m[0,0]*x+m[0,1]*y+m[0,2])+m[0,3]
 v=z*(m[1,0]*x+m[1,1]*y+m[1,2])+m[1,3]
 d=z*(m[2,0]*x+m[2,1]*y+m[2,2])+m[2,3]
 dx=np.clip((u/d-x)*.155,-4.5,4.5)
 dy=np.clip((v/d-y)*.155,-4.5,4.5)
 out=a.astype('float32')*2
 for amount in [-1,-2/3,-1/3,1/3,2/3,1]:
  out+=cv2.remap(a,x+amount*dx,y+amount*dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
 return np.uint8(out*.125+.5)
