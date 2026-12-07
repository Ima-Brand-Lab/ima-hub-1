# Memória em camadas

| Camada | Conteúdo | Onde | Quem grava | Promoção |
|---|---|---|---|---|
| 1 Canônica do Hub | métodos, regras universais, capacidades homologadas, aprendizados generalizáveis | repositório do Hub | só via Submissão validada pelo Renzo | — |
| 2 Projeto | briefing, identidade, referências, regras específicas, decisões aprovadas | `@JOBS/<demanda>/` ou repo do projeto (`docs/`) | agente do projeto | ao Hub só como ponteiro + lição sem dado de cliente |
| 3 Demanda | estado, entregas, pendências, erros, próximos passos | `docs/ESTADO.md`, `docs/handoff/` | emitente do handoff | consolidada ao fim; descartável após entrega |
| 4 Execução (temporária) | scratch, saídas de ferramenta, tentativas | pasta temporária / conversa | agente | nunca promovida; descartar |
| 5 Evidências | testes, logs **sanitizados**, imagens, relatórios, hashes | `docs/EVIDENCIAS.md`, `evidencias/` | quem testou | citadas por caminho+hash |

Regras: nem toda conversa vira memória; filtro de valor futuro (reutilizável? generalizável? verificado?). Nenhum dado de cliente na camada 1. Nenhuma credencial, token, cookie, segredo ou histórico de conversa em pacote distribuível (o validador de handoff bloqueia padrões comuns, não substitui revisão). A memória automática do Claude **não** é fonte de verdade: fato de projeto precisa estar em arquivo.
