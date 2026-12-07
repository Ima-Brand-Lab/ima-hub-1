# Estratégia de gerenciamento de contexto (candidata)

## Base de evidência (verificada em 06/12/2026)
- **Chroma, "Context Rot"** (18 modelos, tarefas simples): desempenho cai com a entrada mais longa; distratores próximos ao assunto pioram; contexto focado supera contexto completo no LongMemEval. Limites: tarefas sintéticas, mede **tamanho da entrada**, não "tempo de sessão" nem compactação; relatório de empresa que vende busca.
- **Docs do Claude Code (best-practices):** auto-compactação antes de encher; janela de ~1M tokens na maioria dos modelos atuais, "ficar sem contexto é raro", mas contexto focado dá respostas melhores e custa menos; `/clear` entre tarefas não relacionadas; `/compact <foco>` aceita instruções do que manter; após duas correções falhas, `/clear` + prompt novo é melhor que a terceira correção; sessão ociosa >200K é compactada antes do cache (~1 h) expirar; `/compact` em sessão longa é uma requisição grande; reviewer em subagente fresco ajuda por não ter visto o raciocínio; subagentes custam tokens; worktrees isolam trabalho paralelo.
- **Codex:** a página inicial da documentação (learn.chatgpt.com/docs) só traz títulos; o comportamento de compactação/retomada **não foi verificado**. Pendência: ler `/codex/agent-configuration/agents-md` e `/subagents`.

## Veredito sobre as alegações do vídeo B
| Alegação | Veredito |
|---|---|
| Mais contexto ruim → pior desempenho | **Apoiada** em direção (Chroma), mas pelo conteúdo/ruído, não por tempo |
| "Compactar não resolve" | **Parcial.** Compactação mantém bom e ruim (correto em tese), mas `/compact <foco>` e `/rewind` permitem curar; não é "nunca funciona" |
| `/clear` + handoff economiza tokens | **Plausível e alinhada à doc** (contexto focado custa menos). Ganho **não medido** aqui |
| Handoff com objetivo, estado, erros e acertos | **Boa prática;** este Hub acrescenta verificação (hash, Git) e rótulos |
Nada disto foi medido em experimento próprio (ver `../../../08-Homologacao/inteligencia-operacional/TESTES.md`).

## Decisão: A–E (não use tempo nem % fixo como único critério)
Sinais: S1 mudança de fase · S2 erro repetido (≥2 correções sem diagnóstico) · S3 instrução/decisão perdida ou esquecida · S4 qualidade caindo (reabre o que estava aprovado, repete perguntas) · S5 instruções conflitantes · S6 próxima etapa é de natureza diferente · S7 custo de retomada alto (muito estado não persistido) · S8 ocupação de contexto (se visível, `/context`) · S9 créditos/limite próximos · S10 necessidade de ferramenta/modelo que esta plataforma não tem.

| Recomendação | Quando |
|---|---|
| **A. Continuar** | Mesma fase, sem S2–S5, S7 alto (muito não salvo) ou próxima etapa depende do contexto vivo. Salvar `ESTADO.md` mesmo assim |
| **B. Compactar** (`/compact` com foco explícito: decisões, arquivos, comando de teste) | Mesma fase, contexto ruidoso por saída de ferramentas, S3 ausente, sem S2/S5. Depois conferir se decisões aprovadas continuam presentes |
| **C. Handoff + nova sessão** | S1, S2, S3, S4 ou S5; ou S8 alto com troca de assunto. Exige `handoff_check.py validar` OK antes de limpar |
| **D. Outro agente** | Etapa de revisão independente (auditor sem o raciocínio), ou papel especializado; só se ganho > custo de retomada |
| **E. Outra plataforma** | S9 ou S10; ou revisão cruzada Claude↔Codex. Handoff obrigatório; um dono de escrita |

Regra de desempate: na dúvida entre B e C, C se houver decisão aprovada em risco; senão B.

## Antes de limpar a sessão (checklist)
1. Handoff salvo e validado. 2. Trabalho não persistido gravado ou descartado de propósito (`git status` limpo ou listado). 3. Decisões aprovadas conferidas no arquivo. 4. Só então `/clear` (feito pelo humano; nunca automático).

## Leitura e carga progressiva
Índice → ficha da skill → corpo só quando usar. Máximo de uma skill principal + complementares por etapa. Não reler arquivo já lido sem mudança (hash). Saídas longas resumidas em arquivo, não coladas na conversa.
