# 10 Criative Astra 6.3 · One text becomes a game, a film or a website

[![A text becomes a world: ten results from GPT-6.3 Astra](guia/assets/banner-en.jpg)](https://inematds.github.io/10-criative-astra63/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Ten ready-made prompts for GPT-6.3 Astra, OpenAI's AI, to create a game, a film, a drawing, a website or a 3D scene. It is for people who have an idea but don't know how to code or animate. We ran all ten and saved the result of each one: all of them have a video, and four open in the browser. Each prompt comes with an idea for using it with a client, a test to check the result and a second prompt for adjustments. To use them, you need Codex with GPT-6.3 Astra; three of the prompts also use Blender, which is free.

## 📖 User guide

Full guide: **https://inematds.github.io/10-criative-astra63/guia/en/**

Open in the browser: [racing](https://inematds.github.io/10-criative-astra63/demos/01-corrida/) · [website](https://inematds.github.io/10-criative-astra63/demos/05-site/) · [console](https://inematds.github.io/10-criative-astra63/demos/07-console/) · [house](https://inematds.github.io/10-criative-astra63/demos/10-casa/)

🎬 Video: https://www.youtube.com/watch?v=UEtRI4R38qs

## Start here

Open [`kit/PEDIDOS.md`](kit/PEDIDOS.md), copy a prompt and paste it into Codex, in an empty folder. Swap the theme for your own. The exact texts from our test are in `prompts/` and ran together with `ferramentas/regras.txt`; the ones in the kit were adapted for your image and your name.

## The process, from start to finish

| # | Step | Command | Who does it |
|---|---|---|---|
| 1 | Choose the prompt and change the theme | open `kit/PEDIDOS.md` | 🧠 you |
| 2 | Run one prompt | `ferramentas/roda.sh 01-corrida xhigh` | 🤖 Codex |
| 3 | Run the remaining ones, two at a time, stopping at 85% of the quota | `ferramentas/lote.sh` | ⚙️ script |
| 4 | Look at the video frames and read `NOTAS.md` | open `demos/<pedido>/` | 🧠 you |
| 5 | Ask for the adjustment | second prompt, in `kit/PEDIDOS.md` | 🧠 you · 🤖 Codex |
| 6 | Add up the times | `python3 ferramentas/resumo.py` | ⚙️ script |
| 7 | Generate the prompts to copy | `python3 ferramentas/kit.py` | ⚙️ script |

The scripts and `ferramentas/regras.txt` use paths and programs from the INEMA machine (local voice, graphics card queue). On another computer, adjust them or paste only the prompt.

## What's in the folder

| Folder | What |
|---|---|
| `kit/` | the ten prompts to copy, with use, test and adjustment |
| `prompts/` | the exact texts from our test and the fact sheet |
| `demos/` | code, cover, video and notes for each result |
| `medidas.json` | time and reasoning level of each run |
| `PLAYBOOK.md` | how to redo the whole run from scratch |

To play on your computer: `python3 -m http.server 8000` in the root folder and open `http://localhost:8000/demos/01-corrida/`.

Free projects and courses: https://inema.club
