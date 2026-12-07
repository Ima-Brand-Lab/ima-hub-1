# Compatibilidade e mecanismos de distribuição

> Dependências de plataforma e conta de `pptx`, `built-in-browser`, `chrome-browser` e `computer-use`: `08-Homologacao/HOMOLOGACOES.json`. Portabilidade geral: `MIGRATION-PLAN.md`.

Fontes consultadas em 2026-12-05: code.claude.com/docs (skills, plugins, marketplaces) e a página de skills do Codex (learn.chatgpt.com/docs/build-skills). Parte foi lida em resumo; revalidar antes de implantar.

## Claude Code
| Mecanismo | Local | Observação |
|---|---|---|
| Pessoal | `~/.claude/skills/<nome>/` | Vale em todos os projetos |
| Projeto | `<projeto>/.claude/skills/` | Carregada da pasta inicial até a raiz do repositório |
| Plugin | marketplace → `/plugin:skill` | Namespaced: convive com homônimas |
| Corporativa | gerenciada | Prevalece sobre todas |
| `--add-dir` | `.claude/skills` da pasta adicionada | Carrega skills; `additionalDirectories` nas settings não |

**Precedência para nomes iguais: corporativa > pessoal > projeto.** Ou seja, uma skill global **sobrepõe silenciosamente** a de projeto. Regras do Hub para impedir isso:
1. Nunca instalar como pessoal um nome que exista em algum projeto (`hub.py compat`).
2. Competência de projeto com variante própria recebe prefixo do projeto (ex.: `places-photoshop`).
3. Distribuição compartilhada preferencialmente por plugin local (namespace evita colisão).

Controles: `disable-model-invocation: true` (só manual); `user-invocable: false` (só o modelo); `skillOverrides` nas settings (`on`, `name-only`, `user-invocable-only`, `off`; não afeta skills de plugin); `allowed-tools` libera ferramentas sem pergunta enquanto a invocação vale.
Links simbólicos em pastas pessoal/projeto são seguidos, o que permite fonte canônica única.

## Codex
Locais: `<repo>/.agents/skills` (e pais), `~/.agents/skills`, `/etc/codex/skills`, embutidas. Formato comum: `SKILL.md` com `name` e `description`. Opcional `agents/openai.yaml` (`allow_implicit_invocation`). Campos como `allowed-tools` e `disable-model-invocation` são extensões do Claude: não assumir efeito no Codex.

Atualização 05/12: o Codex CLI 0.167 deste PC lista skills de `<projeto>/.agents/skills` e lê `AGENTS.md` e agentes `.codex/agents/*.toml` em projeto confiável (`08-Homologacao/codex-web/`). Continuidade: `07-Base-de-Conhecimento/Multiplataforma/CONTINUIDADE.md`.

## Portabilidade entre computadores e contas
- Caminhos atuais são deste PC (letras G:/H:/I: dependem do Google Drive for Desktop).
- Skills sincronizadas da conta claude.ai seguem a conta, não a máquina.
- Plugins precisam ser reinstalados por conta/máquina; MCPs exigem nova autenticação.
- Scripts: no Windows, verificar dependências de bash, symlink e caminhos Unix.

## Arquitetura de distribuição proposta (não aplicada)
| Classe | Mecanismo |
|---|---|
| A. Mestre global | poucas, em `~/.claude/skills` (link para `11-Distribuicao/mestre/`) ou plugin `hub-core` |
| B. Especializada | plugin por domínio (`hub-video`, `hub-web`, `hub-design`), habilitado por projeto |
| C. Exclusiva de projeto | `<projeto>/.claude/skills`, nome prefixado |
| D. Experimental | fora de qualquer pasta carregada; testada com `--add-dir` em sessão descartável |
| E. Arquivada | `10-Arquivo` como ZIP; ou `skillOverrides: off` antes de remover |

O Google Drive não é ideal como alvo de link para skills ativas (latência, arquivos sob demanda): para a classe A, considerar cópia local publicada pelo Hub com verificação por hash.
