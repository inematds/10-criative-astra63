"""Soma as medida.json e grava medidas.json (fonte única dos números do kit)."""
import json,glob,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F={f['id']:f for f in json.load(open(R+'/prompts/ficha.json'))}
L=[]
for p in sorted(glob.glob(R+'/demos/*/medida.json')):
    m=json.load(open(p)); d=os.path.dirname(p)
    L.append(dict(id=m['demo'],titulo=F[m['demo']]['titulo'],esforco=m['esforco'],minutos=m['minutos'],video_s=round(float(m['video_s']),1),joga=os.path.exists(d+'/index.html')))
V=json.load(open(R+'/medidas.json')) if os.path.exists(R+'/medidas.json') else {}
T=dict(data='2026-12-13',modelo='gpt-6.3-astra',tentativas_por_demo=1,total_min=round(sum(x['minutos'] for x in L),1),cota_semanal_antes=36,cota_semanal_depois=45,demos=L,teste_interativos=V.get('teste_interativos'))
json.dump(T,open(R+'/medidas.json','w'),ensure_ascii=False,indent=1)
for x in L: print(x)
print(T['total_min'],len(L))
