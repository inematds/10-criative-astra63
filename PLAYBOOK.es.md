# Playbook: de la carpeta vacía a los diez resultados

## 1. Antes de empezar

- Codex instalado y con la sesión iniciada (`codex login status`), con acceso al modelo `gpt-6.3-astra`.
- Node 20 o más nuevo, Python 3 y FFmpeg. Blender para los pedidos 02, 06 y 08.
- Espacio: nuestra ronda generó cerca de 2,3 GB de archivos de trabajo.

## 2. Carpetas

```text
meu-projeto/
├── prompts/      um .txt por pedido
├── ferramentas/  regras.txt e o script que roda
└── demos/        uma pasta por resultado
```

## 3. Las reglas de la ronda

Escribe `ferramentas/regras.txt` con lo que vale para todos los pedidos:

- trabajar solo en la carpeta del pedido, sin publicar ni borrar nada fuera de ella;
- crear todo original, sin marcas ni personajes de terceros;
- entregar `demo.mp4` en 1920x1080 con sonido, `capa.jpg` y `NOTAS.md`;
- extraer cuadros del video, mirarlos y corregir antes de terminar.

La última regla es la más importante: obliga a la IA a ver lo que hizo.

## 4. Ejecutar un pedido

```bash
codex exec --skip-git-repo-check -m gpt-6.3-astra -c model_reasoning_effort='"xhigh"' \
  -C demos/07-console "$(cat prompts/07-console.txt ferramentas/regras.txt)" < /dev/null
```

Empieza por uno solo. Revisa el video antes de lanzar los demás.

## 5. Ejecutar el resto

Dos a la vez, con límite de tiempo y de memoria, y parada cuando la cuota llegue al tope que elijas. Mira `ferramentas/lote.sh`.

## 6. Revisar

| Prueba | Pasa cuando |
|---|---|
| `ffprobe demos/<pedido>/demo.mp4` | 1920x1080, con pista de audio |
| hoja con 12 cuadros del video | ninguna pantalla vacía ni texto cortado |
| juego o sitio servido desde una copia nueva | se abre sin errores en la consola |

## 7. Ajustar

Usa el segundo pedido de `kit/PEDIDOS.md`, un ajuste a la vez, y repite el paso 6.
