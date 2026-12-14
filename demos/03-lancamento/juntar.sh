#!/bin/bash
set -eu
ffmpeg -v error -y -i viagem.mp4 -i trilha.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -ar 48000 -af volume=-1.8dB -metadata title="ASTRA 6.3 · feito com um pedido" -movflags +faststart demo.mp4
