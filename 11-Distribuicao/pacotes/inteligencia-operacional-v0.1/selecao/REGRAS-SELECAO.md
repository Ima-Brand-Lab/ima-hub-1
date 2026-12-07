# Seleção de skills, modelos e agentes (candidata)

Base existente: `COMO-ESCOLHER-SKILLS.md`, `router/router_prototype.py` (somente leitura, manual), `CUSTOS.md`. Estas regras complementam; não criam segundo roteador.

## 1. Skills
1. Classifique a demanda (tipo, complexidade N0–N3, ferramentas exigidas). 2. `hub.py buscar` / router → candidatas. 3. Escolha **1 principal + no máximo 2 complementares por etapa**. 4. Carregue o corpo só ao usar. 5. Registre em `00_INICIO.md` e no handoff o que **realmente** usou e por quê. 6. Skill sem homologação: só com aviso e sem instalação global.
Proibido: ativar todas as skills de um assunto; instalar para "ver se ajuda".

## 2. Modelos (nível mais barato que resolve)
| Natureza da tarefa | Nível |
|---|---|
| Busca de arquivos, listagem, verificação mecânica, checagem de links | pequeno/barato (ex.: classe Haiku; subagente leitor) |
| Implementação rotineira com critério claro e teste | médio |
| Direção de arte, arquitetura, crítica, problema que falhou 2× | avançado |
| Revisão independente de entrega de risco | avançado, em sessão limpa (idealmente outro fornecedor) |
Subir de nível só após falha diagnosticada; descer quando a etapa vira rotina. Preços/limites mudam: conferir `CUSTOS.md` (Codex não medido).

## 3. Agentes e paralelismo
| Situação | Padrão |
|---|---|
| Tarefa curta ou dependente do contexto vivo | **um agente** |
| Partes independentes, arquivos disjuntos, saída ruidosa | **especializados em paralelo**, cada um com dono de arquivos |
| Cada etapa usa a anterior | **sequencial** |
| Entrega de risco (G5) | **revisão cruzada** por agente que não viu o raciocínio, só `SPEC`/briefing e o artefato |
| Muitos agentes ou subtarefas | **supervisor** só se houver ≥3 trabalhadores; ele integra, não produz |
| Falta ferramenta/limite | **transferência de plataforma** com handoff |
Não criar subagente "porque dá": cada um paga contexto novo e tokens próprios (doc do Claude Code).

## 4. Claude e Codex no mesmo projeto
- **Constructor** (escreve): um por vez por conjunto de arquivos; no Hub desta agência, a construção fica no Claude Code e o Codex recebe tarefas curtas (registro de 06/12).
- **Revisor**: lê, não escreve; devolve relatório com arquivo:linha.
- **Integrador**: humano ou o constructor, aplica correções após revisão.
- Concorrência: branches ou `git worktree` separados; merge por revisão; nunca os dois na mesma árvore.
- Padrão do vídeo A (Claude executa, Codex audita) = revisor independente; exige handoff para o auditor não perder o contexto. Hipótese: auditor com `SPEC` + handoff supera auditor sem eles; **não testado**.

## 5. Evidência de desempenho anterior
Consultar `eficiencia/LOG-EFICIENCIA.jsonl` (resultado aprovado por unidade de recurso). Sem dados: marcar "sem evidência" e não inventar preferência.
