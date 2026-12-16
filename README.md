# Painel de contratos e atas de registro de preços

Painel do Núcleo de Governança Institucional (NGI) da Fundação Florestal para acompanhar vencimentos de contratos e atas: vigentes, vencidos por ano, vencimentos do mês e dos próximos 3 meses, pendências de cadastro e prazos de prorrogação.

## Dados publicados

`index.html` e `dados.json` trazem os contratos e atas cadastrados no Notion do NGI (número, empresa, objeto, valores, gestor, fiscal, processo SEI, situação e datas). O repositório é público.

## Como usar

Abra `index.html` (ou a página publicada no GitHub Pages). A página é autônoma: os dados vão embutidos nela, sem depender do Notion.

Dentro do Claude, o painel lê o Notion ao vivo e o botão "Exportar dados" gera um novo `dados.json`.

## Como atualizar

1. Abra o painel no Claude e clique em "Exportar dados".
2. Envie o `dados.json` ao Claude, ou rode: `python3 tools/build.py dados.json .`

O script `tools/build.py` embute o `dados.json` no modelo `tools/index.template.html` e gera o `index.html`.
