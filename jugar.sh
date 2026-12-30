#!/bin/bash
# Abre el juego en http://localhost:8000. Ctrl+C para cerrar.
cd "$(dirname "$0")"
(sleep 1; command -v open >/dev/null && open http://localhost:8000/) &
# http.server deja sólo 5 conexiones en cola: al pedir muchas cuadras a la vez, botaba algunas.
exec python3 -c '
import functools, http.server as h
h.ThreadingHTTPServer.request_queue_size = 256
h.ThreadingHTTPServer(("127.0.0.1", 8000), functools.partial(h.SimpleHTTPRequestHandler, directory="dist")).serve_forever()'
