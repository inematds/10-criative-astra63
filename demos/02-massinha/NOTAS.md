# Pingo e a vida secreta dos recifes de coral

Pingo pergunta “Ei! Coral é bicho?” e vê um pólipo levar um bichinho do plâncton até a boca. Uma bolha dá passagem para dentro do pólipo. Ali, as algas recebem luz e compartilham açúcares. De volta ao recife, o peixe descobre onde brincar de esconde-esconde.

## Como assistir e editar

- Abra [demo.mp4](demo.mp4) em um reprodutor de vídeo. A narração e os diálogos estão em português do Brasil. As legendas opcionais estão no MP4 e em [voz/legendas.srt](voz/legendas.srt).
- Abra [filme.blend](filme.blend) no Blender 4.0.2 para ver a montagem a 12 fps. Mantenha as pastas `quadros/` e `voz/` ao lado desse arquivo. Os marcadores indicam as cenas.
- Os modelos 3D editáveis ficam em `cenas/`. Em `peixe.blend` estão as poses de nado, fala e giro. Em `polipo.blend` estão os movimentos dos tentáculos e da boca. Os arquivos `luz.blend`, `garra.blend` e `pulo.blend` contêm a alga, o siri e o copépode.
- [capa.jpg](capa.jpg) usa a pose 34 da sequência que começa em zero, em 1920 × 1080. Pingo observa o plâncton chegar aos tentáculos.

## Como foi feito

Modelei os personagens e o cenário por código no Blender. As formas irregulares, as estrias da argila e as marcas de dedo vêm de malhas e de uma textura de relevo gerada para o vídeo. Renderizei as camadas com Cycles e luzes de área. A composição em Python acrescenta profundidade, feixes de luz, reflexos, partículas e transições circulares.

A voz da narradora e a do peixe vieram do sintetizador local indicado no pedido. Ajustei a voz do peixe para um registro mais agudo. A música, o som das bolhas e os efeitos das transições foram sintetizados com código. O áudio final é estéreo, a 48 kHz.

## Como refazer

Execute os comandos na pasta desta demo, no ambiente da rodada. Os scripts usam o Blender, o FFmpeg, o Python com NumPy, OpenCV, SciPy e SoundFile, e a fila local indicada no pedido. Os trechos pesados têm limite de 690 segundos ou menos.

1. Para exportar de novo com as poses e a mixagem existentes, use `bash exportar`.
2. Para refazer a trilha, a composição, a montagem e a exportação com os renders existentes, use `bash gerar`.
3. Para incluir a modelagem e os renders 3D desde o início, use `bash gerar modelar`. Esse comando substitui os renders locais. As falas existentes são reaproveitadas. Se faltar um WAV, `falas.py` chama o gerador de voz autorizado para aquele trecho.
4. Para inspecionar o MP4, use `~/projetos/wifi/scripts/fila-vaga gpu astra10 -- timeout 630 python3 conferir.py`. Os painéis numerados e as medições ficam em `revisao/`.

## Verificação

- A pergunta entra em 0,24 s. Os tentáculos se fecham em torno do alimento perto de 3,6 s. A primeira resposta falada começa em 5,08 s.
- A animação tem 540 poses em 45 segundos. Na saída a 30 fps cada pose dura três ou dois quadros alternadamente. A conferência compara os 1.350 quadros decodificados e separa as mudanças de pose das diferenças de compressão.
- O FFprobe registra vídeo H.264 em 1920 × 1080, 16∶9, yuv420p, 30 fps e áudio AAC. Veja [ffprobe.json](revisao/ffprobe.json) e [prova.json](revisao/prova.json).

## Limites

- A massinha é digital. A animação usa ciclos curtos de poses 3D e câmera em camadas. Algumas piscadas e batidas de nadadeira se repetem. A sincronização da boca acompanha o ritmo das frases, sem ajuste de cada fonema.
- O primeiro teste de render com CUDA falhou na compilação. Usei Cycles na CPU pela mesma fila. Na prévia, corrigi a base dos cálices que parecia suspensa e as pálpebras que ficavam escondidas. Também ampliei a margem do ponto de interrogação e das antenas do copépode.
- Os rostos são uma licença de animação. Os olhos e as expressões dos pólipos e das microalgas são fictícios. Os hexágonos dourados simbolizam açúcares. A ampliação das algas e o crescimento acelerado do recife têm escala ilustrativa. O trecho sobre carbonato de cálcio se refere aos corais duros.
- A verificação sonora incluiu duração, pausas, níveis e picos. O ambiente não permitiu uma escuta crítica da pronúncia sintetizada.
