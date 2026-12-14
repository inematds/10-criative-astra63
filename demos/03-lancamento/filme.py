"""Uma frase vira um universo | render contínuo a 30 quadros/s."""
import os, time, argparse, subprocess
import gl
import letras
from pathlib import Path
import numpy as np
from PIL import Image
def get(name):return Path(name+'.glsl').read_text()
def tex(arr): return gl.Texture(arr.shape[1],arr.shape[0],arr)
def setup(width,hi):
 global scene,final,base,blurs,renderBase,post,down,common,params
 gl.begin()
 np.random.seed(178)
 r=np.random.randint(0,256,(1024,1024,4),np.uint8)
 r[:,:,1]=np.roll(r[:,:,0],(-17,-37),axis=(0,1))
 params={'rnd':tex(r),'intro':tex(letras.opening()),'title':tex(letras.end())}
 h=width*9//16
 scene=gl.Texture(round(width*hi),round(h*hi))
 final=gl.Texture(width,h,byte=True)
 blurs=[gl.Texture(max(3,width//(2**j)),max(2,h//(2**j))) for j in range(1,8)]
 common=get('common')+get('sistema')+get('galaxia')
 renderBase=gl.Program(common,get('bruma')+get('orbe')+get('world'))
 post=gl.Program(common,get('post'))
 down=gl.Program(common,'''
 in vec2 st;
 out vec4 frag;
 uniform sampler2D src;
 void main(){
 vec2 h=.49/res;
 vec3 c=texture(src,st).rgb*4.;
 c+=(texture(src,st+vec2(h.x,0.)).rgb+texture(src,st-vec2(h.x,0.)).rgb+texture(src,st+vec2(0.,h.y)).rgb+texture(src,st-vec2(0.,h.y)).rgb)*2.;
 c+=texture(src,st+h).rgb+texture(src,st-h).rgb+texture(src,st+vec2(h.x,-h.y)).rgb+texture(src,st+vec2(-h.x,h.y)).rgb;
 frag=vec4(max(vec3(0.),c/16.-.014),1.);
 }''')
 global arraia,poeira
 arr=common+get('voo')
 arraia=gl.Program(arr,get('arraia.frag'),get('arraia.vert'))
 poeira=gl.Program(arr,get('particle'),get('poeira.vert'))
 global ring
 ring=gl.Program(common,get('anel.frag'),get('anel.vert'))
 global estrelas
 estrelas=gl.Program(common,get('particle'),get('estrela.vert'))
 global letraspo,centelhas
 letraspo=gl.Program(common,get('particle'),get('letras.vert'))
 centelhas=gl.Program(common,get('particle'),get('centelhas.vert'))
 global plancton
 plancton=gl.Program(common,get('particle'),get('plancton.vert'))
 global acum,expose
 acum=gl.Texture(width,h)
 expose=gl.Program(common,'''
 in vec2 st;
 out vec4 frag;
 uniform sampler2D src;
 uniform float weight;
 void main(){frag=texture(src,st)*weight;}
 ''')

def sample(t):
 params['t']=t
 k=25 if t>=3.14 else min(24,int(np.ceil(max(0,t-.37)*8.47)))
 cx,cy=letras.cursors[k]
 renderBase.draw(scene,caret=cx,cy=cy,**params)
 if 14.1<t<28.4: ring.draw(scene,'over',n=227000,points=True,**params)
 if 5.4<t<12.62: plancton.draw(scene,'add',n=5100,points=True,**params)
 if 5.<t<19.5:
  poeira.draw(scene,'add',n=40000,points=True,**params)
  if t<17.75: arraia.draw(scene,'over',n=11*(152*84*6+7*128*6),**params)
 if 23.5<t<31.84: estrelas.draw(scene,'add',n=323000,points=True,**params)
 if 3.56<t<5.36: letraspo.draw(scene,'add',n=1920*1080,points=True,**params)
 if 23.7<t<31.47: centelhas.draw(scene,'add',n=1970,points=True,**params)
def frame(t,temporal=1):
 if temporal>1:
  # Integra a exposição antes de calcular o brilho e a resposta tonal.
  ns=(temporal*3 if 17.8<t<21.35 else temporal) if 3.61<t<30.64 else 1
  for j in range(ns):
   sample(t+((j+.5)/ns-.5)*.445/30)
   expose.draw(acum,'add' if j else 'off',weight=1./ns,src=scene)
  src=acum
  params['t']=t
 else:
  sample(t)
  src=scene
 prev=src
 bloom={}
 for i,b in enumerate(blurs):
  down.draw(b,src=prev)
  prev=b
  bloom['b'+str(i)]=b
 post.draw(final,**params,src=src,**bloom)
 a=final.read()
 if gl.GetError(): raise RuntimeError('GL error')
 return a
def main():
 p=argparse.ArgumentParser()
 p.add_argument('--width',type=int,default=960)
 p.add_argument('--temporal',type=int,default=1)
 p.add_argument('--ss',type=float,default=1)
 p.add_argument('--test',type=float,nargs='+')
 p.add_argument('--start',type=int,default=0)
 p.add_argument('--end',type=int,default=1080)
 p.add_argument('--out',default='viagem.mp4')
 a=p.parse_args()
 if not a.test: a.width=1920
 setup(a.width,a.ss)
 start=time.time()
 if a.test:
  Path('estudos').mkdir(exist_ok=True)
  for t in a.test:
   im=frame(t,a.temporal)
   Image.fromarray(im[:,:,:3]).save('estudos/%05.2f.jpg'%t,quality=95)
   print(t,round(time.time()-start,3),flush=True)
 else:
  cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-video_size','1920x1080','-r','30','-i','-','-c:v','libx264','-crf','16.5','-threads','10','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-movflags','+faststart',a.out]
  pipe=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  try:
   for i in range(a.start,a.end):
    im=frame(i/30.,a.temporal)
    pipe.stdin.write(im.data)
    if i%60==0: print(i,round(time.time()-start,2),'s',flush=True)
  finally:
   pipe.stdin.close()
   if pipe.wait()!=0: raise RuntimeError('encoder')
if __name__=='__main__': main()
