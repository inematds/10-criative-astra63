#!/bin/bash
set -euo pipefail
printf "file 'parte_%04d.mp4'\n" 0 210 420 630 > partes/ordem.txt
ffmpeg -v error -y -f concat -safe 0 -i partes/ordem.txt -i trilha.wav -map 0:v:0 -map 1:a:0 -c:v copy -af "volume='0.745-0.105*exp(-pow((t-13.7)/2.7,2))-0.28*exp(-pow((t-23.05)/1.51,2))+0.06*exp(-pow((t-17.1)/1.62,2))':eval=frame" -c:a aac -b:a 256k -ar 48000 -movflags +faststart -metadata title="A Casa da Aurora" demo.mp4
ffmpeg -loglevel error -y -i demo.mp4 -vf "select='eq(n,93)',scale=1920:1080:in_color_matrix=bt709:out_color_matrix=bt601:out_range=full" -frames:v 1 -q:v 1 capa.jpg
