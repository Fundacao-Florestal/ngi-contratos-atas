# Contratos e atas NGI

Painel de acompanhamento de contratos e atas de registro de preços da Fundação Florestal, mantido pelo Núcleo de Governança Institucional (NGI).

## O que faz

- Duas visões: **Contratos** e **Atas de registro de preços**, cada uma com as abas Visão geral, lista, vencidos por ano, vencimentos dos próximos meses, pendências do NGI e atualização via planilha.
- Lê os dados das bases do Notion (Contratos e Atas) e atualiza o Notion a partir de uma planilha Excel.
- Ordenação por coluna e filtros por busca, área ou unidade, tipo (despesa ou receita), situação e prorrogação.

## Como funciona

O arquivo `index.html` é uma página única. Ela foi feita para rodar como artefato do Claude, que fornece a conexão com o Notion (`claude.use("mcp")`). Aberta fora do Claude, a página carrega, mas não consegue ler nem gravar no Notion. Este repositório guarda o código-fonte e o histórico de mudanças.

A página declara o acesso ao conector Notion com as ferramentas `notion-query-data-sources` e `notion-update-page`.

## Dados

Nenhum dado de contrato está neste repositório. Os dados ficam no Notion.
