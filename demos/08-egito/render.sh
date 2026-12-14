#!/bin/bash
set -eu
~/projetos/wifi/scripts/fila-vaga gpu astra10 -- timeout 680 blender -b aurora.blend -t 10 --python-exit-code 1 -P trabalho/render.py -- "$@"
