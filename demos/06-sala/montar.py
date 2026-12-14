"""Montagem sequencial em 1920 × 1080. Comparativo, transição, travelling e aproximação."""
import cv2, subprocess, sys, os
import numpy as np
from percurso import pose
from obturador import motion_blur
cv2.setNumThreads(4)
W,H=1920,1080
START=186
DURATION=640
def blend(a,b,u):
 return cv2.addWeighted(a,1-u,b,u,0)
def ease(u):
 u=min(max(u,0),1)
 return u**3*(10-15*u+6*u*u)
def fit(a,w,h):
 return cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if w<a.shape[1] else cv2.INTER_LANCZOS4)
def textmask(txt,sz,serif=True):
 txt+=' '*10+'I'
 font='DejaVu Serif' if serif else 'DejaVu Sans'
 size=(3200,240)
 desc="color=c=black:s=3200x240:r=1,format=gray,drawtext=font='"+font+"':text='"+txt+"':fontsize="+str(2*sz)+":fontcolor=white:x=20:y=(h-text_h)/2"
 buf=subprocess.check_output(['ffmpeg','-v','error','-nostdin','-f','lavfi','-i',desc,'-frames:v','1','-c:v','rawvideo','-pix_fmt','gray','-f','rawvideo','pipe:1'])
 a=np.frombuffer(buf,'uint8').reshape(size[1],size[0])
 a=a.astype('float32');a-=a.min();a/=a.max()
 yy,xx=np.where(a>.04)
 cols=np.unique(xx);big=np.flatnonzero(np.diff(cols)>sz*2)
 if len(big):
  a[:,cols[big[-1]+1]:]=0;yy,xx=np.where(a>.04)
 a=a[yy.min():yy.max()+1,xx.min():xx.max()+1]
 return cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
def lettering(a,mask,xc,yc,rgb,opacity=1):
 h,w=mask.shape;x0=xc-w//2;y0=yc-h//2;roi=a[y0:y0+h,x0:x0+w]
 alpha=mask[:,:,None]*opacity
 roi[:]=(1-alpha)*roi+alpha*np.array(rgb[::-1])
def ivory(a,mask,x,y,u=1):
 lettering(a,mask,x,y,(252,238,216),u)
front=cv2.imread('render.png')
ref=cv2.imread('referencia.png')
end=cv2.imread('jantar.png')
side=cv2.imread('janela.png')
title=textmask('Luz de fim de tarde',66)
lab1=textmask('Referência',35)
lab2=textmask('Reconstrução 3D',35)
move=textmask('1 m em direção à janela',34)
# Fundo fosco com leve variação tonal.
y,x=np.ogrid[:H,:W]
paper=np.ones((H,W,3),'float32')*np.array([17,22,28],'f')
paper+=np.clip(1-((x-W*.52)/(W*.6))**2-((y-H*.30)/H)**2,0,1)[:,:,None]*np.array([3.9,5.7,6.3])
paper+=np.random.default_rng(9).normal(0,.44,(H,W,1))
paper=np.round(paper).astype('uint8')
g=18;w=928;h=522;x1=23;x2=x1+w+g;top=269
first=fit(ref,w,h);second=fit(front,w,h)
def card():
 a=paper.copy();ivory(a,title,960,148)
 gold=(104,150,191)
 dx=title.shape[1]//2+48
 for s in [-1,1]:cv2.line(a,(960+s*dx,149),(960+s*(dx+208),149),gold,1,cv2.LINE_AA)
 a[top:top+h,x1:x1+w]=first;a[top:top+h,x2:x2+w]=second
 for i,(xc,mask) in enumerate([(x1+w//2,lab1),(x2+w//2,lab2)]):
  ivory(a,mask,xc,872)
  cv2.line(a,(xc-27,938),(xc+27,938),gold,2,cv2.LINE_AA)
 return a
comp=card()
def opening(n):
 if n<=116:return comp
 if n>=164:return front
 u=ease((n-116)/48)
 a=blend(comp,paper,ease((n-116)/13))
 # Ampliação apenas na diagramação. O passeio começa depois da transição.
 ww=int(round(w+u*(W-w)));hh=int(round(h+u*(H-h)))
 xx=round(x2*(1-u));yy=round(top*(1-u))
 if xx>0:
  # Reduzir e deslocar o painel de referência para a esquerda sem recorte na foto principal.
  a[top:top+h,x2:x2+w]=paper[top:top+h,x2:x2+w]
  a[top:top+h,x1:x1+w]=paper[top:top+h,x1:x1+w]
  dx=round((W-w)*u)
  if dx<w+x1:
   lo=max(0,x1-dx);ln=w+min(0,x1-dx)
   a[top:top+h,lo:lo+ln]=blend(first[:,w-ln:],paper[top:top+h,lo:lo+ln],ease(u*1.48))
 a[yy:yy+hh,xx:xx+ww]=fit(front,ww,hh)
 return a
def overlay(a,n):
 u=ease((n-9)/14)*ease((134-n)/16)
 if u<=0:return a
 img=a.copy()
 hh=260;ww=1024
 m=np.clip(1-np.arange(ww)/ww,0,1)[None,:]
 k=np.linspace(0,1,hh)[:,None]
 v=(np.sin(k*np.pi*.5)**2*(.68*np.clip(m*1.6,0,1)))[:,:,None]
 img[H-hh:,:ww]=(1-v)*img[H-hh:,:ww]+v*np.array([8,13,16])
 ivory(img,move,76+move.shape[1]//2,962)
 yc=1012;x0=77;length=move.shape[1]-3
 cv2.line(img,(x0,yc),(x0+length,yc),(151,168,184),1,cv2.LINE_AA)
 p=x0+length-round(-pose(min(n,120))[0]*length)
 cv2.line(img,(p,yc),(x0+length,yc),(164,211,250),3,cv2.LINE_AA)
 cv2.circle(img,(p,yc),5,(205,238,255),-1,cv2.LINE_AA)
 return blend(a,img,u)
def video_frame(f):
 if f<=START:return opening(f)
 i=f-START
 if i>=420:return end
 a=cv2.imread('quadros/%04d.png'%i)
 if a is None:raise FileNotFoundError(i)
 # Supressão dos pixels luminosos isolados, sem difusão nas bordas finas.
 med=cv2.medianBlur(a,3);err=cv2.cvtColor(cv2.absdiff(a,med),cv2.COLOR_BGR2GRAY)
 a[err>67]=med[err>67]
 a=motion_blur(a,i)
 a=fit(a,W,H)
 if i<10:a=blend(front,a,ease(i/10))
 if i>410:a=blend(end,a,ease((420-i)/10))
 if abs(i-120)<5:a=blend(side,a,.26+.74*ease(abs(i-120)/5))
 return overlay(a,i)
def encode(path,upto):
 cmd=['ffmpeg','-hide_banner','-v','error','-nostdin','-y','-f','rawvideo','-pix_fmt','bgr24','-s:v','1920x1080','-r','30','-i','pipe:0','-i','trabalho/tarde.wav','-map','0:v','-map','1:a','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-threads','8','-preset','fast','-crf','15','-profile:v','high','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart','-shortest',path]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 try:
  for i in range(upto):
   p.stdin.write(video_frame(i).tobytes())
   if i%60==0:print('Montagem',i,flush=True)
 finally:
  p.stdin.close();status=p.wait()
 if status!=0:raise RuntimeError(status)
if __name__=='__main__':
 if len(sys.argv)>1:
  for f in map(int,sys.argv[1:]):cv2.imwrite('trabalho/layout%d.jpg'%f,fit(video_frame(f),1280,720),[cv2.IMWRITE_JPEG_QUALITY,96])
 else:encode('demo.mp4',DURATION)
