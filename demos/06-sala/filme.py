import os,sys,time
sys.path.insert(0,os.getcwd())
from sala import *
from percurso import pose,N
s.frame_start=1;s.frame_end=N+1
def place(i):
 shot(*pose(i))
def save():
 for i in range(N+1):
  place(i)
  for k in ['location','rotation_euler']:cam.keyframe_insert(data_path=k,frame=i+1)
  cam.data.dof.keyframe_insert(data_path='focus_distance',frame=i+1)
  cam.data.keyframe_insert(data_path='lens',frame=i+1)
 s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100
 s.cycles.samples=128
 s.frame_set(1)
 s.render.filepath='//quadros/cena_'
 bpy.ops.file.pack_all()
 bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.getenv('ARQUIVO','sala.blend')),compress=True)
if os.getenv('SAVE'):save()
if os.getenv('EXR'):
 s.view_layers[0].use_pass_z=True
 s.view_layers[0].use_pass_diffuse_color=True
 s.view_layers[0].use_pass_normal=True
 s.render.image_settings.file_format='OPEN_EXR_MULTILAYER'
 s.render.image_settings.color_depth='16'
 s.render.image_settings.exr_codec='NONE'
 s.render.image_settings.color_mode='RGBA'
amostras=int(os.getenv('AMOSTRAS',16))
w=int(os.getenv('LARG',960))
target=os.getenv('PASTA','trabalho')
if os.getenv('INDICES'):
 frames=list(map(int,os.getenv('INDICES').split(',')))
else:frames=range(int(os.getenv('INICIO',0)),int(os.getenv('FIM',N))+1)
start=time.monotonic()
for i in frames:
 dest=f'{target}/{i:04}'
 arq=dest+('.exr' if os.getenv('EXR') else '.png')
 if os.getenv('CONTINUAR') and os.path.exists(arq) and os.stat(arq).st_size>(w*round(w*9/16)*30 if os.getenv('EXR') else 0):continue
 if time.monotonic()-start>643:break
 s.frame_set(i+1)
 place(i)
 s.cycles.seed=i*17+123
 ts=time.monotonic()
 render(dest,w,amostras)
 print('QUADRO',i,round(time.monotonic()-ts,3),'s',flush=True)
