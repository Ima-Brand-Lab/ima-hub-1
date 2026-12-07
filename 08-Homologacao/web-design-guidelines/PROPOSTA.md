# Proposta: atualizar `web-design-guidelines` global de 1.0.0 para 1.1.0

**Estado: APLICADA em 2026-12-05 com autorização.** Cópia anterior: `antes-1.0.0-20261205-013238.zip`.

## Mudança exata
Pasta `%USERPROFILE%\.claude\skills\web-design-guidelines`:

| Arquivo | Hoje | Depois |
|---|---|---|
| `SKILL.md` | 1.0.0; baixa as regras de `main` no GitHub a cada uso (WebFetch) | 1.1.0; lê o arquivo local e manda não buscar na rede |
| `references/command.md` | não existe | regras fixadas no commit `434b7f9` |
| `lock.json` | não existe | procedência registrada |

## Conferências
| Item | Resultado |
|---|---|
| SHA-256 dos dois arquivos contra o `lock.json` da cópia | iguais |
| SHA-256 do `command.md` contra o declarado no `SKILL.md` | igual |
| Commit `434b7f91364665f2f733b310ec54809bf8f37937` existe no repositório oficial | sim (página consultada) |
| Licença | `web-interface-guidelines`: MIT. `agent-skills`: MIT citada só no README; a pasta da skill não tem LICENSE |
| `command.md` | sem links nem comandos de instalação/rede na busca feita |
| Comparação byte a byte com o arquivo oficial na internet | **feita em 2026-12-05**: idêntico (8055 bytes, SHA-256 d246b026…0234) |

Observação: o `SKILL.md` traz uma seção "Updating the Guidelines" com comandos `gh`/`curl` para quem mantém a skill; só devem ser usados a pedido.

## Origem
Cópia obtida em 2026-12-04 numa pasta de trabalho de projeto de cliente (apenas lida). Pacote: `web-design-guidelines-1.1.0.zip` com `.sha256`.

## Reverter
`aplicar` guarda a pasta atual antes; o backup `10-Arquivo/backups/instalacoes-globais-20261205-011207.zip` também a contém.
