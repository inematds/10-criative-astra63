# A Casa da Aurora

Um plano-sequência de 28 segundos sobre uma cidade imaginária às margens do Nilo. A abertura mostra as pirâmides revestidas de calcário, os veleiros de madeira e os palmeirais. A câmera desce até o cais e percorre o mercado. **Do segundo 13 ao 17**, ela desacelera e passeia o olhar pelas bancas. Depois sobe em direção aos dois colossos e cruza o portal. A luz lateral revela uma máscara de ouro entre colunas, braseiros e poeira suspensa.

## Arquivos

- `demo.mp4` é o filme com trilha estéreo.
- `capa.jpg` é o quadro de 3,10 s, extraído do próprio filme.
- `previa.mp4` é o estudo de movimento original de 17,2 s, em 640 × 360 a 15 fps, sem áudio. Foi gerado antes do interior e dos ajustes de câmera, iluminação e figurantes. Por isso o portal ainda aparece aberto ao fundo.
- `aurora.blend` contém as malhas, as cores, o sol e a câmera animada em 840 quadros. Os arquivos em `trabalho/` completam o projeto. A água, o vento, os passos, as chamas, a iluminação e o tratamento de cor dependem dos programas de renderização.
- `trilha.wav` é a composição sintetizada antes da automação de volume da montagem. Cordas, metais, flauta, cordas dedilhadas, percussão, coro sem palavras e ambiências foram construídos com osciladores, ruído, filtros e reverberação. Não há fala, legendas ou título sobreposto.

## Como reproduzir

Abra `demo.mp4` em um reprodutor de vídeo. Para refazer o projeto, rode os comandos a partir desta pasta. O ambiente usado tem Blender 4.0.2, Python com NumPy, SciPy e Pillow, FFmpeg, ffprobe e GPU com EGL e OpenGL 4.5. Os scripts de Blender usam a fila da máquina e limitam cada chamada a menos de 12 minutos.

1. `bash modelar.sh` recria e grava a cena 3D com as 840 posições de câmera.
2. `bash render.sh --inicio 0 --fim 516 --passo 2 --largura 640 --amostras 2 --saida estudo` gera um estudo do percurso com a cena atual em `estudo/parte_0000.mp4`. A prévia original fica preservada.
3. `python3 trabalho/musica.py` recria o áudio estéreo de 48 kHz.
4. `bash finalizar.sh` renderiza quatro trechos de sete segundos e chama `montagem.sh` para montar o filme e extrair a capa. Cada quadro combina quatro instantes de exposição a 2560 × 1440 e passa por redução para Full HD. Para refazer somente a montagem com os trechos existentes, use `bash montagem.sh`.
5. `python3 trabalho/conferir.py` verifica os formatos e decodifica o filme inteiro. Gera estatísticas e quatro folhas com 48 quadros para inspeção em `fotogramas/`.

Para ver um único quadro da cena atual, use `bash render.sh --quadros 465 --largura 1920 --amostras 4 --nevoa 80 --saida estudo`. A numeração dos scripts começa em zero. O quadro 465 do filme corresponde ao 466 na linha do tempo do Blender.

## Limites

- O Cycles desta instalação falhou na compilação para a arquitetura da GPU. O filme foi renderizado dentro do Blender em modo de fundo com um rasterizador próprio em Python e GLSL. O botão de renderização padrão do Blender produz uma imagem diferente. Para reproduzir o acabamento, use os scripts.
- A luz volumétrica, os reflexos e os materiais são aproximações procedurais. Os figurantes são estilizados, repetem alguns gestos e têm mãos e rostos simplificados. A trilha tem timbres sintéticos.
- A cidade reúne referências de diferentes épocas em uma paisagem inventada. Os símbolos pintados são ornamentais, sem tradução ou pretensão de fidelidade arqueológica.

## Verificação da entrega

O ffprobe mediu 28,000 s tanto na imagem quanto no som do MP4. O arquivo tem 840 quadros, 1920 × 1080, 30 fps, H.264 yuv420p, BT.709 e áudio AAC estéreo de 48 kHz. O nível integrado após a codificação ficou em −13,6 LUFS e o pico verdadeiro em −3,1 dBTP.

A decodificação completa encontrou zero pares consecutivos idênticos. Conferi visualmente 48 quadros nas quatro folhas de contato e mais quatro na folha de detalhes. Corrigi a passagem de partículas que esticava grãos de areia em linhas, a coifa sobreposta ao rosto dourado e a passagem das pernas através dos vestidos. Não encontrei quadros vazios, travamentos ou objetos bloqueando a trajetória da câmera na revisão final.
