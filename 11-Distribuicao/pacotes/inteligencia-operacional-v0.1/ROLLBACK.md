# Rollback
O pacote é só staging na branch `staging/inteligencia-operacional`; nada foi instalado, ativado nem enviado a `main`.
- Descartar tudo: `git switch main` e `git branch -D staging/inteligencia-operacional` (só após o Renzo confirmar).
- Se já promovido: `git revert <commit>`; os arquivos novos estão isolados em `11-Distribuicao/pacotes/inteligencia-operacional-v0.1/` e `08-Homologacao/inteligencia-operacional/`, removíveis sem tocar no restante. Pontuais editados: `HANDOFF.md`, `CHANGELOG.md` (uma entrada cada).
- Conferir integridade: `MANIFEST.json` (sha256 de cada arquivo) com `python -I verificar_manifest.py`.
- Preservação: `python 00-Gestao/tools/preservar.py gravar` antes de promover (regra do CLAUDE.md).
