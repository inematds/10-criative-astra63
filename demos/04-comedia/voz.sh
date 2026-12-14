#!/bin/bash
set -eu
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
while IFS='|' read -r id fala; do
  if test -s "vozes/$id/generated.wav"; then continue; fi
  ref=rachel
  if [[ $id == v* ]]; then ref=bella; fi
  echo "$id"
  ~/projetos/wifi/scripts/fila-vaga gpu astra10-voz -- python3 ~/projetos/inemavox/tts_direct.py --text "$fala" --lang pt --engine chatterbox --ref ~/projetos/timesmkt3/media/voice-refs/$ref.wav --outdir "$PWD/vozes/$id" < /dev/null > "vozes/$id.log" 2>&1 || tail -c 900 "vozes/$id.log"
done < <(cat falas.txt extensao.txt)
