set -eu
python3 trilha.py demo
ffmpeg -loglevel error -y -i testes/partida.mp4 -i testes/mixagem.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 224k -movflags +faststart demo.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,pix_fmt,r_frame_rate,duration,nb_frames,sample_rate,channels:format=duration,size -of json demo.mp4
ffmpeg -hide_banner -nostats -i demo.mp4 -map 0:a -af volumedetect -f null - 2>&1 | grep -E 'mean_volume|max_volume'
ffmpeg -v error -y -i demo.mp4 -vf "select='not(mod(n,20))',scale=480:270,tile=3x4:padding=2" -fps_mode vfr -q:v 2 testes/revisao%02d.jpg
