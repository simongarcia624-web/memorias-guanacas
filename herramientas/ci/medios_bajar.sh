#!/bin/bash
# Clona solo la carpeta del video desde la rama 'medios' (nunca la rama entera). Uso: medios_bajar.sh <video> [subcarpeta]
set -e
git config --global user.name "memorias-bot"; git config --global user.email "memorias-bot@users.noreply.github.com"
URL="https://x-access-token:${GH_TOKEN}@github.com/${GITHUB_REPOSITORY}"
if git ls-remote --exit-code --heads "$URL" medios >/dev/null 2>&1; then
  git clone -q --depth 1 --filter=blob:none --sparse --branch medios "$URL" medios
  cd medios && git sparse-checkout set "$1${2:+/$2}"
else
  mkdir -p medios && cd medios && git init -q -b medios && git remote add origin "$URL"
  echo "# Medios de Memorias Guanacas (voz, imágenes, archivo, renders). No clonar entera." > README.md
fi
