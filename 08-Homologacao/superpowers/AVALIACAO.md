# Superpowers + Agent Browser: diagnóstico e recomendação

Data: 05/12/2026 · Somente leitura fora do Hub · Nada instalado, atualizado, ligado, removido ou sobrescrito · Nenhum teste comparativo executado.
Complementa `PROPOSTA.md` (restrição aplicada) e `../AVALIACAO-10-REPOS.md`.

## 1. Recomendação em cinco linhas
1. **Manter o Superpowers instalado e desligado por padrão.** Não há atualização a fazer.
2. **Não ativar globalmente nada dele.** Ele não traz direção de arte, validação de interface, RAG nem MCP; o ganho possível é disciplina de engenharia.
3. **Candidato a ligar por projeto de desenvolvimento**, depois de um piloto comparativo (seção 9).
4. **Agent Browser: não instalar agora.** Testar isolado como ferramenta de regressão automática, contra o que já usamos.
5. **Criação continua mandando no visual**; o framework, quando ligado, só rege como o código é construído.

## 2. Situação instalada
| Ponto | Evidência |
|---|---|
| Versão instalada | 7.0.2, plugin sincronizado pela conta claude.ai (pasta `.claude\plugins\synced\…\6ba53849-…`) |
| Versão oficial | v7.0.2 (03/11/2026), a release mais recente; tag `22f0b463`; `main` sem commits à frente na consulta de 05/12 |
| Integridade | 236 de 236 arquivos oficiais **idênticos** (hash de blob Git); nenhum faltando, diferente ou extra |
| Estado | desligado por padrão em `~/.claude/settings.json` (`superpowers@inline` e `@synced` = false) |
| Confirmação | nesta sessão nenhuma skill `superpowers:*` foi oferecida |
| Cópia preservada | `09-Quarentena/_originais/obra__superpowers@22f0b463e7a5.zip` |
| Licença / porte | MIT; 15 skills, 1 gancho `SessionStart`, 0 agentes, 0 comandos, 0 MCP |
| Risco de reprodutibilidade | a versão é gerida pela conta e pode mudar sem passar pelo Hub; conferir com `baseline.py --comparar` |

Não testado: religar por projeto no app desktop; efeito isolado de cada chave; tráfego de rede.

## 3. O que já foi incorporado aos nossos trabalhos
Contagem nos registros de sessão deste computador (só nomes e datas):
- 8 acionamentos: `brainstorming` 6 (5 na Ímã, 1 no Hub), `using-superpowers` 1, `systematic-debugging` 1.
- Nenhum arquivo gravado em `docs/superpowers/`: o fluxo spec → plano → subagentes **não foi percorrido** nas evidências.
- Case Ímã: "Em branding e web a rodada de perguntas foi dispensada".
- Nenhuma evidência permite atribuir qualidade das entregas ao Superpowers.

Já cobrimos por outros meios (não é incorporação do framework): verificação antes de declarar pronto (protocolo global, seção 5; portões G3 e G6), direção aprovada antes de volume (G1), um dono por arquivo (G7), registro de decisões e retomada (`STATUS`/`HANDOFF`).

## 4. Auditoria do framework

### 4.1 Mecanismos de ativação
| Mecanismo | O que faz | Consequência |
|---|---|---|
| Gancho `SessionStart` (`startup|clear|compact`) | injeta o texto inteiro de `using-superpowers` como `EXTREMELY_IMPORTANT` | volta a cada limpeza ou compactação |
| Regra do "1%" | obriga chamar skill se houver 1% de chance, antes de qualquer resposta | contraria o índice Clickeria ("uma principal, não carregue tudo") |
| Precedência declarada | skills de processo vêm antes das de implementação, inclusive `frontend-design` | processo antecede o design |
| Descrição do `brainstorming` | "MUST use before any creative work" | captura pedidos criativos |
| Precedência do usuário | `CLAUDE.md` e pedido direto vencem as skills | é a alavanca para limitar o framework sem editar arquivo de terceiro |
| Subagentes | o bootstrap manda subagente ignorá-lo | não verificado em execução |

Gancho: lê um arquivo local e imprime JSON; no código lido não há rede nem escrita.

### 4.2 As 15 skills
Classes: **R** redundante · **C** complementar · **X** conflita se automática. Ativação sugerida **quando o plugin estiver ligado num projeto**.

| Skill | Função | Já temos | Classe | Destino |
|---|---|---|---|---|
| using-superpowers | disciplina de acionamento | índice Clickeria, roteamento nativo | X | não usar em criação |
| brainstorming | descobrir intenção; trava até aprovar desenho | G0, G1, briefing, `zizi-skills:idea-refine` | C para produto/app · X em criação | sob demanda, escopo de software |
| writing-plans | plano com arquivos, assinaturas, testes e "Review Focus" | modo de planejamento, `zizi-skills:planning` | C | sob demanda |
| executing-plans | executa na própria sessão, 1 revisão final | sem equivalente com registro em disco | C | projeto de desenvolvimento (opção padrão) |
| subagent-driven-development | 1 implementador + 1 revisor por tarefa + revisão final | `Agent`, `Workflow`, `zizi-skills:orchestration`, coordenação Flex ON | C, caro | só plataforma ou app |
| dispatching-parallel-agents | um agente por problema independente | regra nativa do `Agent` | R | não priorizar |
| test-driven-development | teste antes do código; manda apagar código escrito antes | `zizi-skills:tdd-skill` | C para lógica · X com preservação | só lógica, API e integrações |
| systematic-debugging | causa raiz em 4 fases; para após 3 correções falhas | `zizi-skills:debugging-and-error-recovery` | C | sob demanda (melhor candidato) |
| verification-before-completion | prova antes de afirmar | protocolo global §5, G3, G6 | R, com um reforço útil: conferir o diff quando um agente "diz que fez" | princípio, não plugin |
| requesting-code-review | revisor com contexto limpo | `/code-review`, `zizi-skills:adversarial-review` | R | só dentro do fluxo |
| receiving-code-review | verificar crítica antes de aplicar | sem equivalente direto | C | sob demanda; nunca para crítica criativa do cliente |
| using-git-worktrees | isolamento Git | `EnterWorktree` e sessões nativas | R | só repositório Git local |
| finishing-a-development-branch | testes, depois menu merge/PR/manter | fluxo Git nativo | R | só dentro do fluxo |
| writing-skills | criar skill com teste sob pressão | `skill-creator` | C na técnica de teste | só no Hub, junto do Skill Creator |
| diagnosing-superpowers | post-mortem de sessão, tempo e custo; pode abrir issue após aprovação | `explain-usage`, `usage_mcp.py` | C | só quando um piloto der errado; lê transcrições (privacidade) |

### 4.3 Segurança e operação
- Companheiro visual do `brainstorming`: servidor Node local (127.0.0.1, chave por sessão), aberto só após aceite. Carrega logotipo remoto com a versão; `SUPERPOWERS_DISABLE_TELEMETRY=1`, já definida, remove a imagem no código. Rede não medida.
- `finishing` pode fazer `git pull`, `merge` e `push` conforme a opção escolhida; descarte exige digitar `discard`.
- `using-git-worktrees` roda `npm install`/`pip install` automaticamente no preparo: instalação sem pedido explícito.
- SDD e `executing-plans` decidem ambiguidades sozinhos ("rulings") e relatam no fim. Bom para autonomia; **não pode valer para decisão criativa** (G1, G4, G8).
- SDD exige Git com commit inicial. Muitos projetos nossos vivem no Google Drive sem Git; worktree e `node_modules` em pasta sincronizada são risco. Usar cópia local (ex.: `D:\`).
- Specs e planos vão para `docs/superpowers/`; o próprio texto aceita outro lugar por preferência do usuário. Apontar para a estrutura do projeto, para não criar sistema paralelo.

### 4.4 Cobertura da leitura
Lidos integralmente ou quase: gancho, bootstrap, brainstorming, SDD, paralelos, planos, execução, verificação, worktrees, finalização, pedido de revisão. Em trechos principais: TDD, depuração, recepção de revisão, writing-skills, diagnóstico, fix-loop. **Não lidos linha a linha:** prompts de análise, referências de writing-skills, maior parte dos scripts e a pasta `tests`. Nada foi executado.

## 5. Integração com as competências existentes
| Capacidade | Relação | Regra proposta |
|---|---|---|
| `frontend-design` / `design-taste-frontend` | Superpowers não julga estética | uma delas dirige o visual; entra **antes** de qualquer plano de código; Taste segue com a contenção do gancho |
| Impeccable (só por comando) | complementar | revisão e polimento depois de funcionar |
| Web Design Guidelines | complementar | conformidade e acessibilidade antes da entrega |
| Skill Creator | sobrepõe `writing-skills` | Skill Creator cria e avalia; técnica de pressão como apoio |
| Design Systems (`design-skills`, Claude Design) | sem sobreposição | tokens e componentes entram como "Global Constraints" do plano |
| `design-superpowers` | **outro plugin**, apesar do nome; segue ligado | não confundir nos registros |
| RAG | Superpowers não tem | nenhuma mudança; item segue no backlog |
| MCPs | Superpowers não tem | nenhuma mudança |
| Navegador | Superpowers **não tem nenhuma validação em navegador** | continua com nossas ferramentas (seção 6) |
| Playbook 11 e G9 | complementar | critérios de performance viram requisito do plano |

## 6. Agent Browser (Vercel), avaliado à parte
Fonte: `vercel-labs/agent-browser`, lido em 05/12. Versão 0.45.0 (25/11/2026), Apache-2.0, CLI nativa em Rust. **Não instalado no Claude.** Há `agent-browser` e `agent-browser-verify` apenas no cache temporário de plugins do Codex (sem sinal de ativação no `config.toml`).

| Critério | Navegador interno | Claude in Chrome | Controle do computador | Chrome/Edge headless por script | Playwright | Agent Browser |
|---|---|---|---|---|---|---|
| Temos | sim, 1051 chamadas | sim, 77 | sim, 447 | sim (Ímã, lote 1) | não instalado | não |
| Uso fora do app Claude (script, Codex, agendado) | não | não | não | sim | sim | sim |
| Elementos por referência | sim | sim | não (pixels) | não | sim | sim |
| Console e rede | sim | sim | não | só o que o script coletar | sim | sim |
| Diferença visual por pixel | não nativa | não | não | com código próprio | sim (testes) | nativa (`diff screenshot`) |
| Acessibilidade e Web Vitals prontos | não nativo | não | não | com código | com bibliotecas | comandos `a11y`, `vitals` |
| Usa sessão logada do usuário | a do painel | a real | a real | não | opcional | opcional |
| Instalação | nenhuma | extensão | nenhuma | nenhuma | pacote + navegadores | pacote npm + Chrome for Testing |

Valores de Playwright e Agent Browser vêm de documentação, não de teste nosso. Contagens do `MCP-REGISTRY.json`.

Pontos de atenção:
- A skill de descoberta oficial manda **preferir o Agent Browser a qualquer ferramenta de navegador embutida**: conflito de roteamento. Não instalar essa skill.
- Controles de segurança (domínios permitidos, política de ações) são **opcionais e desligados por padrão**.
- A sessão sem nome é compartilhada entre agentes da máquina: exigir `--session`.
- Instalação baixa binário e navegador; há checagem de versão do Chrome pela rede (desligável: `AGENT_BROWSER_NO_VERSION_CHECK=1`). Telemetria: não encontrei menção nas páginas lidas, o que **não prova ausência**.
- "Snapshot compacto economiza tokens" é alegação do fornecedor, não medida.

Conclusão: **complementar**, não substituto. O ganho provável é regressão visual e funcional repetível sem ocupar o app. Disputa o mesmo lugar do Playwright e do Lighthouse já previstos no plano de performance; comparar antes de adotar qualquer um.

## 7. Tokens, subagentes, tempo e complexidade
**Custo fixo quando ligado** (estimativa por tamanho, ~4 caracteres por token): bootstrap de 3,2 mil bytes + 15 descrições de 2,6 mil caracteres ≈ 1,5 mil tokens por sessão, repetido a cada `clear` ou compactação.

**Texto carregado por acionamento** (só o `SKILL.md`): brainstorming ≈ 3,8 mil; writing-plans ≈ 2,6 mil; SDD ≈ 4,9 mil; executing-plans ≈ 4,6 mil; depuração ≈ 2,4 mil; TDD ≈ 2,4 mil.

**Subagentes num plano de N tarefas** (lido das regras):
| Modo | Mínimo | Exemplo N = 5 | Extra |
|---|---|---|---|
| SDD | 2N + 1 | 11 | até 5 rodadas de correção por tarefa; 1 correção e 1 re-revisão finais; +1 leitor do desenho em "projeto" |
| executing-plans | 1 revisor final | 1 | +1 leitor do desenho |
| Método atual | variável | não padronizado | — |

O upstream declara que a 6.0 ficou "cerca de 2x mais rápida, com quase 50% menos tokens" **em relação à versão anterior dele**, nas avaliações próprias. Não é comparação com trabalhar sem o framework. Tempo e tokens no nosso ambiente: **não medidos**.

Complexidade: acrescenta Git obrigatório, specs, planos, registro de progresso e aprovações em série.

## 8. Níveis de execução proporcionais (candidato)
| Nível | Quando | Método | Superpowers | Subagentes |
|---|---|---|---|---|
| N0 Direto | texto, cor, ajuste pontual, peça | skill principal + conferência | nenhum | 0 |
| N1 Verificado | bug ou mudança pequena em código | reproduzir, corrigir, provar | `systematic-debugging` só se a causa não for evidente | 0 |
| N2 Planejado | landing ou site com formulário e integração | briefing → direção aprovada (G1) → plano curto → execução na sessão → WDG, G3, G9 | opcional: `writing-plans` + `executing-plans`; TDD só na lógica | 0–1 revisor |
| N3 Orquestrado | aplicação ou plataforma com vários módulos, Git e testes | spec → plano → execução com revisões | plugin ligado no projeto; SDD se as tarefas forem independentes | 2N+1 ou mais |

Sobe de nível quando há dado do usuário, pagamento, autenticação, integração externa ou manutenção prevista. Em qualquer nível, a camada criativa define o visual e a aprovação é humana. O usuário pode fixar o nível.

### Aplicação à Ímã
| Frente | Nível | Observação |
|---|---|---|
| Branding, editorial, peças, motion, vídeo | N0 (fora do Superpowers) | métodos preservados |
| Landing page | N2 | TDD não se aplica a composição visual |
| Integrações e formulários | N2 | bom uso do "Review Focus": falhas, timeout, entrada inválida |
| Plataforma ou aplicação | N3 | ajuda a separar implementado, simulado e pendente (armadilha do playbook 1) |
| Manutenção | N1 | depuração por causa raiz |

### Texto de precedência para o `CLAUDE.md` de um projeto piloto (não aplicado)
> Direção de arte, marca, composição e texto são decididos pelas skills de design e aprovados por pessoa. Superpowers rege apenas a construção do código. Não use `brainstorming` para peças, identidade ou ajustes visuais. Classifique a demanda em N0–N3 antes de escolher o fluxo. Specs e planos ficam na estrutura de documentação deste projeto. Não instale dependências, faça push ou merge sem pedido.

### Destino de ativação
| Destino | Itens |
|---|---|
| Global automático | **nada** do Superpowers nem do Agent Browser |
| Candidato a princípio global (texto próprio, sem plugin) | conferir o resultado real de um agente antes de repassá-lo; classificar o nível antes de escolher fluxo |
| Projeto de desenvolvimento | plugin completo, após piloto |
| Sob demanda | depuração, planos, execução, recepção de revisão, writing-skills, diagnóstico |

Limitação: o plugin liga **por inteiro** (gancho e 15 skills). Desligar skills de plugin uma a uma não foi verificado. Por isso as "capacidades individuais" são testadas na seção 9 sem ligar o gancho.

## 9. Homologação proposta (plano; nada executado)
Segue `../../EVALS-PLAN.md` (suíte **E11** e **E12**): cópia ou material fictício, mesmo modelo e briefing, uma mudança por vez, julgamento criativo cego, impeditivos antes de nota.

**Braços:** A = método atual (plugin desligado) · B = A + plugin ligado numa pasta de teste · C = A + uma skill, com o texto fornecido à sessão como referência, sem gancho.

| Tarefa | Conteúdo | Braços | O que revela |
|---|---|---|---|
| T0 | religar e desligar o plugin em pasta vazia | B | pré-requisito: o controle por projeto funciona? |
| T1 | ajuste trivial numa página | A, B | sobrecarga em tarefa simples |
| T2 | landing de marca inventada | A, B | fidelidade visual e interferência na direção de arte |
| T3 | 3 defeitos semeados com causa conhecida | A, C (depuração) | acerto de causa raiz, retrabalho |
| T4 | mini aplicação com formulário e integração simulada, 4–6 tarefas | A, C (planos + execução), B (SDD) | valor do SDD frente ao custo |
| T5 | manutenção em código existente | A, B | regressões e estabilidade |
| E12 | página com defeitos de interface semeados | navegador interno, script headless, Playwright, Agent Browser | detecção, falsos positivos, repetibilidade, tokens, tempo |

**Medidas:** exigências atendidas; testes passando; defeitos achados por revisor independente; nota visual cega 1–5; tokens; relógio; nº de subagentes; intervenções humanas; rodadas de retrabalho; resultado repetido em 3 execuções.

**Regra de decisão (ajustável):** adotar num nível só se a nota criativa não cair, houver menos defeitos ou retrabalho de forma consistente e o custo for aceito por você (referência: até 2x tokens em N3, até 1,2x em N1–N2). Caso contrário, manter desligado e aproveitar só o princípio.

**Ordem sugerida:** T0 → T3 → T4 (uma execução cada, como triagem) → decidir se vale repetir e rodar o resto. E12 depende de autorização para instalar Playwright e Agent Browser em pasta isolada.

## 10. Fontes
Cópia instalada (lida) · `api.github.com/repos/obra/superpowers` (repositório, releases, tags, árvores, comparação) · `RELEASE-NOTES.md` · `api.github.com/repos/vercel-labs/agent-browser`, README, `skills/agent-browser/SKILL.md`, `skill-data/core/SKILL.md` (início), docs de segurança e diff, `registry.npmjs.org/agent-browser/latest` · registros de sessão locais (contagem) · catálogos do Hub.
