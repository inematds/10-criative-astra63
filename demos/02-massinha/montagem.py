import bpy, os
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
bpy.context.preferences.filepaths.save_version=0
s.name='Pingo e a vida secreta dos recifes de coral'
s.render.resolution_percentage=100;s.render.resolution_x=1920;s.render.resolution_y=1080
s.render.fps=12;s.render.fps_base=1
s.frame_start=1;s.frame_end=540
s.view_settings.view_transform='Standard'
editor=s.sequence_editor_create()
seq=editor.sequences.new_image('Recife • 540 poses',os.path.abspath('quadros/0000.jpg'),channel=2,frame_start=1)
for i in range(1,540):seq.elements.append('%04d.jpg'%i)
seq.frame_final_duration=540
sound=editor.sequences.new_sound('Música, efeitos e vozes',os.path.abspath('voz/mix.wav'),channel=1,frame_start=1)
sound.volume=.89
for f,tag in [(0,'A pergunta'),(44,'A captura'),(61,'A resposta'),(126,'A perseguição'),(210,'A viagem para dentro'),(257,'Açúcares'),(322,'Esqueleto'),(406,'Recife'),(470,'Esconderijo'),(515,'Pra mim!')]:
 s.timeline_markers.new(tag,frame=f+1)
s.render.image_settings.file_format='FFMPEG'
s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.ffmpeg.audio_codec='AAC'
s.render.filepath='//revisao/montagem12.mp4'
s.frame_set(60)
for screen in [bpy.context.screen]:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   a.type='SEQUENCE_EDITOR'
   if a.spaces.active.type=='SEQUENCE_EDITOR':a.spaces.active.view_type='SEQUENCER_PREVIEW'
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('filme.blend'),relative_remap=True,compress=True)
bpy.ops.file.make_paths_relative()
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('filme.blend'),compress=True)
print(seq.directory,len(seq.elements),sound.sound.filepath,seq.frame_final_duration)
