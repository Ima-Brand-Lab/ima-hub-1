# Changelog

## Campanha do zero e Hub como porta única — 2026-12-07
- Novo `07-Base-de-Conhecimento/Playbooks/CAMPANHA-DO-ZERO.md` (candidato, não testado): gestão do Urban Garden (matriz, famílias, auditoria com nota, correção na origem) + execução do Ímã (referência por segmento, Gate A, ferramentas reais). Duas entradas: planejamento pronto ou do zero.
- `GUIA-START-DE-DEMANDA.md`, `COMO-ESCOLHER-SKILLS.md` e `PLAYBOOKS-CANDIDATOS.md` apontam para ele.
- `CLAUDE.md` global (autorizado pelo dono): site, landing, campanha e jobs de design/vídeo/apresentação apontam para `GUIA-START-DE-DEMANDA.md`; o índice da Clickeria virou só consulta. Backup do original em `10-Arquivo/backups/antes-campanha-20261207/`.

## Método Ímã v1.0 e referências por segmento — 2026-12-07
- Nova porta única `07-Base-de-Conhecimento/Marca/00_COMECE-AQUI.md` (fluxo de 7 passos), `modelos/` (briefing e prompt) e `referencias/` (índice + fichas: tech, jurídico, saúde, imobiliário, indústria, gastronomia, modelo de ficha). `CLAUDE.md` e `AGENTS.md` passam a apontar só para a porta; o padrão `ENTREGA-DE-MARCA.md` continua a fonte do conteúdo (sem duplicar).
- Auditoria do método Ímã: `07-Base-de-Conhecimento/Auditoria-IMA-2026-12-07/RELATORIO-METODO-IMA.md`.
- Fichas pesquisadas por busca em galerias; abrir os cases antes de usar. Teste em segmento fora de tech ainda pendente.

## Pasta 12-Handoffs — 2026-12-06
- Nova `12-Handoffs/` (uma subpasta por projeto, regras em `LEIAME.md`) e regra em `CLAUDE.md`: handoffs ficam no Hub, não no PC. Primeiro: `Casas-MH/2026-12-06_ajustes-pos-deploy.md`.

## Padrão de entrega de marca — 2026-12-06
- Novo `07-Base-de-Conhecimento/Playbooks/ENTREGA-DE-MARCA.md` e `ENTREGA-DE-MARCA-CHECKLIST.md`: padrão extraído das entregas Toca do Leão, Ímã Brand Lab, Sayfold, Crossread, Knurl e Flex ON, com diagnóstico do teste ruTHOR. Somente documentação; nada de cliente copiado.
- Nível mínimo do Gate A (`ENTREGA-DE-MARCA.md`, seção 11) e regra de reler o Hub a cada demanda.
- Instrução de finalização: entregas em `@JOBS`, fora do Hub; promoção ao Hub só com validação (`ENTREGA-DE-MARCA.md`, seção 10).
- `BRANDBOOK-ESTRUTURA-DE-REFERENCIA.md`: estrutura página por página de Crossread, Knurl, Sayfold A, Ímã Brand Lab e Toca do Leão, lida diretamente dos PDFs, com regras de acabamento. Instruções do Codex mandam abrir as referências.
- Escopo padrão = entrega completa, com módulos M1 a M8 e presets; `MODELO-INICIO-DE-DEMANDA.md` (registro de skills, agentes, referências, RAG, MCP, CLI).
- Guias `GUIA-START-DE-DEMANDA.md` e `COMO-ESCOLHER-SKILLS.md` criados; README e CLAUDE.md apontam para o padrão.

## Casas MH no ar — 2026-12-06
- Site publicado na Vercel (equipe do Renzo) com camada dinâmica, pop-up restaurado, leads via Apps Script na planilha e painel `/admin` (Upstash). Registro: `07-Base-de-Conhecimento/Multiplataforma/CASAS-MH-NO-AR-2026-12-06.md`. Nenhuma skill instalada; nada global alterado.

## Auditoria de inteligência operacional — 2026-12-05
- `RELATORIO-AUDITORIA-INTELIGENCIA.md` e `07-Base-de-Conhecimento/Auditoria-2026-12-05/inventario-instalado.csv`. Somente investigação; nada instalado, copiado em backup ou publicado.

## 0.9.1 — 2026-12-05 (fechamento da etapa Codex)
- `COMECE-AQUI.md`, `SKILLS-E-RESERVA.md`, `docs/RETORNO-AO-HUB.md` e `CASAS-MH-ABERTURA.md`.
- Instalador: skills concorrentes de direção de arte entram no Codex só por chamada explícita. Conferido por simulação; nada instalado.
- Cópias anteriores em `10-Arquivo/backups/antes-fechamento-codex-20261205/`.

## 0.9.0 — 2026-12-05 (multiplataforma: Codex, desenvolvimento web)
- Pacote candidato `11-Distribuicao/pacotes/codex-web-v0.1`: 6 skills (como `SKILL.modelo.md`), ferramentas de auditoria, encaixe, comparação e PSD, modelos de projeto e instalador.
- Estudo do Método IMÃ web; triagem do acervo (`00-Gestao/tools/classificar_codex.py`); seleção essencial, núcleo web, custos, continuidade.
- Testes em `D:\HUB_HOMOLOG_CODEX`; Photoshop usado por script em PSD fictício. Nada instalado nem baixado; instalações globais não alteradas.
- Cópias anteriores dos registros em `10-Arquivo/backups/antes-multiplataforma-20261205/`.

## Superpowers T0 — 2026-12-05
- T0 aprovado no CLI embutido, em pasta temporária; ajuste global inalterado. T3 e T4 suspensos. N0 a N3 como proposta transversal. Cópias anteriores em `10-Arquivo/backups/antes-t0-superpowers-20261205/`.

## 0.8.0 — 2026-12-05 (piloto web performance)
- Piloto autorizado em cópia do site da Ímã: três correções testadas; skills comparadas em página com defeitos semeados.
- Instalado Lighthouse 13.7.0 somente em `D:\HUB_PILOTO_WEBPERF` (fora do Hub e do Drive). Site original não alterado.
- Playbook 11, G9, E10, tecnologias e backlog atualizados. Cópias anteriores em `10-Arquivo/backups/antes-piloto-webperf-20261205/`.

## Preservação permanente e HyperFrames — 2026-12-05
- Nova ferramenta `00-Gestao/tools/preservar.py` (+ `preservar_config.json`); cópia local protegida em `D:\HUB_PRESERVACAO`; verificação e ensaio de restauração de arquivos aprovados (6.871 de 6.871). Primeira versão descartada por filtro excessivo.
- HyperFrames 0.10.2 e navegador preservados; status parcial; fontes locais testadas; causa do navegador que fica aberto identificada; testes restantes planejados.
- Novo `07-Base-de-Conhecimento/COMPARATIVO-AUDIOVISUAL.md`. Corrigida a informação sobre skills da conta nos ZIPs.
- Nada instalado nem baixado; nenhum original alterado.

## Teste de voz pt-BR — 2026-12-05
- Autorizado pelo usuário: ambiente instalado em `D:\HOMOLOG_VOZ`, VoxCPM2 e Supertonic-3 baixados, 15 áudios gerados. Resultado: `08-Homologacao/voicestudio/teste/RESULTADO.md`.

## Superpowers e Agent Browser — 2026-12-05
- Auditoria somente leitura; registro de tecnologias, backlog, evals E11/E12, playbook 12 candidato e decisões 10 a 12. Versões anteriores dos arquivos editados em `08-Homologacao/superpowers/antes-avaliacao/`.

## 0.7.3 — 2026-12-05 (teste do HyperFrames)
- 0.10.2 testada com vídeo fictício em ambiente isolado: criar, verificar e renderizar funcionam. Evidências em `08-Homologacao/hyperframes/evidencia/teste-0.10.2/`.

## 0.7.2 — 2026-12-05 (contenção)
- Aplicado com autorização: gancho removido de `design-taste-frontend`; HyperFrames fixado em 0.10.2; 4 variáveis em `settings.json`. Cópias e desfazer em `08-Homologacao/investigacao-3-skills/`.

## 0.7.1 — 2026-12-05 (voz)
- Kit de teste pt-BR em `08-Homologacao/voicestudio/teste/` (VoxCPM2 e Supertonic-3 direto, sem o VoiceStudio). Não executado; nada baixado.

## 0.7.0 — 2026-12-05 (web performance)
- Auditoria somente leitura da referência de 31 práticas: `08-Homologacao/web-performance/`.
- Playbook 11, portão G9, suíte E10 (candidatos); fluxo de referência externa em `Submissoes/MODELO.md`; ferramenta `comparar_referencia.py`.
- Tecnologias e backlog atualizados. Cópias anteriores em `10-Arquivo/backups/antes-webperf-20261205/`.
- Nada instalado; nenhum arquivo fora do Hub alterado.

## 0.6.1 — 2026-12-05
- VoiceStudio registrado como candidato (`em-investigacao`): `08-Homologacao/voicestudio/AVALIACAO.md`. Só leitura de páginas públicas; nada baixado nem instalado.

## 0.6.0 — 2026-12-05 (direcionamento V4)
- Homologação funcional preliminar de 7 skills; 4 registradas como dependentes de plataforma.
- Golden Baseline (retrato, comparação, backup novo verificado).
- Cases Ímã, Toque/Toca do Leão, Urban Garden e Flex ON; análise consultiva do Places OS.
- Registros mestre de tecnologias, MCPs, agentes e cases; backlog; portões; plano de evals; playbooks; migração; modelo de submissão.
- Auditoria das três skills com ressalva; contenção proposta, não aplicada.
- Remotion testado em ambiente isolado.
- Painel ampliado.

## 0.5.0 — 2026-12-05
- Lote 1 de homologação preparado (15 skills em uso): fichas, evidências e proposta em `08-Homologacao/lote-1/`. Nada homologado ainda.

## 0.4.0 — 2026-12-05
- Aplicado com autorização: plugin `remotion` desligado; `web-design-guidelines` global atualizada para 1.1.0 (regras conferidas byte a byte com o oficial).
- Teste em sessão nova aprovado: plugin `remotion` não carrega; as 14 `remotion-*` pessoais continuam.
- Catálogo e painel passam a marcar as skills de plugins desligados (`plugin-desativado`, 15 skills do superpowers).
- Corrigido `hub.py verificar`: acusava 3 falsas diferenças quando o nome de uma skill coincidia com o identificador de outra.

## 0.3.1 — 2026-12-05
- Propostas `remotion` e `web-design-guidelines` preparadas (não aplicadas). Corrigida a análise: o plugin `remotion` tem arquivos exclusivos.

## 0.3.0 — 2026-12-05
- `compare.py` e análise das 68 divergências; versões oficiais propostas (nada alterado nas instalações).

## 0.2.1 — 2026-12-05
- Restrição do `superpowers` testada em sessão nova: aprovada.

## 0.2.0 — 2026-12-05
- Primeira mudança fora do Hub (autorizada): `superpowers` desligado por padrão e telemetria do companion desativada em `~/.claude/settings.json`. Cópia anterior em `08-Homologacao/superpowers/settings.antes-20261205-012148.json`.

## 0.1.2 — 2026-12-05
- Proposta de restrição do `superpowers` preparada (não aplicada).

## 0.1.1 — 2026-12-05
- Backup das instalações globais gravado: `10-Arquivo/backups/instalacoes-globais-20261205-011207.zip`.
- `backup.py`: arquivos de tokens de design deixam de ser tratados como sensíveis.

## 0.1.0 — 2026-12-05
- Estrutura 00–11 criada.
- Ferramentas: `scan.py`, `usage_mcp.py`, `build.py`, `report.py`, `hub.py`, `backup.py`, `quarantine_meta.py`.
- Linha de base do catálogo (`SKILLS-REGISTRY.json`, `skills.lock.json`).
- Dez repositórios obtidos em quarentena e auditados estaticamente.
- Painel autocontido, documentação, políticas, planos e protocolo de integração.
- Correções na mesma data: leitura paralela na geração do catálogo; separação de caches de ferramentas; dados embutidos no painel.

## 2026-12-06 — Investigação Wan 2.2 (somente leitura/preparação)
Relatório e plano de pilotos em `08-Homologacao/wan22/`; pacote em `11-Distribuicao/pacotes/wan22-v0.1-staging` (adaptador em dry-run, contrato de cena, templates). Nada instalado, baixado ou gerado. Veredito provisório: EXPERIMENTAL.

## 2026-12-06
- Staging: pacote `inteligencia-operacional-v0.1` e relatório em `08-Homologacao/inteligencia-operacional/` (branch `staging/inteligencia-operacional`, sem promoção).
