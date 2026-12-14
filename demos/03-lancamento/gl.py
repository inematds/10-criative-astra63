"""Contexto gráfico do renderizador, via ctypes do Python."""
import ctypes as c
from ctypes import c_int as I,c_void_p as P,c_uint as U,c_float as F,c_char_p as S, byref
egl=c.CDLL("libEGL.so.1")
def ef(name,rt,*types):
 f=getattr(egl,'egl'+name); f.argtypes=types; f.restype=rt; return f
addr=ef("GetProcAddress",P,S)
def ext(name,rt,*types):
 return c.CFUNCTYPE(rt,*types)(addr(name.encode()))
dev=(P*16)(); n=I()
def init():
 ext('eglQueryDevicesEXT',U,I,P,P)(16,dev,byref(n))
 for i in range(n.value):
  d=ext('eglGetPlatformDisplayEXT',P,U,P,P)(0x313F,dev[i],None)
  if not d or not ef('Initialize',U,P,P,P)(d,None,None): continue
  ef('BindAPI',U,U)(0x30A2)
  cfg=P(); nc=I()
  if not ef('ChooseConfig',U,P,P,P,I,P)(d,(I*5)(0x3040,8,0x3033,1,0x3038),byref(cfg),1,byref(nc)) or not nc.value: continue
  ctx=ef('CreateContext',P,P,P,P,P)(d,cfg,None,(I*5)(0x3098,4,0x30fb,5,0x3038))
  if not ctx or not ef('MakeCurrent',U,P,P,P,P)(d,None,None,ctx): continue
  model=ext('glGetString',S,U)(0x1f01)
  print(i,model,ext('glGetString',S,U)(0x1f02),flush=True)
  if b'llvmpipe' not in model or i==n.value-1: return d,ctx
 raise RuntimeError('EGL offline')
if __name__=='__main__': init()
import numpy as np

def begin():
 global context
 context=init()
 for name,result,args in (
 ('CreateShader',U,[U]),('ShaderSource',None,[U,I,P,P]), ('CompileShader',None,[U]), ('GetShaderiv',None,[U,U,P]),('GetShaderInfoLog',None,[U,I,P,P]),('CreateProgram',U,[]),('AttachShader',None,[U,U]),('LinkProgram',None,[U]),('GetProgramiv',None,[U,U,P]), ('GetProgramInfoLog',None,[U,I,P,P]),('UseProgram',None,[U]),('GetUniformLocation',I,[U,S]),('Uniform1f',None,[I,F]),('Uniform2f',None,[I,F,F]),('Uniform1i',None,[I,I]),
 ('GenTextures',None,[I,P]),('BindTexture',None,[U,U]),('ActiveTexture',None,[U]),('TexImage2D',None,[U,I,I,I,I,I,U,U,P]),('TexParameteri',None,[U,U,I]),('GenFramebuffers',None,[I,P]),('BindFramebuffer',None,[U,U]),('FramebufferTexture2D',None,[U,U,U,U,I]),('Viewport',None,[I,I,I,I]), ('GenVertexArrays',None,[I,P]), ('BindVertexArray',None,[U]), ('ClearColor',None,[F]*4),('Clear',None,[U]),('DrawArrays',None,[U,I,I]),('Enable',None,[U]),('Disable',None,[U]),('BlendFunc',None,[U,U]),('BlendFuncSeparate',None,[U,U,U,U]),('ReadPixels',None,[I,I,I,I,U,U,P]),('Finish',None,[]),('GetError',U,[])):
  globals()[name]=ext('gl'+name,result,*args)
 v=U(); GenVertexArrays(1,byref(v)); BindVertexArray(v)
 Enable(0x8642)
TEX=3553
BLEND=3042
def blend(mode):
 if mode=='off': Disable(BLEND)
 else:
  Enable(BLEND)
  if mode=='add': BlendFunc(1,1)
  elif mode=='over': BlendFunc(1,771)
  else: BlendFunc(770,771)
class Texture:
 def __init__(self,w,h,arr=None,byte=False):
  self.w=w; self.h=h
  tx=U(); GenTextures(1,byref(tx));self.id=tx.value
  BindTexture(TEX,self.id)
  for p in [10240,10241]: TexParameteri(TEX,p,9729)
  for p in [10242,10243]: TexParameteri(TEX,p,10497 if arr is not None else 33071)
  if arr is not None:
   im=np.ascontiguousarray(arr,np.uint8)
   TexImage2D(TEX,0,32856,w,h,0,6408,5121,im.ctypes.data)
  else:
   TexImage2D(TEX,0,32856 if byte else 34842,w,h,0,6408,5121,None)
   fb=U(); GenFramebuffers(1,byref(fb));self.fb=fb.value
   BindFramebuffer(36160,self.fb);FramebufferTexture2D(36160,36064,TEX,self.id,0)
 def target(self):
  BindFramebuffer(36160,self.fb);Viewport(0,0,self.w,self.h)
 def read(self):
  self.target()
  a=np.empty((self.h,self.w,4),np.uint8)
  ReadPixels(0,0,self.w,self.h,6408,5121,a.ctypes.data)
  return a[::-1].copy()
quad='''
out vec2 st;
void main(){
 st=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
 gl_Position=vec4(st*2.-1.,0.,1.);
}
'''
class Program:
 def __init__(self,common,fragment,vertex=quad):
  self.id=CreateProgram();self.loc={}
  for k,body in [(35633,vertex),(35632,fragment)]:
   shader=CreateShader(k)
   string=S(('#version 450 core\n'+common+'\n'+body).encode())
   ShaderSource(shader,1,byref(string),None);CompileShader(shader)
   check=I()
   GetShaderiv(shader,35713,byref(check))
   if not check.value:
    b=c.create_string_buffer(8192);GetShaderInfoLog(shader,8192,None,b);raise RuntimeError(b.value.decode())
   AttachShader(self.id,shader)
  LinkProgram(self.id); check=I();GetProgramiv(self.id,35714,byref(check))
  if not check.value:
   b=c.create_string_buffer(8192);GetProgramInfoLog(self.id,8192,None,b); raise RuntimeError(b.value.decode())
 def draw(self,dest,mode='off',n=3,points=False,**params):
  dest.target();blend(mode);UseProgram(self.id)
  unit=0
  for k,x in dict(res=(dest.w,dest.h),**params).items():
   if k not in self.loc:self.loc[k]=GetUniformLocation(self.id,k.encode())
   loc=self.loc[k]
   if loc<0:continue
   if isinstance(x,Texture):
    ActiveTexture(33984+unit);BindTexture(TEX,x.id); Uniform1i(loc,unit); unit+=1
   elif isinstance(x,tuple): Uniform2f(loc,*x)
   else: Uniform1f(loc,x)
  DrawArrays(0 if points else 4,0,n)
