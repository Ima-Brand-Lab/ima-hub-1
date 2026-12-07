# Protocolo de eficiência operacional (candidato)

## Desperdícios e controle
| Desperdício | Controle |
|---|---|
| Ler arquivo inteiro sem necessidade | índice/busca antes; ler faixa de linhas; não reler sem mudança |
| Skills em excesso | `REGRAS-SELECAO.md` §1 |
| Prompt repetitivo | virar arquivo (`SPEC`, handoff) e apontar |
| Agentes redundantes | só quando §3 justifica |
| Repetir teste sem diagnóstico | após 2 falhas: diagnosticar (ler erro, isolar) ou handoff; nunca terceira tentativa cega |
| Reprocessar entrega aprovada | G6/G7: sha256 da aprovada; mexer só no pedido |
| Modelo caro em tarefa simples | tabela de níveis |
| Sessão saturada | `ESTRATEGIA-CONTEXTO.md` |
| Relatório longo demais | máximo útil: decisão, evidência, próximo passo |

## Registro (`LOG-EFICIENCIA.jsonl`, uma linha por etapa)
Campos: `data, demanda, plataforma, modelo, agentes, skills, tentativas, tokens, tokens_tipo, creditos, creditos_tipo, tempo_s, custo_usd, custo_tipo, resultado, retrabalho, qualidade, aprovado_por`.
Regra: `*_tipo` ∈ `medido | estimado | desconhecido`. Desconhecido fica `null`, nunca zero. Fontes de medição: `/usage` e `/context` (Claude Code), painéis de uso da plataforma; não há medição no Codex ainda (`CUSTOS.md`).
Métrica principal: **recursos medidos ÷ entregas úteis aprovadas** (`eficiencia_report.py`). Entrega só conta se `aprovado_por` preenchido. Estimado nunca soma com medido.
Privacidade: sem conteúdo de cliente, sem prompts completos.
