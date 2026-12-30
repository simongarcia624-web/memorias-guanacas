#!/bin/bash
# Mueve el pedido a pedidos/hechos/ en main. Uso: pedido_hecho.sh <ruta_pedido>
# Trae SOLO main: un 'git pull' a secas baja también la rama medios entera.
git config --global user.name "memorias-bot"; git config --global user.email "memorias-bot@users.noreply.github.com"
for i in 1 2 3 4 5 6; do
  timeout 60 git fetch -q --depth 1 origin +refs/heads/main:refs/remotes/origin/main && git reset -q --hard origin/main
  [ -f "$1" ] || exit 0
  mkdir -p pedidos/hechos; git mv -f "$1" pedidos/hechos/ && git commit -qm "Pedido hecho: $(basename "$1")"
  timeout 60 git push -q origin HEAD:main && exit 0; sleep $((i * 3))
done
exit 0
