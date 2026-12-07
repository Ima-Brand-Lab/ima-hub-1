# media-use

**Estado: PREPARADA, aguardando aprovação. Não homologada.** Proposta: **Não homologar como está**.

Mídia para vídeos. Usos registrados: 1. Escopo proposto: global.

Condição / observação: Mesmo caminho do hyperframes, mais regra explícita para geração paga.

## Versão examinada
- Pasta: `C:\Users\USUARIO\.claude\skills\media-use`
- Versão declarada: não informada · impressão digital: `6d57e6bfcfd2cfb6`
- 129 arquivos, 1974 KB, 81 scripts

## Critérios
| # | Critério | Situação | Observação |
|---|---|---|---|
| 1 | Procedência e licença; versão fixada | com ressalva | HeyGen; a pasta não traz licença |
| 2 | Leitura de instruções e scripts | com ressalva | 81 scripts; leitura por busca e amostragem |
| 3 | Telemetria desligada | não | mesmo aviso de uso do hyperframes |
| 4 | Credenciais e permissões | não | lê a credencial salva da HeyGen e chaves de serviços; usa APIs que podem ser pagas |
| 5 | Sem auto-atualização / @latest | não | mesma execução da versão mais nova do npm |
| 6 | Sem conflito com skill de projeto | sim |  |
| 7 | Teste com material fictício | pendente |  |
| 8 | Aprovação do usuário e reversão | pendente | reversão: backup instalacoes-globais-20261205-011207.zip |

## Correção após auditoria completa (05/12/2026)
Ver `../investigacao-3-skills/RELATORIO.md`.
- Origem e licença identificadas: `heygen-com/hyperframes`, commit 133965e4, Apache-2.0.
- A telemetria está **desligada hoje** por `telemetryEnabled=false` na configuração local (a ficha anterior só olhou variáveis).
- Confirmado: o lançador roda a versão mais nova do npm. Novo: `hyperframes usage` usa o login do Claude/Codex; a skill manda rodá-lo.

## Contenção aplicada (05/12/2026)
Usa o mesmo lançador fixado em 0.10.2 e as mesmas variáveis. Geração paga, login e `pip install` continuam exigindo autorização.
Não é homologação. Cópias: `../investigacao-3-skills/antes-20261205-024422/`.
