# Política de segurança

## Princípios
1. Menor privilégio: o Hub não concede permissões, não registra hooks e não instala nada.
2. Terceiros entram só por quarentena: commit fixado, ZIP com SHA-256, leitura estática, sem execução.
3. Nada de segredo no Hub: varredura e backup ignoram arquivos de credencial/token/cookie/.env/chaves; MCPs registrados só por nome, executável e host.
4. Sessões: apenas agregados (nome da skill × pasta). Nenhum texto de conversa é copiado.
5. Cliente: conteúdo confidencial permanece no projeto. O catálogo guarda caminho, nome e descrição.
6. **O próprio Hub é sensível**: o registro e o painel contêm caminhos com nomes de clientes. Não compartilhar a pasta inteira; distribuir apenas pacotes de `11-Distribuicao`.

## Critérios de homologação (todos obrigatórios)
| # | Critério |
|---|---|
| 1 | Procedência e licença verificadas; commit fixado |
| 2 | Leitura de SKILL.md, scripts, hooks, MCP, instaladores e dependências |
| 3 | Sem telemetria ligada por padrão, ou desligada e comprovada |
| 4 | Sem leitura de credenciais/cookies; `allowed-tools` justificado (concede uso sem pedir permissão enquanto a skill está ativa) |
| 5 | Sem auto-atualização; sem `npx -y …@latest` ou `curl \| bash` |
| 6 | Sem conflito de nome com skill de projeto (`hub.py compat`) |
| 7 | Teste em material fictício, com evidência salva em `08-Homologacao/<skill>/` |
| 8 | Aprovação explícita do usuário e plano de reversão |

## Homologação funcional não é certificação de segurança
Estado funcional e avaliação de segurança são registrados separadamente. As 7 homologações de 05/12 são **preliminares**, baseadas em leitura estática (em skills grandes, por busca e amostragem) e testes pontuais.

## Riscos ativos em acompanhamento (05/12/2026)
| Componente | Gravidade | Situação |
|---|---|---|
| Gancho de `design-taste-frontend` | alta, condicionada a projeto de terceiro | **contida em 05/12** (gancho removido); verificador manual só em projeto próprio |
| `hyperframes` / `media-use`: versão aberta do npm; `usage` usa login; gasto sem preço | alta / média | **parcialmente contida em 05/12** (versão 0.10.2, telemetria e instalações automáticas desligadas); `usage`, envio e gasto dependem de regra de uso |
| Remotion: biblioteca `ws` (negação de serviço) | alta segundo o npm; só com Studio exposto | não expor o Studio à rede |
| Ponte local do Flow (`srv.py`, Urban Garden): CORS com escrita | a revisar | usar só em localhost e durante a tarefa |
| Places OS: RS-01 a RS-06 | latentes | ver análise consultiva |

## Cópia de preservação
`D:\HUB_PRESERVACAO` contém históricos e memórias, com dados de clientes. Acesso restrito, sem criptografia, remoção de segredos apenas por padrões. Não sincronizar, não compartilhar, não anexar a chamados.

## Estados
`quarentena` → `em-homologacao` → `homologada` (escopo: global | especializada | projeto) → `descontinuada`/`arquivada`. `rejeitada` a qualquer momento.

## Pontos de atenção atuais
- `superpowers` 7.0.2 (mesma versão da cópia em quarentena) foi desligado por padrão em 2026-12-05 (testado); continua sem homologação registrada no Hub.
- A heurística de "sinais de risco" do catálogo é regex: indica o que revisar, não prova risco nem segurança.
- Os subagentes de auditoria leram por amostragem os repositórios grandes. Um deles relatou ter rodado por engano `rm -f /dev/null` no Git Bash durante uma comparação; `/dev/null` segue existindo e nada dos repositórios foi executado.
