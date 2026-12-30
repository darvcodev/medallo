#!/bin/bash
# Publica dist/ de main en GitHub Pages: sube sólo esa carpeta a la rama gh-pages.
set -e
cd "$(dirname "$0")/.."
export GIT_INDEX_FILE="$(mktemp -d)/indice"
git read-tree main:dist
# Sin .nojekyll GitHub procesa los 13.000 archivos antes de publicarlos.
git update-index --add --cacheinfo "100644,$(git hash-object -w --stdin </dev/null),.nojekyll"
arbol=$(git write-tree); unset GIT_INDEX_FILE
git fetch -q origin gh-pages
commit=$(git commit-tree "$arbol" -p FETCH_HEAD -m "Medallo: dist/ de $(git rev-parse --short main)")
git push origin "${commit}:refs/heads/gh-pages"
