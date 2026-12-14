#!/bin/bash
set -eu
export XDG_CACHE_HOME="$PWD/trabalho/cache"
export TMPDIR="$PWD/trabalho"
export NVCC_PREPEND_FLAGS="-include $PWD/compat.h"
export PYTHONDONTWRITEBYTECODE=1
exec ~/projetos/wifi/scripts/fila-vaga gpu astra10 -- timeout -k 5 700 "$@"
