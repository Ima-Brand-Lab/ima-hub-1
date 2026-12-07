# T0: religar e desligar o Superpowers por pasta

Autorizado pelo usuário em 05/12/2026 (somente T0). Complementa `AVALIACAO.md`, que não foi alterado.

**Resultado: aprovado no CLI embutido (Claude Code 2.1.335). Não testado em sessão do aplicativo desktop.**

Método: `claude.exe plugin list` em duas pastas temporárias locais (controle e teste), com `.claude/settings.local.json` só na de teste. Nenhuma sessão de modelo, download ou instalação.

| Configuração local da pasta | superpowers 7.0.2 |
|---|---|
| nenhuma (controle) | desligado |
| `superpowers@inline` e `@synced` = true | **carregado**; aviso de que o projeto sobrepõe o ajuste do usuário |
| só `@synced` = true | carregado |
| só `@inline` = true | desligado |
| arquivo removido | desligado |

- `~/.claude/settings.json`: mesmo SHA-256 antes e depois (prefixo `14518981f5b1c3fe`).
- A pasta de teste ficou sem arquivos. `design-superpowers` não foi afetado.
- Não conferido: se o executável registrou algo em arquivos internos do Claude.

## O que isso não prova
- Que o aplicativo desktop religa por projeto (lá o identificador `@inline` é inferência).
- Que o gancho de início de sessão injeta o texto numa sessão religada.
- Nada sobre qualidade, tokens ou tempo.

Para religar um projeto no futuro (com autorização), usar as duas chaves.
