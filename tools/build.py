#!/usr/bin/env python3
"""Gera index.html com os dados embutidos, a partir de dados.json.
Uso: python3 tools/build.py dados.json .
O dados.json é exportado pelo botão "Exportar dados" do painel aberto no Claude."""
import json, os, sys
aqui = os.path.dirname(os.path.abspath(__file__))
dados, saida = sys.argv[1], sys.argv[2]
d = json.load(open(dados, encoding='utf-8'))
txt = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
tpl = open(os.path.join(aqui, 'index.template.html'), encoding='utf-8').read()
marca = '<script id="dados-embutidos" type="application/json"></script>'
assert tpl.count(marca) == 1
html = tpl.replace(marca, '<script id="dados-embutidos" type="application/json">' + txt + '</script>')
open(os.path.join(saida, 'index.html'), 'w', encoding='utf-8').write(html)
json.dump(d, open(os.path.join(saida, 'dados.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('contratos', len(d['contratos']), 'atas', len(d['atas']))
