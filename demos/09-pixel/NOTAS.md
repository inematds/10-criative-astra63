# 10× mais rápido?

Abra `demo.mp4` em um reprodutor de vídeo. A capa `capa.jpg` vem do quadro 67, aos 2,23 s. Para acompanhar a fala por escrito, carregue `legendas.srt` como legenda externa.

## O que acontece

Uma passageira com pressa aperta dez vezes o botão de fechar a porta. O primeiro clique acontece aos 4,20 s. A ação congela e a câmera entra na placa. Aos 6,90 s, o campo **Pedido de fechar** muda de **Não** para **Sim**. O segundo toque chega aos 9,30 s. A contagem continua até dez, com o mesmo pedido na tela.

O corte para a correia separa o tempo de espera da velocidade da porta. A cena volta à entrada da cabine para revelar o que manteve a porta aberta. A pista já aparece no primeiro plano.

## Como foi feito

Desenhei a cabine, a cidade, a passageira, o cachorro, os botões, a placa e as letras em uma grade de 384 × 216. A ampliação inteira de 5× preserva a borda de cada pixel. A animação combina poses, expressões, deslocamentos de câmera, luzes e movimentos das peças.

A narração em português do Brasil foi gerada localmente com a referência de voz indicada. A trilha, os dez cliques, os pulsos da placa, o relógio, as rodas da mala, a porta e a campainha foram sintetizados em Python. Os arquivos de voz em `voz/` permitem refazer a montagem sem gerar a fala de novo.

## Como reproduzir

Use a pasta deste arquivo como diretório de trabalho. O código requer Python 3 com Pillow, NumPy e SciPy, além de FFmpeg e ffprobe. A renderização usa a fila indicada para este ambiente.

1. Para refazer a trilha e misturar a voz, rode `python3 som.py`. O resultado é `mix.wav`.
2. Para renderizar os 1.350 quadros e juntar o som, rode `~/projetos/wifi/scripts/fila-vaga gpu astra10 -- timeout 710s python3 filme.py`.
3. Para extrair os quadros de inspeção e conferir os formatos, rode `python3 verificar.py`. As cinco folhas ficam em `provas/quadros-*.png`.
4. Para extrair a capa, rode `ffmpeg -loglevel error -ss 2.233333 -i demo.mp4 -frames:v 1 -q:v 1 -pix_fmt yuvj444p -y capa.jpg`.

Para inspecionar cenas sem renderizar o vídeo inteiro, use `python3 filme.py 4.50 6.80 7.10 9.30`. O roteiro está em `falas.py`. Se precisar gerar todas as falas de novo, `python3 falas.py 1 2 3 4 5 6 7 8 9` usa a fila de voz. Uma nova geração pode mudar a duração das frases e exigir novos cortes em `som.py`.

## Verificação e limites

- O ffprobe confirmou 45,000 s nas duas faixas, imagem 1920 × 1080 a 30 fps, H.264 yuv420p e áudio AAC estéreo a 48 kHz. A medição do MP4 deu −14,1 LUFS integrados e pico real de −2,4 dBTP.
- Inspecionei 56 quadros extraídos da versão final. Corrigi a sobreposição do cachecol no rosto do cachorro, o enquadramento da legenda de velocidade e a saída do título. A comparação dos 1.350 quadros encontrou uma pausa entre 4,33 s e 5,10 s, intencional no primeiro toque.
- O visor do controlador, as cores dos feixes e o relógio são recursos didáticos. A lógica mostrada é um exemplo. A configuração do botão, os tempos e os sensores variam entre elevadores.
- O movimento usa poses discretas e a voz é de narração, sem sincronização labial. Algumas gravações tinham sons extras depois da fala. Cortei essas sobras com base na forma de onda e no espectrograma. Verifiquei os níveis e os tempos, mas não consegui ouvir a mixagem para avaliar cada pronúncia. A legenda segue o roteiro e os tempos de montagem.
