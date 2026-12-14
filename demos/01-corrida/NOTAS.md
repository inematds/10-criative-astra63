# Costa Âmbar

Jogo de corrida para navegador em português do Brasil. O jogador guia o monoposto amarelo da Auriva contra sete rivais em três voltas de 1,57 km. A largada é lançada. O percurso passa pelos boxes e pela orla, atravessa uma ponte e volta pelo vale dos arcos.

## Como jogar

Abra um terminal nesta pasta e rode o servidor estático.

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Acesse [o jogo local](http://127.0.0.1:8000/) em um navegador com WebGL 2 e aceleração gráfica. O jogo usa os módulos desta pasta e os arquivos de `assets/`. Dispensa instalação e compilação. Para encerrar o servidor, use Ctrl+C.

| Tecla | Ação |
| --- | --- |
| Enter | Largar ou continuar |
| ↑ ou W | Acelerar |
| ↓ ou S | Frear |
| ← e → ou A e D | Esterçar |
| Espaço | Segurar durante a curva para derrapar e carregar o turbo |
| Shift | Ativar o turbo quando a carga chegar a 100% |
| E | Usar o item guardado |
| P ou Esc | Pausar ou continuar |
| R | Reiniciar a corrida |
| M | Ligar ou desligar o som durante a corrida |

O raio amarelo dá um pulso de velocidade. O escudo azul evita a perda de velocidade nos impactos por 3,85 segundos. O turbo da derrapagem usa um medidor próprio. Desvie das barreiras listradas que se deslocam sobre trilhos. Os pontos vermelhos no minimapa representam os rivais.

## A mudança de perspectiva

O setor azul do minimapa indica a ponte. A câmera começa a subir aos 546 m, chega à projeção ortográfica vertical aos 662 m, inicia a descida aos 922 m e completa o retorno aos 1.036 m. A volta, o cronômetro, o movimento dos carros e as entradas continuam ativos durante todo o percurso. A física avança a 120 passos por segundo. O código da câmera só lê o estado do carro.

## O processo, do início ao fim

1. **Criação**. Modelei os carros, o circuito e o cenário por código. As texturas procedurais estão prontas em `assets/`. O script `python3 ferramentas/texturas.py` permite regenerá-las com NumPy, SciPy e Pillow. A biblioteca gráfica permitida acompanha a entrega com a respectiva licença.
2. **Teste de física**. `node ferramentas/validar.mjs` percorre as três voltas com e sem cálculos de câmera e compara os estados. Também verifica direção, colisão e escudo.
3. **Teste no navegador**. `node ferramentas/navegacao.mjs` usa o Chromium e o Playwright instalados no ambiente da demo, com a porta local 8143 livre.
4. **Gravação**. O comando abaixo joga uma sessão de 875 quadros no Chromium. O piloto em `ferramentas/piloto.mjs` usa a telemetria para pressionar e soltar as teclas pelo Playwright. A cada quadro, o jogo executa quatro passos de física, desenha a cena e o painel e envia a imagem ao codificador. A música e os efeitos são sintetizados por código a partir dos mesmos comandos e eventos da partida. A captura usa tempo fixo para preservar a cadência de 30 quadros por segundo durante a codificação.

   ```sh
   ~/projetos/wifi/scripts/fila-vaga gpu astra10 -- timeout 690s node ferramentas/gravar.mjs
   ```

5. **Revisão**. `python3 ferramentas/quadros.py` decodifica o MP4, compara todos os pares de quadros consecutivos e extrai amostras para inspeção. `ffprobe -v error -show_streams -show_format demo.mp4` informa os parâmetros do vídeo e do áudio.

## Limitações

A direção tem assistência para acompanhar a tangente da pista. A aderência, as colisões e a derrapagem são simplificadas. A vista 2D usa o mesmo cenário com projeção ortográfica. A vegetação, o público e os prédios têm geometria estilizada, com formas repetidas. O motor e a música são sintéticos, sem voz. O teste interativo foi feito no Chromium com aceleração gráfica e teclado. Os controles por toque são experimentais. O desempenho em outros navegadores e em equipamentos sem GPU dedicada pode variar.

## Resultado da verificação

O vídeo de 29,17 s mostra uma volta inteira e a entrada na segunda. A câmera começa a subir em 10,23 s, mantém a vista vertical de 12,23 a 16,63 s e completa o retorno ao 3D em 18,27 s. A primeira volta termina em 26,75 s. O painel continua visível durante as duas transições.

O ffprobe identificou 875 quadros H.264 a 30 fps, 1920 × 1080, yuv420p e áudio AAC estéreo a 48 kHz. A capa é o quadro 103 da gravação, contando a partir de zero. Na revisão da primeira versão, algumas placas se sobrepunham nas curvas e um ícone cobria um rival. Corrigi as placas e a coleta, refiz a gravação e conferi 67 quadros da versão final. A comparação de todos os quadros consecutivos indicou movimento contínuo.

No teste da versão interativa, o áudio produziu sinal, os controles de pausa e reinício funcionaram e o navegador só pediu arquivos ao servidor local.
