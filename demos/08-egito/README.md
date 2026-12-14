# A Casa da Aurora

O filme e o estudo de câmera ficam em `demo.mp4` e `previa.mp4` na pasta de entrega. O arquivo `projeto.zip` reúne a cena e o código necessários para reconstruir o filme. Há detalhes do ambiente e das limitações em [NOTAS.md](NOTAS.md).

## O processo, do início ao fim

1. ⚙️ `bash modelar.sh` constrói o cenário e anima a câmera no Blender.
2. ⚙️ `bash render.sh --inicio 0 --fim 516 --passo 2 --largura 640 --amostras 2 --saida estudo` cria uma prévia.
3. 🧠 Abra `estudo/parte_0000.mp4` e confira o percurso do rio até o mercado.
4. ⚙️ `python3 trabalho/musica.py` sintetiza a trilha e as ambiências.
5. ⚙️ `bash finalizar.sh` renderiza, monta e extrai a capa.
6. ⚙️ `python3 trabalho/conferir.py` decodifica o vídeo e gera as folhas de contato.
7. 🧠 Confira as quatro folhas em `fotogramas/`, com atenção às emendas e à passagem pelo mercado.
