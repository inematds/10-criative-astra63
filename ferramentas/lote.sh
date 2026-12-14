#!/usr/bin/env bash
# lote.sh — roda as demos que faltam, 2 por vez; para em 85% da cota semanal
R="$(cd "$(dirname "$0")/.." && pwd)"; export R
. ~/.config/inema/codex-conta.env; export CODEX_HOME
um(){ n=$1; e=$2; [ -f "$R/demos/$n/demo.mp4" ] && exit 0
  c=$(python3 "$R/ferramentas/cota.py"); awk "BEGIN{exit !($c>=85)}" && { echo "PAROU $n: cota $c%"; exit 0; }
  echo "$(date +%T) inicio $n (cota $c%)"; "$R/ferramentas/roda.sh" "$n" "$e"; echo "$(date +%T) fim $n (cota $(python3 "$R/ferramentas/cota.py")%)"; }
export -f um
printf '%s\n' "05-site high" "09-pixel xhigh" "04-comedia high" "01-corrida xhigh" "10-casa xhigh" "03-lancamento xhigh" "06-sala xhigh" "02-massinha xhigh" "08-egito xhigh" | xargs -P2 -L1 bash -c 'um "$0" "$1"'
echo LOTE-FIM
