"""Extrai amostras distribuídas pela navegação e confere os fluxos da entrega."""
from pathlib import Path
import json,subprocess
import numpy as np
def rodar(*args):
    return subprocess.check_output(args)
info=json.loads(rodar('ffprobe','-v','error','-show_streams','-show_format','-of','json','demo.mp4'))
video,som=info['streams']
for canal in (video,som):
    print({k:canal[k] for k in ('codec_name','width','height','pix_fmt','r_frame_rate','duration','nb_frames','sample_rate','channels','bit_rate') if k in canal})
assert (video['codec_name'],video['width'],video['height'],video['pix_fmt'],video['r_frame_rate'])==('h264',1920,1080,'yuv420p','30/1')
assert som['codec_name']=='aac' and abs(float(som['duration'])-float(video['duration']))<.06
assert 20<=float(video['duration'])<=40
frames=[1,32,60,110,159,209,237,255,269,282,300,322,387,474,501,538,564,599,625,661,728,797,841,893]
sel='+'.join('eq(n\\,%d)'%n for n in frames)
rodar('ffmpeg','-y','-v','error','-i','demo.mp4','-vf','select='+sel+',scale=800:450:flags=lanczos,tile=2x2:nb_frames=4:padding=3:color=white','-fps_mode','vfr','-threads','3','revisao/folha%02d.png')
a=np.frombuffer(rodar('ffmpeg','-v','error','-i','demo.mp4','-vn','-ac','1','-f','f32le','-'),dtype=np.float32)
print('Áudio em dBFS. Pico %.2f, RMS %.2f'%(20*np.log10(max(abs(a))),10*np.log10(np.mean(a**2))))
v=np.frombuffer(rodar('ffmpeg','-v','error','-i','demo.mp4','-an','-vf','scale=240:135:flags=area,format=gray','-f','rawvideo','-'),dtype=np.uint8).reshape((-1,135,240))
d=np.mean(abs(np.diff(v.astype(np.int16),axis=0)),axis=(1,2))
print('Quadros',len(v),' | Diferença média entre quadros sucessivos',round(np.mean(d),2),' | Repetidos consecutivos',np.sum(d==0))
for i in (7,8,9,10,11,15,16,17,18,19):
    print(i,'s | variação média %.2f'%(np.mean(d[30*i:30*(i+1)])))
assert len(v)==int(video['nb_frames'])
