#!/bin/bash
# Baja los datos de El Poblado, arma el piloto de Medellín y abre el juego.
#   bash medellin.sh                 con edificios de OpenStreetMap
#   bash medellin.sh --catastro      con los pisos de Catastro de Medellín (sólo para probar: licencia por confirmar)
set -e
cd "$(dirname "$0")"
PY=.venv/bin/python
[ -x "$PY" ] || python3 -m venv .venv
"$PY" -m pip install -q "shapely>=2" numpy scipy
"$PY" source/medellin/bajar.py "$@"
"$PY" source/medellin/generar.py
"$PY" source/versionar_modulos.py
bash jugar.sh
