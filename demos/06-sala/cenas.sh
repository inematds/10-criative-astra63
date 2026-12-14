#!/bin/bash
set -eu
bash fila.sh blender -b --factory-startup --python-exit-code 1 -P filme.py > "trabalho/${LOG:-cenas}.log" 2>&1 || { tail -22 "trabalho/${LOG:-cenas}.log"; exit 1; }
tail -10 "trabalho/${LOG:-cenas}.log"
