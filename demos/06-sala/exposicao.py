"""Leitura dos passes sem compressão, mapeamento tonal e redução de ruído."""
import os, struct, numpy as np, cv2, sys
from functools import lru_cache
cv2.setNumThreads(3)
def exr(path,debug=False):
 with open(path,'rb') as file:
  hdr=file.read(100000)
  i=8
  def token():
   nonlocal i
   j=hdr.index(0,i);b=hdr[i:j];i=j+1;return b
  while True:
   name=token()
   if not name:break
   typ=token()
   ln=struct.unpack_from('<i',hdr,i)[0];i+=4
   if name==b'channels':
    channels=[]
    while True:
     channel=token()
     if not channel:break
     t=struct.unpack_from('<i',hdr,i)[0];i+=16
     channels.append((channel.decode().split('.',1)[-1],['<u4','<f2','<f4'][t]))
   else:
    if name==b'dataWindow':
     x,y,w,h=struct.unpack_from('<iiii',hdr,i);w+=1;h+=1
    if name==b'compression':assert hdr[i]==0
    i+=ln
  if debug:print(path,w,h,channels)
  file.seek(i+h*8)
  data=np.fromfile(file,dtype=np.dtype([('row','i4'),('count','i4')]+[(c,t,(w,)) for c,t in channels]),count=h)
  assert len(data)==h
  if data['row'][0]!=0 or not np.all(np.diff(data['row'])==1):data=data[np.argsort(data['row'])]
  def color(name,order='BGR'):return np.stack([data[name+'.'+q] for q in order],axis=-1,dtype=np.float32)
  return color('Combined'),color('DiffCol'),data['Depth.Z'].astype(np.float32),color('Normal','XYZ')
def film(a):
 # curva de ombro suave no espaço linear
 x=np.maximum(a,0)*.46
 b=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14)
 return np.minimum(255,255*b**.45454).astype('uint8')
def soften(a,col,depth,norm):
 c=np.sqrt(np.maximum(.015,col))
 base=np.sqrt(np.minimum(a,25))/(c+.105)
 m=cv2.medianBlur(base,3)
 v=cv2.bilateralFilter(m,9,.29,2.6)
 return ((.14*base+.26*m+.60*v)*(c+.105))**2
if __name__=='__main__':
 for img in sys.argv[1:]:
  v=exr(img,True)
  print(np.percentile(v[0],[5,50,95],axis=(0,1)),np.percentile(v[2],[5,50,95]))
  for suf,im in [('cor',film(soften(*v))),('mat',255*np.clip(v[1],0,1)**.4545),('z',np.clip(v[2]*20,0,255))]:
   cv2.imwrite(img[:-4]+suf+'.jpg',im.astype('uint8'),[cv2.IMWRITE_JPEG_QUALITY,96])
