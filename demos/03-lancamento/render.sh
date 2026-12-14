#!/bin/bash
set -eu
export TMPDIR="$PWD"
export __GL_SHADER_DISK_CACHE=0
~/projetos/wifi/scripts/fila-vaga gpu astra10 -- timeout --signal=INT --kill-after=4 704 python3 filme.py "$@"
