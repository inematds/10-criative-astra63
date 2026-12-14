#!/bin/bash
# Executar a partir da pasta que contém sala.py.
set -euo pipefail
mkdir -p materiais trabalho/{finais,mov} quadros
export PYTHONDONTWRITEBYTECODE=1
case "${1:-tudo}" in
  validar)
    bash fila.sh blender -b sala.blend --python-exit-code 1 -P conferir_cena.py
    python3 avaliar.py
    ;;
  fotos|tudo)
    python3 texturas.py
    SAVE=1 EXR=1 PASTA=trabalho/finais LARG=1920 INDICES=0,120,420 AMOSTRAS=168 LOG=fotos bash cenas.sh
    python3 filtro.py trabalho/finais/{0000,0120,0420}.exr
    cp trabalho/finais/0000.png render.png
    cp trabalho/finais/0120.png janela.png
    cp trabalho/finais/0420.png jantar.png
    if [[ "${1:-tudo}" == fotos ]]; then exit 0; fi
    ;;
  passeio|montar) ;;
  *) echo "Use bash refazer.sh [tudo|fotos|passeio|montar|validar]"; exit 2;;
esac
if [[ "${1:-tudo}" == validar ]]; then exit 0; fi
if [[ "${1:-tudo}" != montar ]]; then
  bash gerar.sh
  for trecho in 0 140 280; do
    fim=$((trecho+139))
    if ((trecho==280));then fim=420;fi
    A="$trecho" B="$fim" python3 animar.py
  done
fi
python3 som.py
bash fila.sh python3 montar.py
python3 avaliar.py
