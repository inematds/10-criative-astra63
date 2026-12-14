#!/bin/bash
set -euo pipefail
python3 som.py
~/projetos/wifi/scripts/fila-vaga gpu astra10 -- timeout 700 bash -o pipefail -c '
python3 filme.py video | ffmpeg -y -v error -stats_period 8 -stats -f rawvideo -pixel_format bgra -s 1920x1080 -framerate 30 -i - -i mix.wav -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1 -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset veryfast -threads 7 -crf 15 -tune animation -c:a aac -b:a 224k -ar 48000 -movflags +faststart -metadata title="De brinde" -t 45 demo.mp4'
