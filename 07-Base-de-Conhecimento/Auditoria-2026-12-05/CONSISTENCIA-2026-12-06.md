# Conferência de consistência do Hub (06/12/2026)

Pedido do dono: achar instruções que se contradizem e onde o Ímã não aparece como deveria.

## Corrigido nesta rodada
1. `QUALITY-GATES.md` citava só Urban Garden e Flex ON como origem. Agora cita o Ímã (Gate A/B, `GATES_E_HANDOFF.md`) em G0, G1, G4, G7, G8, e registra que o Flex ON nasceu no ambiente Ímã. Decisão 31 em `DECISIONS.md`.
2. `PLAYBOOKS-CANDIDATOS.md` dizia G0–G8; os demais documentos dizem G0–G9. Alinhado.
3. Nomes "Gate A/Gate B" (entrega de marca) x "G0–G9" (portões gerais) explicados em `QUALITY-GATES.md`.

## Conflitos que dependem de decisão do dono (não alterados)
| # | Um documento diz | Outro diz | Efeito |
|---|---|---|---|
| A | `CLAUDE.md` (agora): commit, push e merge na `main` sem perguntar | skills de continuidade (`ima-continuidade`, pacotes codex-web e migration-kit): "commit quando o usuário pedir" | uma IA num projeto de cliente pode seguir a regra errada. Sugestão: a autorização do `CLAUDE.md` vale só para o `code-hub`; manter a regra dos pacotes nos projetos |
| B | `PROTOCOLO-HANDOFF-UNIVERSAL.md`: handoff em `<projeto>/docs/handoff/HANDOFF-<data>-v<N>.md` ou, em @JOBS, na pasta da demanda, "nunca no Hub", com `handoff_check.py` | `CLAUDE.md` (hoje): handoff em `12-Handoffs/<projeto>/` no Hub | dois lugares para o mesmo documento. Sugestão: handoff na pasta da demanda em @JOBS (também no Drive, não enche o PC) e `12-Handoffs` só com ponteiro/índice |
| C | `CLAUDE.md`: "somente leitura sobre tudo fora desta pasta" | a sessão do Hub fez deploy e edição do site da Casas MH, e há autorização de push | regra desatualizada; precisa dizer o que mudou (trabalho de demanda é autorizado pelo pedido do dono) |
| D | `AGENTS.md`: "Hub é biblioteca, trabalhe na pasta do projeto"; entregas nunca no Hub | `CLAUDE.md`: papel da sessão = gestor técnico do Hub | papéis diferentes; ok se ficar claro que `CLAUDE.md` é a sessão de gestão e `AGENTS.md` é para quem produz |
| E | `Multiplataforma/METODO-IMA-WEB.md` | `migration-kit.../method/ima/METODO-IMA-WEB.md` | (corrigido na conferência) mesmo texto: a cópia do kit é a exportação sem caminhos, com 2 linhas diferentes. Não precisa renomear; coloquei uma nota no topo da versão completa |
| F | `Cases/ima.md`: "não dá para atribuir a melhora à skill"; "quase não houve crítica visual no site" | dono: o Ímã foi o mais assertivo, com validação de marcas (2 de 3, duas vezes) e design/animação fortes | os registros foram escritos com cautela de auditoria; falta registrar a avaliação do dono como fator (agora na decisão 31) |
| G | Cases numerados: 01 Ímã, 02 Urban Garden, 04 Flex ON | nenhum índice marca qual é referência | agora `QUALITY-GATES.md` e decisão 31 indicam o Ímã |

## Não verificado
Não li os 54 arquivos inteiros: busquei por termos (casos, portões, commit, handoff, local de entrega). Contradições em textos que não usam esses termos podem existir.

## Aplicado em 06/12 (a pedido do dono)
A: autorização de publicação limitada ao `code-hub`; autoria vale para todos os repositórios. B: handoff segue o protocolo (pasta da demanda em @JOBS; `12-Handoffs` só quando não há pasta), com `12-Handoffs/INDICE.md`. C: regra de leitura reescrita. E: nota no estudo (sem renomear).
