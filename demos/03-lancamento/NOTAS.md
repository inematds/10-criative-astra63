# ASTRA 6.3 · feito com um pedido

Filme de 36 segundos. O pedido “Faça o mar virar estrelas.” aparece letra por letra. As letras se desfazem, o ponto vira sol e o reflexo revela o mar. A câmera sobe com cinco arraias luminosas, passa pelos anéis de um planeta e recua até mostrar uma galáxia. O núcleo da espiral volta a ser o ponto que separa as duas linhas do título.

A capa é o quadro 366, aos 12,20 segundos, extraído do próprio filme. Escolhi o instante em que ainda dá para ver o oceano sob as asas da arraia principal.

## Como assistir

Abra `demo.mp4` em um reprodutor de vídeo. O arquivo inclui a trilha estéreo. Não há fala. A história é conduzida pela frase, pelo movimento da câmera e pelos sons.

## Como refazer nesta pasta

O ambiente usado tem Python 3 com NumPy, SciPy, Pycairo, Pillow e OpenCV, uma GPU com EGL e OpenGL 4.5, FFmpeg com libx264 e ffprobe. Os comandos abaixo recriam os arquivos de saída.

1. Para testar enquadramentos, rode `bash render.sh --width 960 --ss 2 --test 3.4 5.8 12.2 16.6 22.4 28.5 33.5`. Os testes ficam em `estudos/`.
2. Rode `bash render.sh --ss 2 --temporal 8` para gerar `viagem.mp4`. O script chama a fila de GPU indicada no pedido e limita a execução a menos de 12 minutos.
3. Rode `OPENBLAS_NUM_THREADS=1 python3 partitura.py` para gerar `trilha.wav` a 48 kHz.
4. Rode `bash juntar.sh` para combinar os dois em `demo.mp4`. A faixa de vídeo é copiada sem nova compressão.
5. Rode `python3 conferir.py` para consultar o ffprobe, decodificar o vídeo inteiro e gerar as folhas de inspeção em `revisao/`. Os números no canto são índices de quadros iniciados em zero.
6. Para extrair a capa, use `ffmpeg -loglevel error -y -i demo.mp4 -vf "select=eq(n\,366)" -frames:v 1 -q:v 1 -pix_fmt yuvj444p capa.jpg`.

## Construção

- `gl.py` e `filme.py` controlam a renderização fora da tela. O cálculo das imagens ocorre nos arquivos GLSL. A cena é amostrada em 3840 × 2160 e reduzida para Full HD. Nos movimentos rápidos dos anéis, são integradas 24 amostras temporais por quadro.
- `letras.py` monta as máscaras tipográficas com fontes genéricas disponíveis no ambiente e desenha o título principal com curvas e retas. As partículas da abertura partem da posição de cada letra.
- As arraias são malhas animadas, com ondulação das nadadeiras e filamentos na cauda. A água tem relevo e reflexos calculados por raio. As órbitas, a atmosfera, as estrelas e os braços da galáxia são gerados por equações e ruído procedural.
- `partitura.py` sintetiza as teclas, o mar, as passagens, os sinos, as cordas e a percussão. O motivo de quatro notas volta durante o voo. A música está em ré maior, a 96 bpm. Não foram usados samples externos.

## Limites e correções

O cursor inicialmente encostava nas letras em itálico. Ajustei a posição e a hora de avanço. Também separei as trajetórias das arraias menores e aumentei a amostragem na passagem pelos anéis para suavizar os rastros.

O trecho mais denso é a aproximação dos anéis, entre 18 e 21 segundos. Os fragmentos mais próximos ficam borrados pela velocidade. Eles são partículas com relevo simulado, e a superfície do mar é uma aproximação sem espuma física. A passagem das arraias para o planeta usa uma fusão gradual entre as cenas. As formas das letras de abertura podem variar se o ambiente resolver as fontes genéricas de outro modo.

## Conferência da entrega

O ffprobe confirmou 36,000 s nas duas faixas, H.264 em 1920 × 1080 a 30 fps, yuv420p e áudio AAC estéreo a 48 kHz. O vídeo foi decodificado até o fim, com 1.080 quadros e nenhum par consecutivo idêntico. Inspecionei 98 amostras extraídas da versão final e a capa em 1920 × 1080. A medição de volume integrado foi de −14,0 LUFS.
