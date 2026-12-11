#!/bin/bash
# Mueve el pedido a pedidos/hechos/ en main. Uso: pedido_hecho.sh <ruta_pedido>
git config --global user.name "memorias-bot"; git config --global user.email "memorias-bot@users.noreply.github.com"
mkdir -p pedidos/hechos && git mv "$1" pedidos/hechos/ && git commit -qm "Pedido hecho: $(basename "$1")" || exit 0
for i in 1 2 3 4 5; do git pull -q --rebase && git push -q && exit 0; sleep $((i * 4)); done
