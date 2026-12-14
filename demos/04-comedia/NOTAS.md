# De brinde

Comédia de ficção científica em 45 segundos. Vico e Bia disputam qual IA resolve o jantar primeiro. A história acompanha o balcão do laboratório desde o primeiro pedido até a devolução.

## Como assistir

Abra `demo.mp4` em um reprodutor de vídeo com som. As legendas fazem parte da imagem. O amarelo identifica Vico, o verde-água identifica Bia e o rosa identifica a pizza. A capa é um quadro do próprio filme.

## Como refazer na pasta da demo

1. As falas usadas já estão em `vozes/`. Para repor uma gravação ausente, execute `bash voz.sh` no ambiente local com a fila e as referências de voz do pedido. A síntese pode variar entre execuções. Em duas gravações usei uma frase adicional para obter um fim de palavra mais natural. O corte remove essa frase.
2. Execute `bash render.sh`. O script usa Python 3 com Cairo, NumPy e SciPy, além de FFmpeg. Ele monta `mix.wav` e `bocas.npz`, depois chama a fila de render com limite de 700 segundos. Substitui o MP4 na pasta atual.
3. Execute `python3 conferir.py` com OpenCV e Pillow para decodificar o filme, conferir os dados do FFprobe, medir o silêncio e gerar os painéis de revisão em `revisao/`.

## Construção

- `arte.py` desenha cenários, personagens, poses, acessórios e efeitos vetoriais. `filme.py` anima a câmera, compõe os planos e aplica as legendas.
- `tempo.py` guarda os cortes de voz e o texto em português. `som.py` sintetiza trilha, campainha e outros efeitos, ajusta as vozes e calcula a abertura das bocas.
- A câmera mantém os dois rivais no quadro na chegada da pizza. Na revelação do brinde, o som sai por meio segundo enquanto Vico olha para o laço.

## Limitações

As vozes são sintéticas. A interpretação das frases curtas pode soar mecânica. A boca acompanha volume e ritmo, sem correspondência exata entre fonemas e desenhos. O laboratório é um cenário único e alguns gestos se repetem. Na primeira renderização, o cronômetro entrou com escala zero e interrompeu o desenho. Corrigi a transformação antes de renderizar novamente.

## Conferência do arquivo entregue

FFprobe confirmou 45,000 s, 1.350 quadros, 1920 × 1080, 30 fps, H.264 em yuv420p e AAC estéreo a 48 kHz. Revisei visualmente 74 amostras extraídas do MP4 e comparei os quadros consecutivos do filme inteiro. O detector de silêncio a −70 dB mediu 0,503 s. A capa saiu do instante 29,27 s com `ffmpeg -ss 29.266667 -i demo.mp4 -frames:v 1 -q:v 1 capa.jpg`.
