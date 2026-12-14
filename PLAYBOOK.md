# Playbook: da pasta vazia aos dez resultados

## 1. Antes de começar

- Codex instalado e com login feito (`codex login status`), com acesso ao modelo `gpt-6.3-astra`.
- Node 20 ou mais novo, Python 3 e FFmpeg. Blender para os pedidos 02, 06 e 08.
- Espaço: a nossa rodada gerou cerca de 2,3 GB de arquivos de trabalho.

## 2. Pastas

```text
meu-projeto/
├── prompts/      um .txt por pedido
├── ferramentas/  regras.txt e o script que roda
└── demos/        uma pasta por resultado
```

## 3. As regras da rodada

Escreva `ferramentas/regras.txt` com o que vale para todos os pedidos:

- trabalhar só na pasta do pedido, sem publicar nem apagar nada fora dela;
- criar tudo original, sem marcas nem personagens de terceiros;
- entregar `demo.mp4` em 1920x1080 com som, `capa.jpg` e `NOTAS.md`;
- extrair quadros do vídeo, olhar e corrigir antes de terminar.

A última regra é a mais importante: ela obriga a IA a ver o que fez.

## 4. Rodar um pedido

```bash
codex exec --skip-git-repo-check -m gpt-6.3-astra -c model_reasoning_effort='"xhigh"' \
  -C demos/07-console "$(cat prompts/07-console.txt ferramentas/regras.txt)" < /dev/null
```

Comece por um só. Confira o vídeo antes de soltar os outros.

## 5. Rodar o resto

Dois por vez, com limite de tempo e de memória, e parada quando a cota chegar ao teto que você escolher. Veja `ferramentas/lote.sh`.

## 6. Conferir

| Teste | Passou quando |
|---|---|
| `ffprobe demos/<pedido>/demo.mp4` | 1920x1080, com faixa de áudio |
| folha com 12 quadros do vídeo | nenhuma tela vazia ou texto cortado |
| jogo ou site servido a partir de uma cópia nova | abre sem erro no console |

## 7. Ajustar

Use o segundo pedido de `kit/PEDIDOS.md`, um ajuste por vez, e repita o passo 6.
