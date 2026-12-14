# INEMA POCKET

## Como abrir

Na pasta da entrega, execute `python3 -m http.server 8107 --bind 127.0.0.1` e abra [http://127.0.0.1:8107/](http://127.0.0.1:8107/). O site carrega os módulos da pasta `src/` pelo próprio servidor, sem instalação, compilação ou acesso à internet.

## Como jogar

- **Órbita Zero** começa em modo de demonstração. Uma seta ou a barra de espaço entrega a nave ao jogador. Use as quatro setas para desviar e segure espaço para atirar. Cada alvo atingido vale 100 pontos.
- **Salto Lunar** começa correndo. Use as setas laterais para mudar de posição e espaço para pular os picos e recolher cristais. Cada cristal vale 50 pontos.
- **P** pausa e retoma a partida. Depois de perder as três vidas, pressione espaço para recomeçar. Use **1** e **2** ou os nomes à esquerda para trocar de jogo. O direcional, os botões de ação, JOGO e PAUSA também recebem cliques e toques.
- **Som** liga a trilha e os efeitos. O site começa em silêncio. Há um botão de tela cheia em navegadores compatíveis.
- **Role para baixo** para girar e abrir o console. Role para cima para remontar. No rodapé, os números 01 e 02 e a indicação central levam diretamente às duas vistas.

## Construção

Desenhei os sprites, os planetas, as trilhas da placa, a tipografia do título e as peças do console em código. O jogo é renderizado em 160 × 112 pixels. A cena usa transformações tridimensionais do núcleo do Three.js, projeção ortográfica e desenho vetorial em Canvas 2D. As peças têm espessura e posições independentes. A rolagem controla a mesma trajetória nos dois sentidos. A licença da biblioteca está em `src/three/LICENSE`.

A música, os saltos, disparos e demais sons usam osciladores e ruído sintetizados por código. O vídeo foi capturado no Chromium com Playwright. O relógio avança em passos de 1/30 de segundo entre as capturas. O navegador processa os cliques, as teclas e a rolagem, e o sintetizador reproduz os eventos registrados na sessão para gerar a faixa de áudio. Não há locução.

## Limites

A vista é uma ilustração técnica estilizada. Durante a abertura, as peças se sobrepõem na projeção até se afastarem. A câmera acompanha um percurso fixo com paralaxe. Em celulares na vertical, a vista explodida horizontal reduz bastante os detalhes da placa. Para examinar as peças, prefira uma tela larga. A taxa de atualização depende do aparelho e do navegador.

## Conferência da entrega

- O teste de 1920 × 1080 no Chromium registrou 60 fps em cada uma das três medições de 120 intervalos entre quadros, com o aparelho montado, girando e desmontado.
- A primeira tentativa de gravação perdeu o clique em Salto Lunar. Corrigi a trajetória do cursor e repeti a sessão inteira. A nova gravação mostra a troca, três cristais coletados, a pausa, a retomada e a volta a Órbita Zero.
- O FFprobe confirmou 30 segundos de vídeo H.264, 1920 × 1080, 30 fps, yuv420p, e áudio AAC mono a 48 kHz, também com 30 segundos.
- Revisei 24 amostras do vídeo em seis folhas de quadros e comparei duas opções de capa. A capa de 1920 × 1080 corresponde ao quadro de índice 62, com o disparo e o botão A aceso.
