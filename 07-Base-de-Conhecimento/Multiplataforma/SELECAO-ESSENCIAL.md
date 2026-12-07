# Seleção essencial para o Codex: desenvolvimento web IMÃ (05/12/2026)

Estados: **testado** (ferramenta rodou aqui) · **descoberto** (o Codex lista; comportamento não testado) · **escrito** (instrução sem teste) · **nativo** (vem no Codex instalado; não comparado) · **falta** · **requer autorização**.

| Capacidade | O que usar no Codex | Estado |
|---|---|---|
| Direção criativa, design editorial, tipografia, composição, UX/UI, conversão | `ima-metodo-web` + `references/padroes.md` + craft-floor (Impeccable) | descoberto |
| Segunda opinião de estética | `frontend-design`, só por chamada `$frontend-design` | portada, fora da lista automática |
| Motion e microinterações | `ima-metodo-web`, `ui-animation`, `emil-design-eng` | descoberto |
| Revisão de interface e acessibilidade | `web-design-guidelines` (cópia fixada), `ima-qa-web` | descoberto |
| Design systems e componentes | contrato `docs/SISTEMA-VISUAL.md` | escrito |
| Tailwind CSS | sem skill dedicada; opção por demanda (o site da IMÃ não usou) | falta, se um projeto pedir |
| shadcn / React | skill `shadcn` do acervo, só em projeto React | não portada |
| HTML, CSS, JavaScript | capacidade do modelo + padrões | não medido |
| Responsividade fluida | `padroes.md` + `auditar_pagina.mjs` | ferramenta testada |
| Inspeção no navegador | navegador do Codex (`browser@openai-bundled`) | nativo |
| Playwright e comparação visual | bibliotecas do runtime do Codex + `comparar_visual.mjs` | testado |
| Corte de texto e cobertura | `testar_encaixe.mjs` | testado com defeitos plantados |
| Chrome DevTools | MCP 1.15.0 desligado em `.codex/config.toml` | requer autorização |
| Lighthouse, axe-core | cópia isolada deste PC; instalar por projeto | requer autorização |
| SEO, GEO, AEO | `ima-qa-web` §6 e `padroes.md` | escrito; checagem básica testada |
| Analytics, pixels, LGPD, pop-up, painel, autenticação | `ima-rastreamento-privacidade` | escrito |
| Segurança web | `ima-qa-web` §7; plugins de segurança do Codex não avaliados | escrito |
| Publicação, DNS, SSL, backup, rollback | `ima-publicacao-web` | escrito |
| Git | `git` local; `gh` ausente; remoto privado não criado | falta o remoto |
| PSD como referência, ativos, Photoshop | `ima-referencias-psd`, `psd_inspecionar.py`, `psd_exportar.py`; Photoshop 2026 por script | extrator testado em PSD fictício |
| Imagem e mídia | `imagegen` nativo; conectores de mídia do Claude não portados | nativo; geração paga só a pedido |
| Documentos e PDF | plugins nativos do Codex | nativo |
| ClickUp, Drive | Drive instalado no Codex; ClickUp não instalado | requer autorização |
| Revisão independente | agente `revisor-visual` | descoberto |
| Continuidade Claude ⇄ Codex | `ima-continuidade`, `AGENTS.md` + `CLAUDE.md` | `AGENTS.md` carregado; troca real não testada |

## Fora do comando padrão (reserva, não descarte)
Estilos concorrentes de direção de arte, Taste, Impeccable e as demais skills criativas ficam disponíveis por projeto: `../../11-Distribuicao/pacotes/codex-web-v0.1/SKILLS-E-RESERVA.md`. Vídeo, apresentação, marketing e social são outras frentes. Importação em bloco do acervo não é recomendada; superpowers segue com T3 e T4 suspensos.

## Outras capacidades do ambiente a levar depois
Vídeo e motion graphics (HyperFrames, Remotion) para peças de campanha; memórias de projeto dos clientes (converter em `docs/`); automação Adobe com trava contra documentos abertos; o fluxo de operação de `RENZO_OPERADOR_CRIATIVO_CODEX`, que já usa `AGENTS.md`.

Triagem do acervo inteiro: `CLASSIFICACAO-CODEX.md`.
