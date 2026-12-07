# Protocolo universal de handoff (v0.1, candidato)

Complementa `continuity/` do Migration Kit (que trata de `ESTADO/DECISOES/PENDENCIAS` dentro do projeto). Não o substitui: o handoff é o **instantâneo verificável** que cruza sessão, agente, plataforma, máquina ou conta.

## Princípios
1. **Estado, não resumo.** O handoff descreve o estado operacional conferível (arquivos, hashes, Git, testes), não "o que conversamos".
2. **Quatro rótulos obrigatórios** em cada afirmação relevante: `[CONFIRMADO]` (há evidência citada), `[HIPOTESE]`, `[PENDENTE]` (informação que falta), `[NAO-EXECUTADO]` (ação planejada, ainda não feita).
3. **Sem raciocínio interno.** Só decisões, justificativas úteis e evidências.
4. **Sem segredos nem dados de cliente** no canônico. Caminhos relativos ao projeto.
5. **Fornecedor-neutro.** O mesmo arquivo serve Claude↔Claude, Claude↔Codex, agente↔agente, máquina↔máquina, conta↔conta (esta só com autorização do Renzo).
6. **Salvar antes de limpar.** Nunca `/clear` (ou equivalente) sem rodar `handoff_check.py` com sucesso. Não executar `/clear` automaticamente.

## Onde fica
`<projeto>/docs/handoff/HANDOFF-<AAAA-MM-DD>-<hhmm>-v<N>.md` (histórico mantido) e cópia/ponteiro em `docs/ESTADO.md`. Para demandas de @JOBS: dentro da pasta da demanda, nunca no Hub.

## Quando gerar (ver `../contexto/ESTRATEGIA-CONTEXTO.md`)
Mudança de fase; troca de agente/plataforma/máquina/conta; erro repetido após diagnóstico; instruções conflitantes; antes de qualquer `/clear` ou encerramento; perto de limite de uso.

## Seções (todas obrigatórias; `n/a` é permitido com motivo)
Identificação · Objetivo · Decisões · Estado operacional · Aprendizados · Capacidades utilizadas · Continuidade · Fora do escopo/Não fazer. Modelo: `TEMPLATE-HANDOFF.md`.

## Fluxo
1. **Emitente** preenche o template a partir de arquivos reais (não de memória) e roda `python handoff_check.py validar <arquivo> --projeto <raiz>`.
2. O validador falha se: faltar seção/campo; houver afirmação sem rótulo; aparecer padrão de segredo; arquivo citado não existir ou hash divergir; commit Git declarado diferir do atual.
3. **Receptor** segue `RETOMADA.md` e roda `handoff_check.py retomar` (reconfere hashes e Git) antes de agir. Se divergir, diz antes de mexer.
4. **Escrita concorrente:** um dono por conjunto de arquivos (campo "Dono de escrita"). Claude e Codex nunca editam os mesmos arquivos ao mesmo tempo; usar branch ou worktree separados e integrar por revisão.
5. **Aprendizado generalizável** vai ao Hub só por Submissão validada pelo Renzo, sem conteúdo de cliente.

## Versionamento
`handoff_schema: 1`. Cada handoff novo referencia o anterior (`substitui:`). Nunca sobrescrever.
