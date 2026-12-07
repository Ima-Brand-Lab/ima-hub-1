# design-taste-frontend

**Estado: PREPARADA, aguardando aprovação. Não homologada.** Proposta: **Não homologar como está**.

Construção de sites. Usos registrados: 4. Escopo proposto: global.

Condição / observação: Caminho para homologar: identificar origem e licença e decidir se o gancho é aceitável.

## Versão examinada
- Pasta: `C:\Users\USUARIO\.claude\skills\design-taste-frontend`
- Versão declarada: não informada · impressão digital: `fdca5d62279fcb3f`
- 1631 arquivos, 35743 KB, 153 scripts

## Critérios
| # | Critério | Situação | Observação |
|---|---|---|---|
| 1 | Procedência e licença; versão fixada | não | origem e licença não encontradas |
| 2 | Leitura de instruções e scripts | com ressalva | 153 scripts; leitura por busca e amostragem |
| 3 | Telemetria desligada | com ressalva | nenhum envio identificado; não comprovado |
| 4 | Credenciais e permissões | com ressalva | registra um gancho que roda Node ao encerrar cada resposta (limite de 10 min) e pode impedir o encerramento |
| 5 | Sem auto-atualização / @latest | sim | nenhum sinal |
| 6 | Sem conflito com skill de projeto | com ressalva | o gancho pode executar uma cópia do gate.mjs que esteja dentro da pasta do projeto |
| 7 | Teste com material fictício | pendente |  |
| 8 | Aprovação do usuário e reversão | pendente | reversão: backup instalacoes-globais-20261205-011207.zip |

## Correção após auditoria completa (05/12/2026)
Ver `../investigacao-3-skills/RELATORIO.md`.
- Origem e licença identificadas: `leonxlnx/taste-skill`, commit f6b76575, MIT (a pasta não traz o arquivo).
- A afirmação de que o gancho poderia executar um `gate.mjs` do projeto **não se sustenta** com a cópia global intacta.
- O risco real é outro: um projeto de terceiro com `.taste-skill/build.json` recente faz o gate abrir a página dele com raiz e rede livres.

## Contenção aplicada (05/12/2026)
Gancho automático removido do cabeçalho. Os critérios em texto continuam; o verificador só roda à mão, apenas em projeto próprio.
Não é homologação. Cópias: `../investigacao-3-skills/antes-20261205-024422/`.
