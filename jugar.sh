#!/bin/bash
# Abre el juego en http://localhost:8000. Ctrl+C para cerrar.
cd "$(dirname "$0")"
(sleep 1; command -v open >/dev/null && open http://localhost:8000/) &
exec python3 -m http.server --bind 127.0.0.1 --directory dist 8000
