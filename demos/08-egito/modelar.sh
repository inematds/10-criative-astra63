#!/bin/bash
set -eu
~/projetos/wifi/scripts/fila-vaga gpu astra10 -- timeout 600 blender -b --factory-startup --python-exit-code 1 -P trabalho/construir.py -P trabalho/gravar.py
