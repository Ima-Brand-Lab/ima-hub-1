# H1: revisão cega de página fictícia com 16 defeitos semeados (05/12/2026)

Uma execução por skill, subagente Sonnet, leitura estática, só os arquivos de regra de cada skill. Conta apenas o que foi apontado **com apoio nas regras**; o que o revisor viu "fora das regras" não conta. Defeitos semeados pela própria sessão do Hub (viés possível).

| Defeito | web-design-guidelines | frontend | impeccable |
|---|---|---|---|
| D01 imagem principal com lazy | sim | sim | sim |
| D02 imagens sem largura/altura | sim | sim | sim |
| D03 abaixo da dobra sem lazy | sim | sim | sim |
| D04 formato antigo / sem srcset | não | sim | sim |
| D05 script de terceiro bloqueante | não | sim (por extensão da regra) | sim |
| D06 fonte externa com 9 pesos | sim | sim | sim |
| D07 envio sem timeout | não | não | sim |
| D08 busca sem debounce | não | não | sim |
| D09 chamada duplicada | não | não | não |
| D10 chamadas em cascata | não | sim | não |
| D11 lista sem paginação | não | não | sim |
| D12 lista sem virtualização | sim | não | sim |
| D13 leitura e escrita de layout em laço | sim | sim | sim |
| D14 GIF pesado | sim | sim | sim |
| D15 faixa inserida no topo (CLS) | não | sim | sim |
| D16 reenvio com id novo | não | não | não |
| **Total** | **7** | **10** | **13** |

União das três: 14 de 16. Nenhuma por regra: D09 e D16. Falso positivo evidente: nenhum (a imagem correta passou); achados condicionais ("se for crítica", "se passar de 50 itens") exigem conferência.

Leitura: para revisar performance, usar `web-design-guidelines` junto com `optimize.md` e `harden.md` da Impeccable; `frontend` para medir e ordenar correções; acrescentar regra própria para D09 e D16.
