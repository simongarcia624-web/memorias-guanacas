#!/bin/bash
# Sube a la rama 'medios' lo nuevo de la carpeta del video. Uso: medios_subir.sh <video> "<mensaje>"
cd medios || exit 0
git add -A --sparse "$1" README.md 2>/dev/null
git commit -qm "$2" || exit 0
for i in 1 2 3 4 5 6; do
  git pull -q --rebase origin medios 2>/dev/null || true
  git push -q origin HEAD:medios && exit 0
  sleep $((i * 5))
done
exit 1
