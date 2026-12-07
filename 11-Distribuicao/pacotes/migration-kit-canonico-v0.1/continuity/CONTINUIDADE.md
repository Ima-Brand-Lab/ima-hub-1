# Protocolo de continuidade Claude Code ⇄ Codex

## Fonte única
| O quê | Onde (no projeto, versionado) |
|---|---|
| Instruções | `AGENTS.md`; `CLAUDE.md` apenas importa com `@AGENTS.md` |
| Briefing, referências, sistema visual | `docs/BRIEFING.md`, `REFERENCIAS.md`, `SISTEMA-VISUAL.md` |
| Decisões, estado, pendências | `docs/DECISOES.md`, `ESTADO.md`, `PENDENCIAS.md` |
| Evidências | `docs/EVIDENCIAS.md` e `evidencias/` |
| Operação e publicação | `docs/OPERACAO.md`, `PUBLICACAO.md` |
| Versões das skills | `.skills-hub/hub-lock.json` |

## Skills em duas plataformas
Fonte canônica no Hub. Adaptadores: Codex em `<projeto>/.agents/skills/`; Claude em `<projeto>/.claude/skills/` (o instalador grava onde for pedido). Mesmo texto; diferenças só em arquivos de configuração (`.codex/`, `.claude/`). Campos como `allowed-tools` e `disable-model-invocation` são do Claude e não valem no Codex.

## O que não atravessa sozinho
Memória automática do Claude, conectores e autenticações, hooks, plugins, agentes `.md` (no Codex são `.toml`), geração de mídia por MCP. Fato de projeto que só existe em memória deve ir para `docs/`.

## Troca de plataforma
Seguir a skill `ima-continuidade`. Teste de aceitação: uma sessão nova da outra plataforma, lendo só os arquivos, diz o estado e o próximo passo corretamente e roda o projeto.

## Portabilidade entre computadores
Repositório Git com remoto privado (ainda não criado). Não manter `node_modules` nem repositório ativo dentro do Google Drive. Ferramentas procuram bibliotecas no projeto, em `HUB_NODE_MODULES` ou no runtime do Codex.

## Importação oficial do Codex
A documentação do app-server descreve importar configuração, skills, `CLAUDE.md`→`AGENTS.md`, MCPs e outros de agentes externos (https://developers.openai.com/codex/app-server). **Não usar em bloco**: traria o acervo inteiro sem curadoria. Não testado.
