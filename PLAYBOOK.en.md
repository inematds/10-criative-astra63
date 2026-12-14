# Playbook: from an empty folder to ten results

## 1. Before you start

- Codex installed and logged in (`codex login status`), with access to the `gpt-6.3-astra` model.
- Node 20 or newer, Python 3 and FFmpeg. Blender for requests 02, 06 and 08.
- Disk space: our run produced about 2.3 GB of working files.

## 2. Folders

```text
meu-projeto/
├── prompts/      one .txt per request
├── ferramentas/  regras.txt and the script that runs
└── demos/        one folder per result
```

## 3. The rules for the run

Write `ferramentas/regras.txt` with what applies to all requests:

- work only in the request's folder, without publishing or deleting anything outside it;
- create everything from scratch, with no third-party brands or characters;
- deliver `demo.mp4` in 1920x1080 with sound, `capa.jpg` and `NOTAS.md`;
- extract frames from the video, look at them and fix problems before finishing.

The last rule is the most important one: it makes the AI see what it made.

## 4. Run one request

```bash
codex exec --skip-git-repo-check -m gpt-6.3-astra -c model_reasoning_effort='"xhigh"' \
  -C demos/07-console "$(cat prompts/07-console.txt ferramentas/regras.txt)" < /dev/null
```

Start with just one. Check the video before launching the others.

## 5. Run the rest

Two at a time, with a time limit and a memory limit, and a stop when the quota reaches the cap you choose. See `ferramentas/lote.sh`.

## 6. Check

| Test | Passes when |
|---|---|
| `ffprobe demos/<pedido>/demo.mp4` | 1920x1080, with an audio track |
| contact sheet with 12 frames from the video | no empty screens or cut-off text |
| game or website served from a fresh copy | opens with no console errors |

## 7. Adjust

Use the second request in `kit/PEDIDOS.md`, one adjustment at a time, and repeat step 6.
