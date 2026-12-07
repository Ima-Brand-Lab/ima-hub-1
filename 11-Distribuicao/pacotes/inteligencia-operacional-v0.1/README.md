# Inteligência operacional v0.1 (staging, candidato)
Complementa o `migration-kit-canonico-v0.1` sem duplicá-lo. Não instala nada; não ativa skills.

| Pasta | Função |
|---|---|
| `handoff/` | protocolo universal, template, retomada, `handoff_check.py` |
| `contexto/` | estratégia A–E, memória em camadas |
| `selecao/` | regras de skills, modelos, agentes, Claude+Codex |
| `eficiencia/` | protocolo, log, relatório |
| `curadoria/` | pipeline, matriz, fila `candidates.json`, `curadoria.py` |
| `tests/` | 11 testes mecânicos |

## Integração proposta com o Migration Kit (para aprovação)
1. Adicionar ao `CANONICAL-MANIFEST.json` do próximo kit (v0.2) estes arquivos com hash, categoria `operations`.
2. `CLAUDE.md` e `AGENTS.md` do projeto ganham uma linha apontando para `handoff/PROTOCOLO-HANDOFF-UNIVERSAL.md` (mesma fonte; sem duplicar texto). Não aplicado.
3. A skill `ima-continuidade` passa a citar `handoff_check.py` ao encerrar. Não aplicado (alterar skill exige homologação).
4. `hub.py` ganha subcomando `curadoria` (não implementado); por ora o script roda isolado.
5. Identificadores existentes de capacidades preservados: o pacote não altera `SKILLS-REGISTRY.json`, `skills.lock.json` nem os manifestos de adaptador.
