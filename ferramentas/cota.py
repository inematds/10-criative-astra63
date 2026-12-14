"""Imprime o % da cota semanal do Codex já usado (conta em CODEX_HOME)."""
import glob,json,os
h=os.environ.get('CODEX_HOME',os.path.expanduser('~/.codex'))
def acha(o):
    if isinstance(o,dict):
        if o.get('rate_limits'): return o['rate_limits']
        for v in o.values():
            x=acha(v)
            if x: return x
best=('',0)
for f in sorted(glob.glob(h+'/sessions/20*/*/*/*.jsonl'),key=os.path.getmtime)[-8:]:
    for l in open(f,errors='ignore'):
        if '"rate_limits"' in l:
            try:
                o=json.loads(l); p=((acha(o) or {}).get('primary') or {}).get('used_percent')
                if p is not None and o.get('timestamp','')>best[0]: best=(o['timestamp'],p)
            except Exception: pass
print(best[1])
