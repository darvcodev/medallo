#!/bin/bash
# Baja los datos de El Poblado, arma el piloto de Medellín y abre el juego.
#   bash medellin.sh                 con edificios de OpenStreetMap
#   bash medellin.sh --catastro      con los pisos de Catastro de Medellín (sólo para probar: licencia por confirmar)
set -e
cd "$(dirname "$0")"
PY=.venv/bin/python
# Shapely 2.1 (orient_polygons) exige Python 3.10 o más, y el python3 que trae macOS es 3.9.
sirve() { "$1" -c 'import sys; sys.exit(sys.version_info < (3, 10))' 2>/dev/null; }
if ! sirve "$PY"; then
  for p in python3 python3.14 python3.13 python3.12 python3.11 python3.10 /opt/homebrew/bin/python3 /usr/local/bin/python3; do
    if sirve "$p"; then BASE=$p; break; fi
  done
  [ -n "$BASE" ] || { echo "Hace falta Python 3.10 o más nuevo (por ejemplo: brew install python)."; exit 1; }
  "$BASE" -m venv --clear .venv
fi
"$PY" -m pip install -q --disable-pip-version-check "shapely>=2.1" numpy scipy
"$PY" source/medellin/bajar.py "$@"
"$PY" source/medellin/generar.py
"$PY" source/versionar_modulos.py
bash jugar.sh
