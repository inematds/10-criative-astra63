import os,sys,subprocess,pathlib
frases={
 'oi':'Ei! Coral é bicho?',
 'sim':'É sim! Viu aquela boquinha? Ela é de um animal minúsculo, o pólipo.',
 'pesca':'Com os tentáculos, ele pesca bichinhos do plâncton.',
 'dentro':'E sabe quem mora dentro de muitos pólipos?',
 'algas':'Algas minúsculas! Com a luz do sol, elas fabricam açúcares e dividem uma parte com o coral.',
 'ossos':'Já os corais duros constroem um esqueleto de carbonato de cálcio.',
 'tempo':'Com o tempo, esses esqueletos vão formando o recife.',
 'abrigo':'Um esconderijo perfeito pra...',
 'eu':'Pra mim! Aqui, ó!'
}
if __name__=='__main__':
 for id, frase in frases.items():
  pasta=pathlib.Path('voz',id).resolve()
  pasta.mkdir(exist_ok=True,parents=True)
  if (pasta/'generated.wav').exists():continue
  voz='bella' if id in ['oi','eu'] else 'rachel'
  h=os.path.expanduser('~/projetos/')
  print(id,flush=True)
  with open(pasta/'run.log','w') as f:
   p=subprocess.run([h+'wifi/scripts/fila-vaga','gpu','astra10-voz','--','python3',h+'inemavox/tts_direct.py','--text',frase,'--lang','pt','--engine','chatterbox','--ref',h+'timesmkt3/media/voice-refs/'+voz+'.wav','--outdir',str(pasta)],stdout=f,stderr=subprocess.STDOUT)
  if p.returncode:print('erro em',id)
