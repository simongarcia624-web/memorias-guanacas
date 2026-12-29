#!/bin/bash
# Baja SOLO los medios que usa una parte del render (según su plan.json). Uso: medios_parte.sh <video> <carpeta render|prueba> <desde> <hasta>
set -e
URL="https://x-access-token:${GH_TOKEN}@github.com/${GITHUB_REPOSITORY}"
git clone -q --depth 1 --filter=blob:none --no-checkout --branch medios "$URL" medios
cd medios; git sparse-checkout init --no-cone
echo "/$1/$2/plan.json" > .git/info/sparse-checkout; git checkout -q medios
python3 - "$1" "$2" "$3" "$4" >> .git/info/sparse-checkout <<'P'
import json, sys
v, c, a, b = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); d = json.load(open(f'{v}/{c}/plan.json')); s = set()
for t in d['plan']:
    if t['t1'] < a - 12 or t['t0'] > b + 2: continue
    for k in ('clip', 'img'):
        if t.get(k): s |= {f'/{v}/archivo/{t[k]}.*', f'/{v}/imagenes/{t[k]}.*', f'/{v}/animadas/{t[k]}.*'}
print('\n'.join(sorted(s)))
P
git sparse-checkout reapply || git read-tree -mu HEAD
