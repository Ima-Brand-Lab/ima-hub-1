# Mapa de scripts próprios e dependências

Este mapa usa nomes lógicos para fontes de projetos. Scripts derivados de projetos ou de clientes não foram copiados para o pacote canônico.

## Scripts incluídos no pacote

| Script | Função | Dependências | Licença e distribuição | Estado |
|---|---|---|---|---|
| `scripts/ima-qa/auditar_pagina.mjs` | responsividade, acessibilidade, SEO, hosts externos e etiquetas | Node.js, navegador local, `axe-core` opcional e dependências locais | script próprio do pacote; licença independente não declarada | incluído |
| `scripts/ima-qa/comparar_visual.mjs` | comparação pixel a pixel com referência aprovada | Node.js, `pngjs`, `pixelmatch`, navegador local | script próprio; dependências de terceiros ficam no ambiente | incluído |
| `scripts/ima-qa/comum.mjs` | resolução de módulos locais sem instalação | Node.js e runtime já presente | script próprio; sem redistribuir runtime | incluído |
| `scripts/ima-qa/testar_encaixe.mjs` | corte de texto e sobreposição de elementos fixos | Node.js, `pngjs`, `pixelmatch`, navegador local | script próprio; dependências de terceiros não copiadas | incluído |
| `scripts/ima-qa/psd_exportar.py` | extração de referência e ativos de PSD em modo de leitura | Python 3, `psd-tools`, Pillow e ImageCms | script próprio; bibliotecas de terceiros permanecem dependências | incluído |
| `scripts/ima-qa/psd_inspecionar.py` | inventário de PSD/PSB com hash e relatório | Python 3, `psd-tools 1.27.0`, Pillow | script próprio; bibliotecas de terceiros permanecem dependências | incluído |

## Ferramentas do Hub mapeadas, sem cópia neste lote

| Família | Função | Dependências | Razão para permanecer na fonte |
|---|---|---|---|
| `00-Gestao/tools/scan.py` | varredura não destrutiva de competências | Python padrão | ferramenta de governança do Hub |
| `00-Gestao/tools/baseline.py` | retrato e comparação do ambiente | Python padrão, hashing e sondagem de versões | opera sobre o ambiente global |
| `00-Gestao/tools/preservar.py` | preservação, sanitização e ensaio de restauração | Python padrão, SQLite, gzip e sistema de arquivos | grava backups e exige revisão própria |
| `00-Gestao/tools/hub.py` | busca, ficha, compatibilidade e locks | Python padrão e registros do Hub | depende da árvore do Hub |
| `00-Gestao/tools/comparar_referencia.py` | comparação de termos e referências | Python padrão | ferramenta de catálogo |

## Renderização e motion derivados de projetos

| Família lógica | Dependências observadas | Estado |
|---|---|---|
| render de motion | Python, Pillow e módulos locais de composição | origem de projeto; hash e referência ficam na matriz, conteúdo não é copiado |
| render web | Python, Pillow, conteúdo local e módulos do projeto | origem de projeto; requer separação de dados antes da canonização |
| render audiovisual | Node, navegador, FFmpeg, Remotion ou HyperFrames conforme o projeto | adaptador futuro; nenhum runtime instalado pelo kit |

## Pesquisa e inteligência de mercado

`export_web.py`, `render.py` e `incorporar_pesquisa.py` usam Python padrão e dados `MARKET_*.json` do projeto. O procedimento é reutilizável, mas os dados e os caminhos de projeto ficam fora do pacote. A exportação canônica deve receber apenas o esquema, o validador e exemplos fictícios.

## Adobe

Scripts JSX e automações de Photoshop, Illustrator e InDesign foram mapeados como dependentes de aplicativo, licença, arquivos nativos e origem de projeto. Eles não foram copiados neste lote. O próximo adaptador deve transportar procedimento, parâmetros, pré-voo e rollback, com arquivo fictício e revisão de licença.

## Regra de distribuição

O pacote preserva os scripts próprios do IMA e referencia bibliotecas de terceiros por nome e versão. Ele não redistribui executáveis, `node_modules`, plugins, assets, fontes, runtimes ou conteúdo de terceiros sem autorização.
