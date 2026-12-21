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
