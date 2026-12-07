# Claude Skills Hub

> Cópia portátil e somente leitura. Antes de tudo, leia `LEIA-ME-DESTA-COPIA.md` e `CONFIGURACAO-LOCAL.md`.

Catálogo e governança central das competências de IA do ambiente de trabalho. Local, sem serviços pagos: JSON + Python (biblioteca padrão) + HTML.

## Começar uma demanda
Leia `GUIA-START-DE-DEMANDA.md` (processos de início, Método IMA, playbooks e portões) e `COMO-ESCOLHER-SKILLS.md` (qual skill e referência usar em cada tipo de demanda). Para marca e identidade visual: `07-Base-de-Conhecimento/Playbooks/ENTREGA-DE-MARCA.md`.

## Uso rápido
- Ver tudo: abra `PAINEL.html`.
- Buscar: `python 00-Gestao/tools/hub.py buscar video`
- Ficha: `python 00-Gestao/tools/hub.py ficha pptx`
- Checar conflito de um projeto: `python 00-Gestao/tools/hub.py compat "<pasta do projeto>"`
- Atualizar: ver `CLAUDE.md`.

## Estrutura
| Pasta | Conteúdo |
|---|---|
| 00-Gestao | ferramentas, dados de varredura, painel |
| 01-Skills-Mestre | pessoais globais com uso registrado |
| 02-Skills-Especializadas | pessoais globais sem uso registrado |
| 03-Skills-de-Projetos | exclusivas de projeto/cliente |
| 04-Skills-de-Chat | sincronizadas da conta ou embutidas no app |
| 05-Skills-Externas | plugins, Codex, outros agentes, terceiros |
| 06-Skills-Proprietarias | autoria própria |
| 07-Base-de-Conhecimento | metodologias, referências, memórias, RAG |
| 08-Homologacao | fichas e evidências de homologação |
| 09-Quarentena | ZIPs inertes de terceiros |
| 10-Arquivo | achados só em ZIP/backup; backups do Hub |
| 11-Distribuicao | protocolo para os projetos e pacotes liberados |

As pastas 01–07 e 10 contêm `INDEX.md` com **ponteiros** para a fonte canônica. Nada foi movido nem duplicado nesta fase.
A classificação em 01/02 é automática (uso registrado nas sessões), não é um selo de qualidade.

## Documentos
`PROJECT-STATUS.md` · `HANDOFF.md` · `INVENTORY-REPORT.md` · `COMPATIBILITY.md` · `SECURITY-POLICY.md` · `DEPLOYMENT-PLAN.md` · `ROLLBACK-PLAN.md` · `CHANGELOG.md` · `11-Distribuicao/PROTOCOLO.md`

## Direcionamento V4
Além de skills, o Hub registra tecnologias, MCPs, agentes e cases. Comece por `07-Base-de-Conhecimento/INDICE-DE-AREAS.md` e pelo relatório `RELATORIO-V4.md`.
