# Diagnóstico da estrutura existente e lacunas (06/12/2026)

**Nível de leitura:** li por completo `CLAUDE.md`, `HANDOFF.md` (parte), `GUIA-START-DE-DEMANDA.md`, `AGENTS.md`, `QUALITY-GATES.md`, `CONTINUIDADE.md`, `CUSTOS.md`, `PROTOCOLO.md`, README, manifesto e skill de continuidade do Migration Kit, README do router, e a primeira parte (~9 KB de 47 KB) de `RELATORIO-AUDITORIA-INTELIGENCIA.md`. **Não reli** `EVALS-PLAN`, `ROLLBACK-PLAN`, `COMO-ESCOLHER-SKILLS`, `SECURITY-POLICY`, homologações; onde cito, é pelo que a auditoria de 05/12 e os guias já dizem. Nenhum arquivo existente foi alterado, exceto os ponteiros finais.
Observação: o repositório Git agora existe (`origin` = renzobreda/code-hub), contrariando a auditoria de 05/12 ("Hub não é repositório").

| # | Mecanismo | Classe | Evidência |
|---|---|---|---|
| 1 | Receber propostas | EXISTENTE, INCOMPLETO | `Submissoes/MODELO.md`, `TECHNOLOGY-BACKLOG.md`; sem fila, estados ou pontuação → agora `curadoria/candidates.json` |
| 2 | Investigar fonte original | EXISTENTE, NÃO VALIDADO | CLAUDE.md cita "Referência técnica externa" em `MODELO.md` (não relido) |
| 3 | Redundância | EXISTENTE, INCOMPLETO | `hub.py buscar` é busca textual; auditoria: sem uso comprovado em projetos |
| 4 | Comparar alternativas | EXISTENTE, NÃO VALIDADO | `AVALIACAO-10-REPOS.md`, `COMPARATIVO-AUDIOVISUAL.md`; sem padrão comum |
| 5 | Selecionar skills por demanda | EXISTENTE, INCOMPLETO | `COMO-ESCOLHER-SKILLS.md`, `router_prototype.py` (protótipo, log local); índice manual lido em 6/55 sessões |
| 6 | Selecionar modelo por complexidade | EXISTENTE, INCOMPLETO | só `CUSTOS.md` (Codex não medido) → `selecao/REGRAS-SELECAO.md` §2 |
| 7 | Orquestrar agentes | EXISTENTE, NÃO VALIDADO | playbooks "Coordenação de agentes", G7 → §3–4 das regras |
| 8 | Gerenciar contexto | **INEXISTENTE** | nenhum documento/critério; → `contexto/ESTRATEGIA-CONTEXTO.md` |
| 9 | Transferir entre sessões | EXISTENTE, INCOMPLETO | skill `ima-continuidade`; sem verificação nem rótulos → `handoff/` |
| 10 | Transferir Claude↔Codex | EXISTENTE, NÃO VALIDADO | `CONTINUIDADE.md` (teste de aceitação descrito, sem execução registrada aqui); `08-Homologacao/codex-web` existe, não reauditado |
| 11 | Controlar desperdício | **INEXISTENTE** | `EVALS-PLAN` é plano; Superpowers T3/T4 suspensos "até auditoria de eficiência" → `eficiencia/` |
| 12 | Registrar aprendizados | EXISTENTE, INCOMPLETO | `Submissoes/`; processo manual |
| 13 | Homologar | EXISTENTE, INCOMPLETO | `QUALITY-GATES.md` G0–G9 (candidatos), `HOMOLOGACOES.json`, 7 funcionais preliminares |
| 14 | Distribuir versões | EXISTENTE, NÃO VALIDADO | `11-Distribuicao/PROTOCOLO.md` (proposta), pacotes v0.1 |
| 15 | Desativar obsoletas | INEXISTENTE como rotina | só decisões pontuais; estados `obsoleto/substituido` agora no ciclo de curadoria |
| 16 | Memória em camadas | EXISTENTE, INCOMPLETO | cases/playbooks/projeto/ESTADO existem; separação explícita em 5 camadas não documentada → ver `MEMORIA-EM-CAMADAS.md` |
| 17 | Pontuação com critérios ponderados | INEXISTENTE | E1–E12 sem pesos → `curadoria/` |

## Relatório de lacunas (o que foi preenchido, o que não)
Preenchido em staging: 1, 8, 9 (verificação), 11, 15, 16 (documento), 17, seleção de modelo. **Não preenchido:** execução real dos cenários de teste (§TESTES), medição de consumo no Codex, leitura de docs oficiais do Codex, identificação da skill do vídeo A, integração com `hub.py`/`build.py`/painel, rollback testado em instalação real (não houve instalação).
