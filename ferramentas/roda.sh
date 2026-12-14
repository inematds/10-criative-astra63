#!/usr/bin/env bash
# roda.sh <NN-nome> [esforco] — roda um prompt no GPT-6.3 Astra pelo Codex (assinatura)
set -uo pipefail
R="$(cd "$(dirname "$0")/.." && pwd)"; N=$1; E=${2:-xhigh}; D="$R/demos/$N"; mkdir -p "$D"
. ~/.config/inema/codex-conta.env; export CODEX_HOME; unset OPENAI_API_KEY ANTHROPIC_API_KEY OPENROUTER_API_KEY
P="$(cat "$R/prompts/$N.txt")

$(cat "$R/ferramentas/regras.txt")"
I=$(date +%s)
systemd-run --user --scope -q -p MemoryMax=28G -p MemorySwapMax=0 timeout 10800 \
  codex exec --json --skip-git-repo-check \
  -m gpt-6.3-astra -c model_reasoning_effort="\"$E\"" -C "$D" "$P" < /dev/null > "$D/log.jsonl" 2> "$D/erro.log"
S=$?; F=$(date +%s)
python3 - "$D" "$N" "$E" "$S" "$((F-I))" <<'PY'
import sys,json,os,subprocess
d,n,e,s,t=sys.argv[1:]; tok={}
for l in open(f'{d}/log.jsonl'):
    try: o=json.loads(l)
    except: continue
    if o.get('type')=='turn.completed': tok=o.get('usage',{})
v=f'{d}/demo.mp4'; dur=None
if os.path.exists(v):
    dur=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout.strip()
json.dump({'demo':n,'modelo':'gpt-6.3-astra','esforco':e,'saida':int(s),'minutos':round(int(t)/60,1),'tokens':tok,'video_s':dur},open(f'{d}/medida.json','w'),indent=1)
print(open(f'{d}/medida.json').read())
PY
