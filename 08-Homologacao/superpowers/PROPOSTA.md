# Proposta: superpowers desligado por padrão, ligado só onde for pedido

**Estado: APLICADA em 2026-12-05, com autorização do usuário. Teste em sessão nova: APROVADO (captura de tela enviada pelo usuário: nenhuma skill `superpowers:*`; `design-superpowers:*` continua).** Cópia anterior: `settings.antes-20261205-012148.json`.

## Mudança exata
Arquivo: `%USERPROFILE%\.claude\settings.json`. Acrescentar (o `skillOverrides` atual permanece igual):

```json
"enabledPlugins": {
  "superpowers@inline": false,
  "superpowers@synced": false
},
"env": {
  "SUPERPOWERS_DISABLE_TELEMETRY": "1"
}
```
Versão completa do arquivo: `settings.proposto.json` (nesta pasta).

## Efeito esperado
- Sessões novas do Claude Code neste PC deixam de carregar as 15 skills `superpowers:*` e a injeção no início da sessão.
- `design-superpowers` é outro plugin e continua.
- Não afeta o chat do claude.ai, outros computadores nem projetos. Nada é desinstalado.
- Sessões já abertas continuam com o plugin.

## Religar em um projeto de desenvolvimento (quando você escolher um)
`<projeto>\.claude\settings.local.json`:
```json
{ "enabledPlugins": { "superpowers@inline": true, "superpowers@synced": true } }
```
Nenhum projeto será alterado agora.

## O que está confirmado e o que não está
| Ponto | Situação |
|---|---|
| Versão instalada 7.0.2, vinda do diretório de plugins da conta claude.ai | confirmado nos arquivos locais |
| `<nome>@synced: false` desliga plugin sincronizado (terminal, cowork, nuvem) | documentação oficial |
| No app desktop o identificador é `superpowers@inline` | **inferência** (pasta `plugins\data\superpowers-inline`); a documentação não descreve o app |
| `@inline: false` em arquivo de configurações desliga | documentação oficial |
| Projeto com `true` religa | regra geral de precedência; **não documentado** para `@inline` |
| `SUPERPOWERS_DISABLE_TELEMETRY` é lida pelo plugin | confirmado no código instalado (`skills/brainstorming/scripts/server.cjs`, linha 108) |

## Teste depois de aplicar
1. Abrir uma sessão nova em pasta vazia: não deve haver skills `superpowers:*` nem o aviso "You have superpowers".
2. Se continuar carregando: desligar pelo app (**+** > Plugins > Manage plugins). Se isso não existir para ele, desligar em claude.ai/customize/plugins, o que vale para **todos os computadores da conta** e impede religar por projeto.
3. Registrar o resultado aqui.

## Resultado do teste (2026-12-05)
Confirmado que a restrição funciona no app desktop. Não se sabe qual das duas chaves (`@inline` ou `@synced`) teve efeito. Não testados: religar por projeto e o desligamento do envio da versão (a variável é lida no código, sem medição de rede).

## Reverter
Remover as duas chaves acrescentadas, ou restaurar `.claude/settings.json` do backup `10-Arquivo/backups/instalacoes-globais-20261205-011207.zip`.

Fontes: code.claude.com/docs/en/plugins/loading.md e install.md (lidas em parte).
