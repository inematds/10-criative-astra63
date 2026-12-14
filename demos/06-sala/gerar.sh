#!/bin/bash
set -eu
mkdir -p trabalho/mov trabalho/finais quadros
export EXR=1 CONTINUAR=1
export LARG=${LARG:-1440} AMOSTRAS=${AMOSTRAS:-9} PASTA=trabalho/mov
for inicio in 0 140 280; do
 final=$((inicio+139))
 if ((inicio==280));then final=420;fi
 if ! python3 - "$inicio" "$final" "$PASTA" <<'PYTHON'
import sys, pathlib
a,b,c=sys.argv[1:]
for i in range(int(a),int(b)+1):
 p=pathlib.Path(c)/f'{i:04}.exr'
 if not p.is_file() or p.stat().st_size<34995000:sys.exit(1)
PYTHON
 then
   echo "Lote $inicio–$final"
   LOG=lote$inicio INICIO=$inicio FIM=$final bash cenas.sh
 fi
done
