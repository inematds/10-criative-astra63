# Luz de fim de tarde

O vídeo começa com a referência à esquerda e a sala reconstruída à direita. Quando o render ocupa a tela, a câmera se desloca um metro em direção à janela. Em seguida ela gira na direção do sofá, contorna a mesa de centro pelo corredor livre e se aproxima da mesa de jantar.

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `demo.mp4` | Comparativo e passeio com música instrumental original |
| `capa.jpg` | Vista frontal limpa, extraída do vídeo em 1920 × 1080 |
| `referencia.png` | Imagem original gerada com image_gen, 1672 × 941 |
| `sala.blend` | Cena 3D editável, com animação da câmera e texturas incorporadas |
| `render.png` | Vista frontal no ângulo da referência |
| `janela.png` | Mesmo enquadramento óptico, um metro à esquerda |
| `jantar.png` | Vista final da mesa de jantar |

## Como conferir o metro

Abra `sala.blend` no Blender 4.0.2 e use a vista da câmera. No quadro 1 ela está em X = 0 m, Y = 0 m e Z = 1,09 m. No quadro 121 apenas X muda, para −1 m. O eixo X negativo aponta para a janela. Nesse trecho, a lente permanece em 30,574 mm e a orientação é constante. O restante do percurso vai até o quadro 421, com mudança de direção, altura, foco e uma pequena abertura do ângulo de visão. A trajetória completa mede 5,94 m. Na projeção horizontal, a menor distância até a borda da mesa de centro é de 23 cm.

O teste `conferir_cena.py` lê o arquivo salvo. Confere a posição e a lente durante o primeiro trecho e compara as matrizes dos 1.250 objetos fixos em sete posições da câmera. Somente a câmera e seus dados ópticos têm animação.

## Construção

- Estimei as medidas pela perspectiva e pelas proporções aparentes da imagem. Modelei a sala em metros, inclusive a marcenaria, os assentos estofados, os vivos das almofadas, as cadeiras curvadas, as cortinas, os vasos e as folhas.
- Criei o desenho do tapete e do quadro, os veios de madeira, a trama de linho e o reboco por código. A foto entra na comparação inicial. A cena e o passeio são tridimensionais e independem da foto.
- Usei Cycles com iluminação global, reflexão, luz solar, luz difusa, sombras de contato e profundidade de campo. As três vistas avulsas foram calculadas em 1920 × 1080 com 168 amostras por pixel. O passeio tem 421 posições renderizadas individualmente em 1440 × 810 com 9 amostras por pixel, ampliadas para 1920 × 1080 na montagem.
- A filtragem usa cor difusa, normais e profundidade para combinar amostras da mesma superfície em quadros vizinhos. A pós-produção também ajusta cor, brilho, desfoque do jardim e desfoque de movimento. Renderizar um quadro diretamente no Blender exibe a imagem antes dessa etapa.
- A trilha foi composta e sintetizada em Python, com cordas dedilhadas, timbre de piano elétrico, baixo e reverberação calculada. Não há fala.

## O processo, do início ao fim

Execute os comandos a partir desta pasta, no ambiente da produção. É preciso ter Blender 4.0.2, Python 3 com NumPy, SciPy, OpenCV e Numba, FFmpeg e ffprobe. A reprodução completa utiliza cerca de 16 GB temporários. O script `fila.sh` usa a fila solicitada e limita cada passagem a 700 segundos.

1. A referência já está salva. Para reconstruir a geometria e as três vistas, use `bash refazer.sh fotos`. Esse passo atualiza a cena editável a partir de `sala.py` e `percurso.py`.
2. Para calcular o passeio, sintetizar a música e montar o vídeo, use `bash refazer.sh passeio`. A renderização é dividida em três lotes. Os passes completos podem ser reaproveitados na retomada.
3. Para fazer as duas etapas em sequência, use `bash refazer.sh tudo`. Se ainda tiver os passes EXR e os PNGs intermediários, `bash refazer.sh montar` refaz só o áudio, a edição e a conferência do vídeo.
4. Para conferir a cena e o MP4 já entregues, use `bash refazer.sh validar`. Os relatórios ficam em `trabalho/cena_verificada.json` e `trabalho/video_verificado.json`. As amostras extraídas ficam em `trabalho/final-painel*.jpg`.

## Conferência da entrega

O MP4 tem 640 quadros e 21,33 segundos. O ffprobe identificou vídeo H.264 em 1920 × 1080, 30 fps e formato de pixel yuv420p, com áudio AAC estéreo a 48 kHz. A capa é o quadro de índice 177. A inspeção visual de 20 amostras cobriu a abertura, a transição, o deslocamento lateral, a passagem pelo sofá e a chegada à mesa. A leitura do vídeo completo não encontrou telas vazias ou quadros repetidos na parte em movimento.

Os passes temporários de renderização foram retirados depois da validação. Para gerá-los outra vez, use a etapa `passeio`.

## Limitações

A perspectiva de uma foto única não determina todas as dimensões. As pregas do tecido, o desenho dos losangos, a distribuição das folhas e a entrada de sol diferem da referência. A madeira fica mais regular e as almofadas têm menos vincos do que na foto. Há leve granulação nos detalhes finos, principalmente nas cortinas e na vegetação durante o movimento.

Nesta instalação o Blender não tinha redutor de ruído integrado e o compilador do Cycles recusou a arquitetura da GPU. Para o render local, `compat.h` seleciona parâmetros de compilação compatíveis dentro da chamada do Blender. A filtragem foi feita com cálculos numéricos em Python. Nenhum modelo, biblioteca de móveis ou material externo foi baixado.
