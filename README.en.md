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

## How much it costs

The guide and the kit are free, and looking at the results costs nothing. To create your own, you need Codex, with an OpenAI account that gives you access to the model listed. Each prompt uses up part of your plan's limit. The kit doesn't use an API key. Check the pricing on the official site.

- **🧠 AI:** Codex writes the code, builds the game, the film, or the site, checks it, and fixes it. All of that uses up your plan's limit.
- **⚙️ Software, no AI:** Blender, which is free, handles the 3D for prompts 2, 6, and 8. Finished games and sites open in your browser. This doesn't use any AI.

## What’s in the kit

This kit helps you turn your idea into a game, film, drawing, website, or 3D scene with Codex. It includes ten prompts ready to copy and the result of each one from our tests. Here’s what you get:

**What's in the kit**

- **[All 10 prompts, ready to copy (in Portuguese)](kit/PEDIDOS.md)**: ask the AI to create a game, film, drawing, website, or 3D scene. Swap in your own topic and paste the prompt into Codex.
- **[A guide for each prompt](prompts/ficha.json)**: lists the reasoning level, what to attach, an idea for using it with a client, and a test to check the result.
- **[A follow-up prompt to fine-tune each result (in Portuguese)](kit/PEDIDOS.md)**: asks for one improvement to the first result, such as slowing down the other racers in the game or the voice in the video.
- **[Two games you can play in your browser](demos/01-corrida)**: includes a race that turns 2D mid-lap and a seaside house to explore, with the code for both.
- **[Two 3D websites](demos/07-console)**: includes a delivery website and a game console that opens up to show its parts and comes with two minigames, with the code for both sites.
- **[Six results you can watch](demos/02-massinha/video.mp4)**: shows clay animation, a launch, comedy, a 3D room, ancient Egypt, and pixel art in videos that run from 21 to 45 seconds.

**What else is included**

- **[The exact prompts we tested](prompts)**: includes all ten prompts exactly as we ran them, before they were adapted for your name and image.
- **[Notes on each result (in Portuguese)](demos/01-corrida/NOTAS.md)**: explains what each prompt created and how to open or recreate the result.
- **[Timings from our tests](medidas.json)**: shows how many minutes each prompt took on our machine and which reasoning level we used.
- **[Playbook](PLAYBOOK.en.md)**: walks you through rerunning the tests from scratch, including which programs to use, how to set up folders, which rules to follow, and how to check and fine-tune the results.
- **[Scripts from our tests](ferramentas)**: run the prompts in Codex and add up the times. We built them for our machine, so you'll need to adapt them for yours.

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
