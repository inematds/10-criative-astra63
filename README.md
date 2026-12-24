# 10 Criative Astra 6.3 · Um texto vira jogo, filme ou site

[![Um texto vira um mundo: dez resultados do GPT-6.3 Astra](guia/assets/banner.jpg)](https://inematds.github.io/10-criative-astra63/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Dez pedidos prontos para o GPT-6.3 Astra, a IA da OpenAI, criar jogo, filme, desenho, site ou cena em 3D. Serve para quem tem a ideia e não sabe programar nem animar. Rodamos os dez e guardamos o resultado de cada um: todos têm vídeo, e quatro abrem no navegador. Cada pedido vem com uma ideia de uso com cliente, um teste para conferir e um segundo pedido de ajuste. Para usar, você precisa do Codex com o GPT-6.3 Astra; três dos pedidos usam também o Blender, que é gratuito.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/10-criative-astra63/guia/**

Abrir no navegador: [corrida](https://inematds.github.io/10-criative-astra63/demos/01-corrida/) · [site](https://inematds.github.io/10-criative-astra63/demos/05-site/) · [console](https://inematds.github.io/10-criative-astra63/demos/07-console/) · [casa](https://inematds.github.io/10-criative-astra63/demos/10-casa/)

🎬 Vídeo: https://www.youtube.com/watch?v=UEtRI4R38qs

## Comece por aqui

Abra [`kit/PEDIDOS.md`](kit/PEDIDOS.md), copie um pedido e cole no Codex, numa pasta vazia. Troque o tema pelo seu. Os textos exatos do nosso teste estão em `prompts/` e rodaram junto com `ferramentas/regras.txt`; os do kit foram adaptados para a sua imagem e o seu nome.

## Quanto custa

O guia e o kit são grátis, e ver os resultados não custa nada. Para criar o seu, você precisa do Codex, com uma conta da OpenAI que dê acesso ao modelo indicado. Cada pedido gasta o limite do seu plano. O kit não usa chave de API. Confira o preço no site oficial.

- **🧠 IA:** O Codex escreve o código, monta o jogo, o filme ou o site, confere e corrige. Tudo isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O Blender, gratuito, faz o 3D dos pedidos 2, 6 e 8. Jogos e sites prontos abrem no navegador. Isso não gasta IA.

## O que vem no kit

Este kit serve para transformar a sua ideia em jogo, filme, desenho, site ou cena em 3D com o Codex, a partir de dez pedidos prontos e do resultado que cada um deu no nosso teste. Para isso, você recebe:

**As peças principais**

- **[Os 10 pedidos para copiar](kit/PEDIDOS.md)**: pedem à IA jogo, filme, desenho, site ou cena em 3D; você troca o tema e cola no Codex.
- **[Ficha de cada pedido](prompts/ficha.json)**: mostra o nível de raciocínio, o que anexar, um uso com cliente e um teste para conferir.
- **[Segundo pedido, de ajuste](kit/PEDIDOS.md)**: pede uma melhoria no primeiro resultado, como rivais mais lentos no jogo ou voz mais devagar no vídeo.
- **[Dois jogos no navegador](demos/01-corrida)**: traz uma corrida que vira 2D no meio da volta e uma casa à beira-mar para explorar, com o código.
- **[Dois sites em 3D](demos/07-console)**: traz um site de entregas e um console que se abre em peças e tem dois joguinhos, com o código.
- **[Seis resultados em vídeo](demos/02-massinha/video.mp4)**: mostra massinha, lançamento, comédia, sala em 3D, Egito Antigo e pixel art, de 21 a 45 segundos.

**O que vem junto**

- **[Textos exatos do teste](prompts)**: guarda os dez pedidos como foram rodados, antes da adaptação para o seu nome e a sua imagem.
- **[Notas de cada resultado](demos/01-corrida/NOTAS.md)**: explica o que foi criado em cada pedido e como abrir ou refazer.
- **[Tempos medidos](medidas.json)**: mostra quantos minutos cada pedido levou na nossa máquina e o nível de raciocínio usado.
- **[Playbook](PLAYBOOK.md)**: ensina a refazer a rodada do zero: programas, pastas, regras, conferência e ajuste.
- **[Scripts da rodada](ferramentas)**: rodam os pedidos no Codex e somam os tempos; foram feitos para a nossa máquina e pedem adaptação na sua.

## O processo, do início ao fim

| # | Passo | Comando | Quem faz |
|---|---|---|---|
| 1 | Escolher o pedido e trocar o tema | abrir `kit/PEDIDOS.md` | 🧠 você |
| 2 | Rodar um pedido | `ferramentas/roda.sh 01-corrida xhigh` | 🤖 Codex |
| 3 | Rodar os que faltam, dois por vez, com parada em 85% da cota | `ferramentas/lote.sh` | ⚙️ script |
| 4 | Olhar os quadros do vídeo e ler `NOTAS.md` | abrir `demos/<pedido>/` | 🧠 você |
| 5 | Pedir o ajuste | segundo pedido, em `kit/PEDIDOS.md` | 🧠 você · 🤖 Codex |
| 6 | Somar os tempos | `python3 ferramentas/resumo.py` | ⚙️ script |
| 7 | Gerar os pedidos para copiar | `python3 ferramentas/kit.py` | ⚙️ script |

Os scripts e o `ferramentas/regras.txt` usam caminhos e programas da máquina do INEMA (voz local, fila da placa de vídeo). Em outro computador, ajuste ou cole só o pedido.

## O que tem na pasta

| Pasta | O quê |
|---|---|
| `kit/` | os dez pedidos para copiar, com uso, teste e ajuste |
| `prompts/` | os textos exatos do nosso teste e a ficha |
| `demos/` | código, capa, vídeo e notas de cada resultado |
| `medidas.json` | tempo e nível de raciocínio de cada rodada |
| `PLAYBOOK.md` | como refazer a rodada do zero |

Para jogar no seu computador: `python3 -m http.server 8000` na raiz e abra `http://localhost:8000/demos/01-corrida/`.

Projetos e cursos gratuitos: https://inema.club
