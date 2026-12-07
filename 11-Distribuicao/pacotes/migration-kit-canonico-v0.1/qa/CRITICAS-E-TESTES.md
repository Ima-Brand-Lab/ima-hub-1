# Dez críticas reais convertidas em regras e testes genéricos

Origem sanitizada: critérios do Método IMA, `ima-metodo-web`, `ima-qa-web`, `testar_encaixe.mjs`, `auditar_pagina.mjs`, `comparar_visual.mjs` e playbooks candidatos. Nenhum nome de cliente, caminho de projeto ou transcrição foi preservado.

| ID | Crítica observada | Regra reutilizável | Teste ou evidência | Aceite |
|---|---|---|---|---|
| C01 | Testes verdes deixam passar letra, acento ou número cortado | todo título e preço deve ser conferido com conteúdo real em cada viewport | `testar_encaixe.mjs` com alvos de títulos e números | zero cortes em 360, 390, 768, 1024 e 1440 |
| C02 | Elemento fixo cobre texto, link ou botão | elementos fixos precisam ser testados contra a primeira tela e alvos interativos | verificação de sobreposição com alvo marcado | nenhuma cobertura involuntária |
| C03 | Celular vira apenas desktop empilhado | composição, ordem, escala e ação principal devem ser decididas por viewport | capturas comparáveis e revisão de hierarquia | celular tem composição própria e ação legível |
| C04 | Todas as dobras repetem a mesma estrutura | cada dobra precisa de função e composição justificadas | checklist visual de repetição e evidência de decisão | nenhuma repetição decorativa sem função |
| C05 | Rótulo decorativo aparece acima de cada título | texto só entra quando orienta, informa ou cumpre o briefing | inspeção de conteúdo e hierarquia | rótulos redundantes removidos |
| C06 | Movimento existe sem função de produto ou narrativa | cada animação deve explicar comportamento, hierarquia ou transição | mapa de movimento com intenção, duração e curva | todo movimento tem função documentada |
| C07 | Foto ou ilustração genérica substitui material real | ativo deve ter origem, licença e relação com o assunto | inventário de referências e proveniência | ativo real ou substituto explicitamente identificado |
| C08 | Direção é multiplicada antes de aprovação | piloto e contrato visual devem preceder a expansão | portão de direção com decisão registrada | nenhuma multiplicação antes do aceite |
| C09 | Texto, depoimento, preço ou número é inventado | conteúdo pendente deve ser marcado e nunca apresentado como fato | varredura de conteúdo e revisão do briefing | zero afirmações sem fonte |
| C10 | Referência é tratada como moodboard sem inspeção visual | referência aprovada deve ser aberta, descrita e ligada a decisões | `REFERENCIAS.md`, capturas e contrato visual | cada decisão aponta para evidência ou fica pendente |

As regras são genéricas e podem ser aplicadas no Claude e no Codex. A existência do teste não comprova qualidade visual por si só. O aceite humano continua obrigatório para direção de arte.
