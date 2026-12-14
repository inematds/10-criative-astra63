import bpy,os
s=bpy.context.scene
s.render.engine='CYCLES'
p=bpy.context.preferences.addons['cycles'].preferences
for t in ['CUDA']:
 try:
  p.compute_device_type=t
  p.get_devices()
  if any(d.type==t for d in p.devices):
   for d in p.devices:d.use=d.type==t
   print('GPU',[(d.name,d.type,d.use) for d in p.devices],flush=True)
   s.cycles.device='GPU'
   break
 except Exception as e:print(e)
if os.getenv('CPU'):s.cycles.device='CPU'
if __name__=='__main__':
 s.render.resolution_percentage=50;s.cycles.samples=4;s.cycles.use_denoising=False
 bpy.ops.render.render()
