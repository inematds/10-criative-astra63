# Falhas

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-12-14 | vídeo de 39 s saiu mudo nos primeiros 4 s (trecho de voz perdido no filter_complex do ffmpeg); quadros e volume pareciam normais | montar a voz em WAV próprio e comparar cada trecho com o original (`voz.py`) antes de entregar | infra |
