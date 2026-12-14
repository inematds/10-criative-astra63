# Casa Guará

Jogo de exploração em terceira pessoa na Ponta do Muruci, um lugar inventado no litoral brasileiro. A personagem, Lia, começa na areia. A propriedade é o cenário inteiro. A casa de tábuas turquesa se apoia em estacas e tem sala, cozinha, quarto e duas varandas. Há um rádio sobre o aparador. Ao chegar à varanda do mar, olhe para o sol.

## Como jogar

Abra um terminal nesta pasta e execute `python3 -m http.server 8174 --bind 127.0.0.1`. Acesse [o jogo no navegador](http://127.0.0.1:8174/) com WebGL 2 e aceleração gráfica. O jogo usa os arquivos locais de `lib/` e `arte/`. Dispensa instalação e compilação. O áudio começa com a primeira interação.

| Controle | Ação |
| --- | --- |
| W A S D | Andar em relação à câmera |
| Shift | Acelerar em trechos livres |
| Arrastar o mouse ou usar as setas | Olhar em volta |
| Dois cliques e Esc | Prender e soltar o ponteiro |
| Roda do mouse | Aproximar ou afastar a câmera |
| E ou espaço | Abrir ou fechar a porta mais próxima, ou interagir com o rádio |
| H, M, R | Mostrar ajuda, alternar o som, voltar à areia |

Em tela de toque, arraste à esquerda para andar e à direita para olhar. Toque no aviso de interação na parte inferior. A composição funciona melhor em paisagem.

## Como foi feito

- A geometria da personagem, casa, carroceria do automóvel, moto, vegetação, móveis e aves foi modelada por código. A biblioteca de renderização e o refletor planar ficam em `lib/`, com a licença correspondente.
- `materiais.py` cria as texturas e mapas de relevo com campos de ruído. As ilustrações e a placa são desenhadas localmente. As folhas se movem no shader. A água reflete a cena por uma câmera espelhada.
- A passada usa cinemática inversa nos joelhos. Os pés seguem os degraus de 36 cm por 18 cm. A velocidade normal no interior cai de 1,49 m/s para 0,66 m/s nos vãos. As folhas das portas têm colisores que giram com elas. Um segmento entre a personagem e a câmera testa os obstáculos antes de escolher a distância de acompanhamento.
- `trilha.py` sintetiza cordas, percussão, ondas, aves, passos e dobradiças. O jogo reproduz o áudio local pelo Web Audio. Não há fala.
- `demo.mp4` mostra uma sessão contínua de 38 segundos no Chromium. O Playwright aciona as teclas e controla a direção do olhar em `rota.cjs`. A captura avança a simulação a 30 quadros por segundo. O som foi mixado depois a partir dos mesmos sons e dos instantes dos passos e portas registrados na partida. A câmera percorre a sala e a cozinha, mostra o quarto pela porta aberta e segue até a varanda dos fundos.

## Verificação

Com o servidor em execução e o Playwright já instalado, use `NODE_PATH=$(npm root -g) node integrar.cjs` para repetir o teste da areia ao guarda-corpo e de volta, com entrada no quarto. O teste verifica se as portas fechadas barram a personagem. Use `NODE_PATH=$(npm root -g) node camera.cjs` para repetir os giros de câmera e `NODE_PATH=$(npm root -g) node navegador.cjs` para abrir a página normal em dois tamanhos de tela. Os scripts usam a pasta `testes/` para resultados temporários.

O primeiro teste travou no topo da escada por causa de um colisor de pilar. Um teste girando a câmera também encontrou quatro posições inválidas junto ao piso. Reduzi o colisor do pilar e passei a testar o volume do deque, dos degraus e dos corrimãos antes de mover a câmera. Os testes de percurso e as 3.192 amostras do teste de rotação passaram após as correções.

## Limites

- É um passeio livre. O carro e a moto são objetos de cenário. A água limita a área explorável.
- A aparência é estilizada. A mão faz o gesto de abrir a porta e pode ficar afastada da maçaneta. Em curvas fechadas e ao parar no meio da escada ainda pode ocorrer deslizamento dos pés.
- As colisões usam volumes simplificados. Folhas, tecidos, maçanetas e enfeites pequenos não têm colisão individual. Em espaços muito apertados a câmera se aproxima bastante e oculta a personagem se necessário.
- O reflexo do mar é dinâmico. O dos veículos é calculado na abertura do jogo. Sombras, reflexos e pós-processamento podem pesar em aparelhos com pouca capacidade gráfica. O teste de tela estreita foi em navegador emulado.
