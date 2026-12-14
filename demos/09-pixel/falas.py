from pathlib import Path
import subprocess, sys
FALAS = [
"Se eu apertar dez vezes, a porta fecha dez vezes mais rápido? Olha só.",
"Congela! No primeiro toque, o controlador já registrou um pedido pra fechar.",
"Segundo toque? Mesmo pedido. Décimo? Parabéns! Você malhou o dedo.",
"Em muitos elevadores, a porta precisa ficar aberta por um tempo mínimo.",
"Depois disso, um toque pode encurtar a espera. Mas não aumenta a velocidade da porta.",
"Tá, mas por que essa aqui continua aberta? Volta um pouquinho.",
"Viu? Tem uma cortina de luz invisível na entrada.",
"Se alguma coisa interrompe os feixes, o sistema pode impedir o fechamento.",
"E quem tava segurando o elevador? A minha mala!"
]
if __name__=='__main__':
 for number in sys.argv[1:] or range(2,10):
  i=int(number)
  path=Path(f'voz/{i:02}').resolve()
  path.mkdir(parents=True,exist_ok=True)
  print(i,FALAS[i-1],flush=True)
  with (path/'processo.log').open('w') as f:
   p=subprocess.run([Path.home()/'projetos/wifi/scripts/fila-vaga','gpu','astra10-voz','--','python3',Path.home()/'projetos/inemavox/tts_direct.py','--text',FALAS[i-1],'--lang','pt','--engine','chatterbox','--ref',Path.home()/'projetos/timesmkt3/media/voice-refs/rachel.wav','--outdir',path],stdout=f,stderr=subprocess.STDOUT)
   print(p.returncode,flush=True)
