#!/bin/bash
set -euo pipefail
# A duração de cada invocação é limitada pelo render.sh.
mkdir -p partes
for inicio in 0 210 420 630; do
  bash render.sh --inicio "$inicio" --fim "$((inicio+210))" --largura 2560 --nevoa 80 --amostras 4 --obturador 0.42 --saida partes
done
bash montagem.sh
