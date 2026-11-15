import json, sys
sys.path.insert(0,'/home/user/tecnofix-identidad/herramientas')
from fixie_anim import render
c=json.load(open('fixie_linea.json'))
n=render([tuple(x) for x in c['linea']], c['duracion'], 30, 'public/fixie', escala=c['escala'], lienzo=tuple(c['lienzo']), origen=tuple(c['origen']))
print(n,'cuadros')
