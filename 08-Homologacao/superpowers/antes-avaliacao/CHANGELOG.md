# Changelog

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
