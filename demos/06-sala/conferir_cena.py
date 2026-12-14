"""Verifica o arquivo editável reaberto, em vez de conferir apenas o gerador."""
import bpy,json,os,math
from mathutils import Vector,Matrix
s=bpy.context.scene
def scene_stats():
 return {o.name:tuple(tuple(row) for row in o.matrix_world) for o in s.objects if o!=s.camera}
assert s.render.engine=='CYCLES' and s.frame_end==421
s.frame_set(1)
fixed=scene_stats();c=s.camera
xyz=c.location.copy();base=c.rotation_euler.copy();lens=c.data.lens
cam=[]
for f in range(1,422):
 s.frame_set(f)
 if f<=121:
  assert abs(c.location.y-xyz.y)+abs(c.location.z-xyz.z)<1e-5
  assert (Vector(base)-Vector(c.rotation_euler)).length<1e-5
  assert abs(lens-c.data.lens)<1.e-5
 if f==121:
  assert abs((xyz-c.location).length-1)<1e-6 and c.location.x<xyz.x
 if f in [1,121,175,239,286,350,421]:
  assert fixed==scene_stats()
  cam.append(dict(quadro=f,xyz_m=[round(v,6) for v in c.location],lente_mm=round(c.data.lens,5)))
for o in s.objects:
 if o!=c:assert not (o.animation_data and o.animation_data.action)
imgs=[i for i in bpy.data.images if i.source=='FILE']
assert all(i.packed_file for i in imgs)
report=dict(motor=s.render.engine,quadros=s.frame_end,objetos_fixos=len(fixed),materiais=len(bpy.data.materials),texturas_embutidas=len(imgs),distancia_lateral_m=round(math.dist(cam[0]['xyz_m'],cam[1]['xyz_m']),6),percurso=cam)
with open('trabalho/cena_verificada.json','w') as f:json.dump(report,f,indent=2)
print('VERIFICADO',json.dumps(report))
