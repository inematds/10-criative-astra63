"""Filtragem espaço-temporal dos passes originais do Cycles. Nenhuma imagem da referência entra neste estágio."""
import os
os.environ.setdefault("NUMBA_CACHE_DIR",os.path.abspath('trabalho/cache'))
os.environ.setdefault("NUMBA_NUM_THREADS","8")
import numpy as np
import cv2,time,sys,math
from numba import njit,prange
from percurso import pose,N
from exposicao import exr,film
from functools import lru_cache
from math import sin,cos,radians,exp
cv2.setNumThreads(3)
def camera(i,w,h):
 x,y,z,a,b,_,lens=pose(i)
 a,b=radians(a),radians(b)
 # Convenção do raster. Z positivo segue o eixo da lente.
 rot=np.array([[cos(a),sin(a)*sin(b),sin(a)*cos(b)],[-sin(a),cos(a)*sin(b),cos(a)*cos(b)],[0,-cos(b),sin(b)]])
 K=np.array([[w*lens/36,0,w/2-.5],[0,w*lens/36,h/2-w*88.5/1672-.5],[0,0,1.]])
 return np.array([x,y,z]),rot@np.linalg.inv(K)
def projection(i,j,w,h):
 a,A=camera(i,w,h);b,B=camera(j,w,h)
 return (np.linalg.inv(B)@np.column_stack((A,a-b))).astype('f')
@njit(fastmath=True,parallel=True,cache=True)
def contribute(base,next_image,mat,tw,acc):
 h,w,_=base.shape
 for y in prange(h):
  u0=mat[0,1]*y+mat[0,2];v0=mat[1,1]*y+mat[1,2];z0=mat[2,1]*y+mat[2,2]
  for x in range(w):
   z=base[y,x,3]
   zn=z*(mat[2,0]*x+z0)+mat[2,3]
   if zn<=.01 or z>50:continue
   u=(z*(mat[0,0]*x+u0)+mat[0,3])/zn
   v=(z*(mat[1,0]*x+v0)+mat[1,3])/zn
   if u<0 or u>=w-1 or v<0 or v>=h-1:continue
   a=int(u);b=int(v);fx=u-a;fy=v-b
   for r in range(4):
    xx=a+(r&1);yy=b+(r>>1)
    dz=abs(zn-next_image[yy,xx,3])/zn
    if dz>.024:continue
    diff=abs(base[y,x,4]-next_image[yy,xx,4])+abs(base[y,x,5]-next_image[yy,xx,5])+abs(base[y,x,6]-next_image[yy,xx,6])
    if diff>.47 and not (base[y,x,4]>.60 and next_image[yy,xx,4]>.60):continue
    p=tw*(fx if r&1 else 1-fx)*(fy if r>>1 else 1-fy)/(1+4800*dz*dz+15*diff*diff)
    acc[y,x,3]+=p
    for k in range(3):
     acc[y,x,k]+=next_image[yy,xx,k]*p
     acc[y,x,k+4]+=next_image[yy,xx,k+4]*p
@njit(fastmath=True,parallel=True,cache=True)
def spatial(t,feat,step):
 h,w,_=t.shape
 out=np.empty_like(t)
 for y in prange(h):
  for x in range(w):
   z=feat[y,x,3]
   p0=t[y,x,0];p1=t[y,x,1];p2=t[y,x,2]
   e0=feat[y,x,7];e1=feat[y,x,8];e2=feat[y,x,9]
   r=0.;g=0.;b=0.;total=0.
   scale=(.058+.071*(p0+p1+p2))**2
   for i in range(-2,3):
    yy=y+i*step
    if yy<0 or yy>=h:continue
    for j in range(-2,3):
     xx=x+j*step
     if xx<0 or xx>=w:continue
     d=abs(z-feat[yy,xx,3])/(.01+z)
     if d>step*.033:continue
     a0=t[yy,xx,0];a1=t[yy,xx,1];a2=t[yy,xx,2]
     color=((p0-a0)**2+(p1-a1)**2+(p2-a2)**2)/scale
     normal=((feat[yy,xx,7]-e0)**2+(feat[yy,xx,8]-e1)**2+(feat[yy,xx,9]-e2)**2)
     f=1+color*(.64 if step==1 else 2.9)+normal*6+d*d*(4300/(step*step))+.22*(i*i+j*j)
     wt=1/(f*f)
     total+=wt;b+=wt*a0;g+=wt*a1;r+=wt*a2
   out[y,x,0]=b/total;out[y,x,1]=g/total;out[y,x,2]=r/total
 return out
def load(path):
 color,albedo,z,n=exr(path)
 a=np.empty((*color.shape[:2],10),'f')
 a[:,:,:3]=np.minimum(color,14)
 a[:,:,3]=z
 a[:,:,4:7]=np.sqrt(np.maximum(.002,albedo))
 a[:,:,7:]=n
 return a
def grade(lin,mat,frame=0):
 # Exposição e dessaturação progressiva nos realces. Pequena difusão óptica.
 x=lin*np.array([.463,.464,.423],'f')
 light=cv2.transform(x,np.array([[.095,.63,.275]],'f'))
 x=x*.913+.087*light[:,:,None]
 s=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14)
 a=np.maximum(s,0)**.455
 smooth=cv2.GaussianBlur(a,(0,0),1.24)
 a+=.22*(a-smooth)
 h,w=lin.shape[:2]
 pos,A=camera(frame,w,h)
 y,x=np.ogrid[:h,:w]
 X=pos[0]+mat[:,:,3]*(A[0,0]*x+A[0,1]*y+A[0,2])
 mask=(X<-2.606).astype('f')
 if mask.max()>0:
  g=cv2.GaussianBlur(mask,(0,0),w/450)
  ext=cv2.GaussianBlur((np.maximum(a,0)**2.2)*mask[:,:,None],(0,0),w/450)
  garden=(ext/np.maximum(g[:,:,None],.001))**(1/2.2)
  garden=np.maximum(0,1.30*garden-.207)
  a+=(garden-a)*cv2.GaussianBlur(mask,(0,0),.83)[:,:,None]
 a+=.124*cv2.GaussianBlur(np.maximum(a-.74,0),(0,0),w/190)
 d=((x-w*.457)/w)**2+((y-h*.4)/w)**2
 a*=np.clip(1.015-.245*d,.81,1.02).astype('f')[:,:,None]
 return np.clip(255*a+.5,0,255).astype(np.uint8)
def denoise(x,feat,frame=0):
 # Dividir a iluminação pela cor difusa antes de filtrar preserva a textura.
 albedo=feat[:,:,4:7]
 base=(.115+.885*albedo)
 t=np.sqrt(np.maximum(x,0))/base
 a=spatial(t,feat,1)
 b=spatial(a,feat,2)
 wide=spatial(b,feat,3)
 r=.031*t+.18*a+.28*b+.509*wide
 # Conservar o microcontraste da trama.
 bump=albedo-cv2.GaussianBlur(albedo,(0,0),1.14)
 ref=np.clip(bump,-.045,.045)
 return grade((r*(base+ref*.47))**2,feat,frame)
def still(frame,dest):
 img=load(frame)
 out=denoise(img[:,:,:3],img,int(os.path.basename(frame)[:4]))
 cv2.imwrite(dest,out,[cv2.IMWRITE_PNG_COMPRESSION,3])
if __name__=='__main__':
 for file in sys.argv[1:]:
  t=time.time()
  still(file,file.replace('.exr','.png'));print(file,time.time()-t)
