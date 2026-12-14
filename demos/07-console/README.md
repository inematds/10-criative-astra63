# INEMA POCKET

O site funciona com `index.html`, `estilo.css` e a pasta `src/`. Os arquivos estão prontos para um servidor estático. Consulte [NOTAS.md](NOTAS.md) para conhecer os jogos e os controles.

## O processo, do início ao fim

1. 🧠 Na pasta do projeto, inicie o servidor com `python3 -m http.server 8107 --bind 127.0.0.1`. Abra [a página local](http://127.0.0.1:8107/).
2. ⚙️ Em outro terminal, defina `export NODE_PATH="$(npm root -g)"` para acessar o Playwright já instalado. Execute `node ferramentas/testar.cjs` para conferir as interações e medir a cadência dos quadros.
3. ⚙️ Se quiser repetir a inspeção visual em vários tamanhos, execute `mkdir -p revisao`, `node ferramentas/inspecionar.cjs` e `node ferramentas/angulos.cjs`.
4. ⚙️ A gravação usa o Chromium e o FFmpeg. Com o servidor ativo, execute `mkdir -p revisao` e depois `~/projetos/wifi/scripts/fila-vaga gpu astra10 -- timeout 690s env NODE_PATH="$(npm root -g)" node ferramentas/gravar.cjs`. O comando substitui a cópia local de `demo.mp4`.
5. ⚙️ Rode `python3 ferramentas/conferir.py` para conferir os fluxos, a duração, o áudio e as variações entre quadros com FFprobe, FFmpeg e NumPy.
6. 🧠 Revise as folhas em `revisao/`. Para extrair a capa, use `ffmpeg -y -i demo.mp4 -vf "select=eq(n\\,1)" -frames:v 1 -q:v 1 capa.jpg` com o número do quadro escolhido.
