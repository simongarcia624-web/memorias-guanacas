#!/bin/bash
# Sube a la rama 'medios' lo nuevo de la carpeta del video. Uso: medios_subir.sh <video> "<mensaje>"
# Arma el commit sobre la punta de la rama sin traer historia ni archivos (un fetch/rebase en un clon parcial tarda minutos).
cd medios || exit 0
RAIZ=$PWD; URL=$(git remote get-url origin)
git add -A --sparse "$1" README.md 2>/dev/null
git commit -qm "$2" || exit 0
if ! git rev-parse -q --verify HEAD~1 >/dev/null; then git push -q origin HEAD:medios; exit $?; fi
git diff-tree -r --no-renames --raw HEAD~1 HEAD > /tmp/cambios_medios.txt
for i in 1 2 3 4 5 6 7 8; do
  T=$(mktemp -d); cd /tmp
  if timeout 90 git clone -q --depth 1 --filter=blob:none --no-checkout --branch medios "$URL" "$T/m"; then
    cd "$T/m"; echo "$RAIZ/.git/objects" > .git/objects/info/alternates; git read-tree HEAD
    while IFS=$'\t' read -r meta ruta; do
      set -- $meta; modo=$2; h=$4; est=$5
      if [ "$est" = D ]; then git update-index --force-remove "$ruta"; continue; fi
      if [ "$(basename "$ruta")" = fuentes.json ] && git show "HEAD:$ruta" > /tmp/f_a.json 2>/dev/null; then   # dos pedidos a la vez: se juntan
        git -C "$RAIZ" show "$h" > /tmp/f_b.json
        python3 -c "import json;a=json.load(open('/tmp/f_a.json'));a.update(json.load(open('/tmp/f_b.json')));json.dump(a,open('/tmp/f_c.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)" && h=$(git hash-object -w /tmp/f_c.json)
      fi
      git update-index --add --cacheinfo "$modo,$h,$ruta"
    done < /tmp/cambios_medios.txt
    A=$(git write-tree --missing-ok) && C=$(git commit-tree "$A" -p HEAD -m "$(git -C "$RAIZ" log -1 --format=%s)") \
      && timeout 300 git push -q origin "$C:refs/heads/medios" && exit 0
  fi
  sleep $((RANDOM % 6 + i * 2))
done
exit 1
