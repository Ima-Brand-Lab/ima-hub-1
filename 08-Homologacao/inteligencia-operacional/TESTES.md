# Plano e status dos testes de homologação (06/12/2026)

**Orçamento declarado:** R$ 0 / zero consumo adicional pago. Nada que exija nova geração paga ou sessões longas de modelo foi executado. Limite por cenário quando autorizado: 1 projeto sintético (landing de café fictício, ≤6 etapas), ≤ 1 janela de uso por plataforma, 2 repetições no máximo, parar se o consumo exceder o combinado.

## Executado (mecânico, sem modelo, reproduzível)
`python -I tests/test_pacote.py` no pacote: 11 testes, todos aprovados (projeto sintético com Git temporário). Cobre: handoff válido; seção ausente; afirmação sem rótulo; segredo; hash divergente após edição (simula retomada em estado diferente); commit divergente; caminho absoluto/inexistente; próxima ação vazia; pontuação parcial sem faixa; bloqueio crítico; validação de `candidates.json`. Detalhe: `tests/RESULTADOS.md`. **Isto prova que o validador detecta falhas; não prova que um modelo retoma melhor com ele.**

## Cenários A–F (não executados: exigem sessões reais de modelo e consumo)
| Cenário | Status | Por quê / preparado |
|---|---|---|
| A contínua | NÃO EXECUTADO | exige sessão longa paga; roteiro: mesma tarefa de 6 etapas, plantar 3 decisões na etapa 1, perguntar por elas na etapa 6 |
| B com compactação | NÃO EXECUTADO | `/compact <foco>` na etapa 3; mesma checagem |
| C handoff + nova sessão | NÃO EXECUTADO | handoff validado + `RETOMADA.md`; mesma checagem |
| D Claude→Codex | NÃO EXECUTADO | exige Codex logado e plano não verificado; docs do Codex não confirmadas |
| E Codex→Claude | NÃO EXECUTADO | idem |
| F carga indiscriminada × progressiva | NÃO EXECUTADO | depende de medição de tokens (`/context`, `/usage`); no Codex não há medição |
Métricas a coletar em cada um: briefing preservado (0/1 por item), decisões retidas (n/3), integridade (sha256 antes/depois), erros, retrabalho, qualidade (nota humana), tempo, consumo (medido ou "n/d"), intervenções humanas. Registrar em `LOG-EFICIENCIA.jsonl`. **Nenhum resultado foi inventado.**
