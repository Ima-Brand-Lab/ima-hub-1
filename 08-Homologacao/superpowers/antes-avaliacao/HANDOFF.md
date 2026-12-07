# Handoff

## Onde paramos
Direcionamento V4 executado em 05/12/2026. Relatório consolidado: `RELATORIO-V4.md`. Decisões pendentes: `DECISIONS.md`. Nada além do Hub foi alterado nessa rodada.

## Candidato aberto
VoiceStudio avaliado por leitura (`08-Homologacao/voicestudio/AVALIACAO.md`). Kit pronto em `08-Homologacao/voicestudio/teste/PLANO.md`. Próximo: autorização para baixar ~9 GB em `D:\HOMOLOG_VOZ`.

## Frente nova: web performance
Auditoria das 31 práticas entregue (`08-Homologacao/web-performance/RELATORIO.md`). Nada instalado; site da Ímã intocado. Próximo: decisões 7 a 9 de `DECISIONS.md`.

## Retomar
1. Ler `CLAUDE.md`, `RELATORIO-V4.md`, `DECISIONS.md`.
2. Atualizar dados: `scan.py` → `usage_mcp.py` → `baseline.py` → `registries.py` → `build.py` → `report.py` (em `00-Gestao/tools`).
3. Painel é gerado: editar `00-Gestao/painel/template.html`, nunca `PAINEL.html`. Registros mestre: editar em `00-Gestao/data/`.

## Primeiro a fazer
Contenção das três skills aplicada em 05/12 (cópias em `08-Homologacao/investigacao-3-skills/antes-20261205-024422`). Falta: reiniciar sessões abertas e, em sessão nova, usar `design-taste-frontend` e confirmar que o fim da resposta não roda `gate.mjs`. HyperFrames 0.10.2 testado com vídeo fictício (ok); o primeiro uso pelo lançador baixa pacotes do npm.

## Cuidados
- Não tocar em `PLACES_OS`, `D:\PLACES_HOMOLOG` nem no perfil `places_homolog`.
- Flex ON é projeto ativo.
- `report.py` sobrescreve `INVENTORY-REPORT.md`.
- `10-Arquivo/baseline` e backups são referência: não editar.
