# 10 Criative Astra 6.3 · Un texto se convierte en juego, película o sitio web

[![Un texto se convierte en un mundo: diez resultados de GPT-6.3 Astra](guia/assets/banner-es.jpg)](https://inematds.github.io/10-criative-astra63/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Diez pedidos listos para que GPT-6.3 Astra, la IA de OpenAI, cree un juego, una película, un dibujo, un sitio web o una escena en 3D. Sirve para quien tiene la idea y no sabe programar ni animar. Ejecutamos los diez y guardamos el resultado de cada uno: todos tienen video, y cuatro se abren en el navegador. Cada pedido incluye una idea de uso con un cliente, una prueba para comprobarlo y un segundo pedido de ajuste. Para usarlos, necesitas Codex con GPT-6.3 Astra; tres de los pedidos usan también Blender, que es gratuito.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/10-criative-astra63/guia/es/**

Abrir en el navegador: [carrera](https://inematds.github.io/10-criative-astra63/demos/01-corrida/) · [sitio web](https://inematds.github.io/10-criative-astra63/demos/05-site/) · [consola](https://inematds.github.io/10-criative-astra63/demos/07-console/) · [casa](https://inematds.github.io/10-criative-astra63/demos/10-casa/)

🎬 Video: https://www.youtube.com/watch?v=UEtRI4R38qs

## Empieza por aquí

Abre [`kit/PEDIDOS.md`](kit/PEDIDOS.md), copia un pedido y pégalo en Codex, en una carpeta vacía. Cambia el tema por el tuyo. Los textos exactos de nuestra prueba están en `prompts/` y se ejecutaron junto con `ferramentas/regras.txt`; los del kit se adaptaron para tu imagen y tu nombre.

## Cuánto cuesta

La guía y el kit son gratis, y ver los resultados no cuesta nada. Para crear el tuyo, necesitas Codex, con una cuenta de OpenAI que dé acceso al modelo indicado. Cada instrucción consume el límite de tu plan. El kit no usa clave de API. Revisa el precio en el sitio oficial.

- **🧠 IA:** Codex escribe el código, arma el juego, la película o el sitio, revisa y corrige. Todo eso consume el límite de tu plan.
- **⚙️ Programa, sin IA:** Blender, gratuito, hace el 3D de las instrucciones 2, 6 y 8. Los juegos y sitios listos se abren en el navegador. Eso no consume IA.

## Qué incluye el kit

Este kit te ayuda a convertir tu idea en un juego, una película, un dibujo, un sitio web o una escena en 3D con Codex, a partir de diez instrucciones listas para copiar y del resultado de cada una en nuestras pruebas. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Las 10 instrucciones para copiar (en portugués)](kit/PEDIDOS.md)**: le piden a la IA que cree un juego, una película, un dibujo, un sitio web o una escena en 3D. Cambia el tema por el tuyo y pega la instrucción en Codex.
- **[Ficha de cada instrucción](prompts/ficha.json)**: indica el nivel de razonamiento, qué archivos adjuntar, una idea de uso con clientes y una prueba para revisar el resultado.
- **[Segunda instrucción de ajuste (en portugués)](kit/PEDIDOS.md)**: pide un ajuste al primer resultado, como hacer que los rivales vayan más lento en el juego o que la voz hable más despacio en el video.
- **[Dos juegos para usar en el navegador](demos/01-corrida)**: incluyen una carrera que pasa a 2D en plena vuelta y una casa junto al mar para explorar, ambos con su código.
- **[Dos sitios web en 3D](demos/07-console)**: incluyen un sitio de entregas y una consola que se desarma en piezas y tiene dos minijuegos, ambos con su código.
- **[Seis resultados en video](demos/02-massinha/video.mp4)**: muestran animación con plastilina, un lanzamiento, comedia, una habitación en 3D, el Antiguo Egipto y pixel art en videos de 21 a 45 segundos.

**Qué más incluye**

- **[Textos exactos de las pruebas](prompts)**: conservan las diez instrucciones tal como las probamos, antes de adaptarlas para que uses tu nombre y tu imagen.
- **[Notas de cada resultado (en portugués)](demos/01-corrida/NOTAS.md)**: explican qué se creó con cada instrucción y cómo abrir o volver a crear el resultado.
- **[Tiempos medidos](medidas.json)**: muestran cuántos minutos tardó cada instrucción en nuestra computadora y qué nivel de razonamiento usamos.
- **[Playbook](PLAYBOOK.es.md)**: te guía para repetir las pruebas desde cero e incluye los programas, las carpetas, las reglas y los pasos para revisar y ajustar los resultados.
- **[Scripts de las pruebas](ferramentas)**: ejecutan las instrucciones en Codex y suman los tiempos. Los preparamos para nuestra computadora, así que tendrás que adaptarlos a la tuya.

## El proceso, de principio a fin

| # | Paso | Comando | Quién lo hace |
|---|---|---|---|
| 1 | Elegir el pedido y cambiar el tema | abrir `kit/PEDIDOS.md` | 🧠 tú |
| 2 | Ejecutar un pedido | `ferramentas/roda.sh 01-corrida xhigh` | 🤖 Codex |
| 3 | Ejecutar los que faltan, de dos en dos, con parada al 85% de la cuota | `ferramentas/lote.sh` | ⚙️ script |
| 4 | Mirar los fotogramas del video y leer `NOTAS.md` | abrir `demos/<pedido>/` | 🧠 tú |
| 5 | Pedir el ajuste | segundo pedido, en `kit/PEDIDOS.md` | 🧠 tú · 🤖 Codex |
| 6 | Sumar los tiempos | `python3 ferramentas/resumo.py` | ⚙️ script |
| 7 | Generar los pedidos para copiar | `python3 ferramentas/kit.py` | ⚙️ script |

Los scripts y `ferramentas/regras.txt` usan rutas y programas de la máquina de INEMA (voz local, cola de la tarjeta gráfica). En otra computadora, ajústalos o pega solo el pedido.

## Qué hay en la carpeta

| Carpeta | Qué contiene |
|---|---|
| `kit/` | los diez pedidos para copiar, con uso, prueba y ajuste |
| `prompts/` | los textos exactos de nuestra prueba y la ficha |
| `demos/` | código, portada, video y notas de cada resultado |
| `medidas.json` | tiempo y nivel de razonamiento de cada ejecución |
| `PLAYBOOK.md` | cómo repetir toda la ronda desde cero |

Para jugar en tu computadora: `python3 -m http.server 8000` en la raíz y abre `http://localhost:8000/demos/01-corrida/`.

Proyectos y cursos gratuitos: https://inema.club
