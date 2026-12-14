# Vai Já

## Como abrir

Na pasta da entrega, execute `python3 -m http.server 8051 --bind 127.0.0.1` e acesse [a página local](http://127.0.0.1:8051/). O servidor é necessário para os módulos JavaScript. O site funciona sem compilação, npm em tempo de uso, credenciais ou conexão externa. Os arquivos que ele usa são `index.html`, `marca.svg`, `titulo.svg`, `src/` e `vendor/`.

## O que testar

- Selecione uma modalidade em **Serviços**. Digite os dois endereços ou use a mira para escolher uma coleta de exemplo. O cálculo permite simular um pedido. A modalidade agendada também oferece horários.
- Em **Rastrear pedido**, consulte o código gerado ou experimente **VJ2048**. Em **Entrar**, crie um perfil local para consultar os pedidos do dispositivo.
- As setas e os três indicadores mudam o ângulo da câmera. A cena usa WebGL 2 e Three.js incluído localmente. A marca, as letras do título, a geometria, as texturas e as animações foram criadas para esta página.
- Em 390 × 844 px, o segundo campo termina em 411 px de altura. O formulário termina em 490 px e a cena começa em 496 px. A largura total medida foi 390 px.

## O processo, do início ao fim

1. 🧠 Gerei `referencia.png` com image_gen, em 1672 × 941, antes de criar o site. A referência aparece no início do vídeo. O site desenha a cena em tempo real.
2. 🧠 Recriei a página, o galpão, o transportador, as caixas e a van em código. A van começa na posição de destaque da referência, recua para o galpão e volta a sair. As caixas diminuem ao alcançar a ponta e reaparecem no interior.
3. ⚙️ Com o servidor aberto e o Playwright instalado globalmente, defini `export NODE_PATH=$(npm root -g)` e rodei `node work/test.cjs`. Testei o layout de 320 a 1920 px e os fluxos de formulário, consulta, agendamento, perfil e ajuda.
4. ⚙️ Gravei as interações no Chromium com `mkdir -p work/frames` e `~/projetos/wifi/scripts/fila-vaga gpu astra10 -- timeout 690s node work/record.cjs`. O relógio da animação avançou em passos de 1/30 s para evitar saltos durante a captura. O vídeo inclui uma sessão de desktop e uma de celular. A capa é o primeiro quadro integral da sessão de desktop antes da composição lado a lado.
5. ⚙️ Usei `node work/cards.cjs`, `python3 work/audio.py` e `python3 work/montar.py` para compor o vídeo. Música instrumental e efeitos sintetizados em código, sem locução. Os scripts de produção usam os pacotes já instalados de processamento de áudio e vídeo. O site independe deles.
6. ⚙️ Conferi `ffprobe -hide_banner demo.mp4` e `python3 work/review.py`. Resultado de 28,07 s, 842 quadros, 1920 × 1080, 30 fps, H.264 yuv420p e AAC estéreo a 48 kHz. Inspecionei 24 quadros extraídos, incluindo as transições e os diálogos. A comparação entre quadros consecutivos não detectou duplicatas.

## Diferenças e limites

- A imagem e o pedido são compatíveis. A referência traz a van já fora do galpão e não especifica a tela móvel. Mantive o enquadramento inicial e, no celular, coloquei o formulário antes da cena.
- A iluminação e os reflexos da referência são mais detalhados. A curvatura da van, os equipamentos do telhado e as etiquetas das caixas são aproximações. A tipografia dos textos menores pode variar conforme as fontes disponíveis no dispositivo.
- Preços, prazos, endereços de exemplo e rastreio são fictícios. O cálculo usa a modalidade e o comprimento dos textos. A mira abre uma lista local. Não há GPS, cobrança, envio real nem autenticação. O perfil e os pedidos ficam no armazenamento local do navegador e são compartilhados por quem usar esse mesmo navegador.
- A fluidez em tempo real depende da aceleração gráfica. Sem WebGL 2, há três vistas estáticas exportadas da própria cena. Com redução de movimento ativada, a animação fica pausada e a câmera muda sem transição.
