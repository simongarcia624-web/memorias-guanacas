import tomas,json
from tomas import *
t=T['01_teleferico']
for i,x in enumerate(t):
    if x.get('img')=='g_binoculares': t[i]=A('t99_vista',31.5,x['frase'])
    if x.get('img')=='g_orquesta': t[i]=A('t99_plaza',25,x['frase'])
    if x.get('img')=='g_gondola_noche': t[i]=A('tel96',3,x['frase'],cy=1.0)
    if x.get('clip')=='t99_vista' and x['frase']=='Y uno miraba': t[i]=A('t99_vista',36,x['frase'])
armar_json()
