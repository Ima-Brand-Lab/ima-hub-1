# Backup e rollback

## Situação desta fase
Nada fora do Hub foi alterado. Reverter a fase 1 = apagar o conteúdo desta pasta (decisão do usuário).
Backup das instalações globais **gravado em 2026-12-05** (autorizado pelo usuário): `10-Arquivo/backups/instalacoes-globais-20261205-011207.zip`, 3429 arquivos, SHA-256 no `.sha256` ao lado, conferido byte a byte. Fora dele: `__pycache__` e o ambiente Python `clickeria/python-gif-pptx-20261117` (`Lib`, `Scripts`), que precisa ser recriado se perdido. Repetir antes de novas mudanças se as instalações tiverem mudado.

## Mudanças aplicadas
- 2026-12-05, homologação do lote 1 e direcionamento V4: apenas registros dentro do Hub; nada a reverter nas instalações.
- 2026-12-05, contenção das três skills **aplicada** (`design-taste-frontend/SKILL.md`, `hyperframes/scripts/plugin-cli.mjs`, `settings.json`). Desfazer: `python 08-Homologacao/investigacao-3-skills/contencao.py --desfazer "08-Homologacao/investigacao-3-skills/antes-20261205-024422"` (rodar na raiz do Hub) e abrir sessão nova. Restaura o `settings.json` inteiro: se ele tiver mudado depois, remover só as 4 variáveis à mão.
- 2026-12-05, plugin `remotion` desligado: restaurar `08-Homologacao/remotion/settings.antes-20261205-013238.json` sobre `settings.json` ou remover as chaves `remotion@*`.
- 2026-12-05, `web-design-guidelines` 1.1.0: voltar extraindo `08-Homologacao/web-design-guidelines/antes-1.0.0-20261205-013238.zip` sobre a pasta da skill (e renomear `references` e `lock.json`).
- 2026-12-05, `~/.claude/settings.json` (superpowers). Reverter: copiar `08-Homologacao/superpowers/settings.antes-20261205-012148.json` de volta sobre o arquivo, ou remover as chaves `enabledPlugins` e `env`.

## Backup
```
python 00-Gestao/tools/backup.py
python 00-Gestao/tools/backup.py --executar
```
Cobre `~/.claude/skills`, `~/.agents`, `~/.codex/skills`, `~/.claude/clickeria`, `CLAUDE.md` e `settings.json` globais. Exclui arquivos sensíveis, venvs e `node_modules`. Gera ZIP + SHA-256 em `10-Arquivo/backups`.
Não cobre: plugins e skills sincronizadas pela conta (reinstaláveis), nem projetos (cada projeto faz o seu antes de receber algo).
Já existe um backup anterior em `%USERPROFILE%\clickeria-skills-backup\2026-11-17`.

## Rollback (manual, nunca pelo painel)
1. Identificar a versão anterior em `skills.lock.json` / `00-Gestao/data/history.json`.
2. Conferir o SHA-256 do ZIP de backup.
3. Mover a pasta atual da skill para um nome `.antes-<data>` (não apagar).
4. Extrair do ZIP a versão anterior para o local original.
5. Rodar a atualização do catálogo e conferir o `tree_hash`.
Plugins: desabilitar primeiro, depois reinstalar na ref fixada. Ocultar sem remover: `skillOverrides`.
