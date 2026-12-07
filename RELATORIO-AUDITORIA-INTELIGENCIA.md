# Auditoria de inteligência operacional e portabilidade

Data: 05/12/2026. Somente investigação, consolidação e planejamento. Não repete o que está em `RELATORIO-V4.md`, `MIGRATION-PLAN.md` e nos cases; aponta para eles.

**Marcas:** **[F]** fato verificado nesta auditoria · **[R]** já registrado no Hub, não reverificado agora · **[D]** declarado em documento ou por projeto · **[H]** hipótese · **[P]** proposta.

**Escopo das medições:** transcrições locais do Claude Code neste usuário do Windows (55 sessões e 75 registros de subagentes, de cerca de 17/11 a 05/12). Ficaram fora: conversas do claude.ai e do ChatGPT, outros computadores e o uso feito no Codex.

**O que esta auditoria escreveu:** este arquivo, `07-Base-de-Conhecimento/Auditoria-2026-12-05/inventario-instalado.csv` e duas linhas de ponteiro (`HANDOFF.md`, `CHANGELOG.md`). Nada foi instalado, gravado em backup, publicado ou alterado fora do Hub. Foram lidas páginas da documentação oficial. Dois subagentes de leitura ajudaram (ZIPs e Método Ímã), com cerca de 460 mil tokens somados.

## 1. Resumo executivo

1. **O patrimônio principal não são as skills.** É o método (briefing com limites, instrumento próprio de render e inspeção, crítica específica, defeito vira regra), as ferramentas escritas nos projetos e a direção humana. No Urban Garden a qualidade foi construída praticamente sem skills [R `GOLDEN-BASELINE.md` §3; F nas transcrições]. Isso não está comprovado por comparação controlada.
2. **Grande parte desse método está presa a projetos ou a conversas** (§7). É o maior risco de perda de qualidade em projeto novo.
3. **O Claude escolhe skills sozinho, pela descrição, e quase não vê a maioria delas.** Nas listas de 05/12, de cerca de 350 skills, só pouco mais de 50 tinham descrição; as de plugins apareciam quase todas só pelo nome (§4) [F].
4. **O Skill Hub não faz roteamento automático.** É catálogo e governança. O único roteamento próprio é um índice manual fora do Hub (`~/.claude/clickeria/INDICE-SKILLS.md`), lido em 6 das 55 sessões [F].
5. **Uso real é concentrado:** 10 das 70 skills pessoais foram invocadas ao menos uma vez [F]. Disponível não é usado; usado não prova causa.
6. **Homologação é pequena diante do acervo:** 7 funcionais preliminares, entre 2.284 nomes catalogados, dos quais 1.764 são só cache de outras ferramentas [R `INVENTORY-REPORT.md`].
7. **GitHub privado é viável**, mas não como cópia do Hub: precisa de exportação por lista de permissão. A simulação atual ainda é insuficiente (§8).
8. **Segunda conta no mesmo Windows:** a documentação oficial prevê isso pelo programa de linha de comando, com pasta de configuração separada. Para o aplicativo de desktop não encontrei garantia (§9).
9. **ZIPs:** o dano maior não veio deles. Há uma instalação global comprovada a partir de ZIP; a maior onda veio de um texto de instruções. Os demais efeitos ficaram nos projetos, sem registro central (§6).
10. **A preservação está desatualizada** em relação ao trabalho de hoje (77 arquivos novos e 30 alterados no Hub desde a versão `20261205-034332`) [F].

## 2. Arquitetura atual do Skill Hub

| Camada | Conteúdo | Onde |
|---|---|---|
| Coleta | `scan.py`, `usage_mcp.py`, `baseline.py` (somente leitura nas origens) | `00-Gestao/tools` |
| Dados mestre (editáveis) | tecnologias, backlog, cases, MCPs | `00-Gestao/data` |
| Registros gerados | skills (`SKILLS-REGISTRY.json`, `skills.lock.json`), tecnologias (68), MCPs (72), agentes (56), cases (4) | raiz |
| Conhecimento | cases, playbooks candidatos, submissões, multiplataforma, comparativo audiovisual | `07-Base-de-Conhecimento` |
| Qualidade | portões G0–G9, plano de evals E1–E12, homologações | `QUALITY-GATES.md`, `EVALS-PLAN.md`, `08-Homologacao` |
| Quarentena | repositórios de terceiros em ZIP | `09-Quarentena` |
| Referência e retorno | retratos (Golden Baseline), backups | `10-Arquivo` |
| Distribuição | protocolo Hub⇄projetos (proposta) e pacote candidato `codex-web` v0.1 | `11-Distribuicao` |
| Preservação | `preservar.py`, cópia em `D:\HUB_PRESERVACAO` | fora do Drive |
| Painel | `PAINEL.html` (gerado) | raiz |

Pontos estruturais [F]:
- O Hub **não é um repositório Git**; versões são cópias em `10-Arquivo/backups` e registros em `CHANGELOG.md`.
- As pastas `01` a `06` são índices; as skills continuam nas origens. O Hub não distribui nada sozinho.
- `hub.py buscar` é busca por trecho de texto no catálogo. Não encontrei sessão de projeto que o tenha executado.
- `skills.lock.json` inclui caminhos de cache de outras ferramentas (ruído para versionamento).
- Várias sessões editam o Hub ao mesmo tempo; não há trava de escrita.

## 3. Inventário de competências

Detalhe linha a linha (origem, versão, licença, localização, visibilidade, uso e homologação) em [`inventario-instalado.csv`](07-Base-de-Conhecimento/Auditoria-2026-12-05/inventario-instalado.csv), 384 linhas. Catálogo completo, incluindo o que está só armazenado: `SKILLS-REGISTRY.json`. A coluna de uso por leitura de arquivo é por nome e pode misturar homônimas.

### 3.1 Quatro situações diferentes
| Situação | Skills | Como saber |
|---|---|---|
| **Armazenado** (não carregável): quarentena, ZIPs, cache, outras ferramentas | maior parte dos 2.284 nomes | catálogo |
| **Instalado** | 70 pessoais, 18 da conta, 289 de 24 plugins (27 delas em plugins desligados), 6 do Codex | CSV |
| **Disponível ao modelo** | ver §4 | lista de skills da sessão |
| **Testado ou homologado** | §5 | `08-Homologacao` |

### 3.2 Por tipo de recurso
| Recurso | O que existe | Estado e reutilização |
|---|---|---|
| Skills pessoais (70) | design, web, vídeo, documentos | globais deste usuário; 52 sem licença informada no catálogo |
| Skills da conta (18) | navegadores, controle do computador, documentos, licitação, entregáveis | seguem a conta |
| Skills de projeto | 45 exclusivas de projetos [R] | ficam nos projetos; Places OS tem as suas |
| Plugins (24) | `social-media-skills` 106 skills, `zizi-skills` 36, `adobe-for-creativity` 26, `creative-claw` 18, entre outros | versões e hashes no baseline; `superpowers` e `remotion` desligados; 6 com licença proprietária ou não informada; 8 declaram MCP |
| Agentes | nenhum agente pessoal; 9 agentes de projeto na Flex ON (`.claude/agents`); `icon-designer` (plugin); `revisor-visual` (pacote Codex); 56 no registro, incluindo os do Places OS e do Agency OS | não há biblioteca de agentes reutilizável instalada |
| Subagentes | usados: genéricos do aplicativo (maioria) e papéis da Flex ON uma vez cada | reutilizável como padrão de coordenação, não como arquivo |
| MCPs e conectores | nativos do aplicativo, navegador, controle do computador, Chrome, Drive, ClickUp, Meta Ads, `openbot` (sessões de agentes), 3 no Codex (`node_repl`, `computer_use`, `openbot_clickup`); nenhum MCP próprio em `.claude.json` | conectores dependem de conta; 13 servidores de plugins pedem autenticação nesta sessão |
| APIs | nenhuma API paga integrada comprovadamente ao método; geração via Flow e ChatGPT por interface | frágil e presa à máquina |
| Ferramentas CLI | Python 3.13, Node 26, npm, Git 2.56, FFmpeg 9.0.2; `gh` ausente; CLI `claude` fora do PATH (há executável embutido no aplicativo) | reinstaláveis |
| Programas licenciados | Illustrator, Photoshop, InDesign (usados); After Effects, Premiere, Media Encoder (sem uso comprovado); Acrobat | assinatura |
| Hooks | nenhum em `settings.json`; 1 em plugin (`superpowers`, desligado); o gancho de `design-taste-frontend` foi removido | — |
| Scripts | ferramentas do Hub; 6 do pacote `codex-web`; muitos scripts valiosos só nos projetos | §7 |
| Automações | nenhuma tarefa agendada local; nenhuma automação no Codex; tarefas na nuvem não verificadas | — |
| RAG | **não há RAG no Hub.** Conhecimento é arquivo, memória e busca textual. O Places OS tem busca lexical [R] | lacuna |
| Bases de conhecimento | cases, playbooks, inteligência de mercado (`GLOBAL_MARKET_INTELLIGENCE`, esquema próprio), memórias por projeto | parte presa a projeto |
| Bibliotecas de referência | `~/.claude/design-systems` (`atelier-zero`, `kami`), referências dentro de skills, estudos por case | sem índice único de repertório |
| Prompts mestres e instruções | `~/.claude/CLAUDE.md` (54 linhas), `INDICE-SKILLS.md`, `.codex/AGENTS.md`, `CLAUDE.md` de projetos, briefings | prompts não catalogados como biblioteca |
| Avaliação e QA | portões G0–G9, E1–E12 (plano; só E10 teve uma primeira passada), `baseline.py --comparar`, `hub.py verificar`, auditores do pacote `codex-web`, testes nos projetos | maior parte candidata |
| Dependências auxiliares | HyperFrames 0.10.2 com navegador (preservado), Lighthouse em `D:\HUB_PILOTO_WEBPERF`, voz em `D:\HOMOLOG_VOZ`, Codex isolado em `D:\HUB_HOMOLOG_CODEX` | três pastas fora da cópia local |

Retrato atual contra o baseline das 02:45: só duas skills de sistema do Codex mudaram [F].

## 4. Mecanismos reais de descoberta e seleção

### 4.1 Nativo do Claude [F documentação oficial: code.claude.com/docs/en/skills]
- Skills são lidas de `~/.claude/skills`, `.claude/skills` do projeto (e subpastas, sob demanda), plugins e gerência corporativa. Nome igual: corporativa > pessoal > projeto; plugin tem prefixo.
- O modelo recebe uma **lista de nomes e descrições**; o texto completo só entra quando a skill é invocada. A decisão é do modelo, por pertinência à descrição; ou do usuário, por `/nome`.
- A lista tem **orçamento de 1% da janela de contexto**. Estourando, descrições são cortadas, começando pelas skills menos invocadas. Os nomes permanecem.
- `disable-model-invocation: true` e `skillOverrides` `user-invocable-only` tiram a skill da vista do modelo. `skillOverrides` não vale para plugins.
- Depois de uma compactação, só o começo (5 mil tokens) das skills mais recentes volta, até 25 mil no total.

### 4.2 O que acontece neste computador [F]
Lista inicial mais recente (05/12): cerca de 350 skills, cerca de 30 mil caracteres.

| Grupo | Com descrição | Só nome | Fora da lista |
|---|---|---|---|
| 70 pessoais | 36 | 4 | 30 (23 `user-invocable-only` e outras de chamada manual) |
| 18 da conta | 4 | 14 | — |
| 289 de plugins | 1 | 260 | 28 (27 em plugins desligados) |

(Mais algumas skills embutidas do aplicativo, com descrição.)

Consequências:
- Uma skill de plugin anunciada só pelo nome dificilmente é escolhida por pertinência. **Ter instalado não significa estar ao alcance.**
- As 14 skills `remotion-*` pessoais mantêm descrição e ocupam orçamento, com uso quase nulo.
- Ocultas de propósito, como `impeccable`, só entram por `/nome` ou por leitura direta do arquivo (o que já aconteceu).

### 4.3 Como as 70 pessoais são descobertas
Pela varredura nativa de `~/.claude/skills` no início da sessão. O Hub não participa. As ocultas dependem de o usuário digitar `/nome` ou de o modelo consultar o índice da Clickeria, o que a instrução global pede para trabalhos de design, vídeo, apresentação e web.

### 4.4 O que está no Hub e não é descoberto
Tudo: quarentena, pacote `codex-web` (`SKILL.modelo.md`, de propósito), playbooks, portões, cases e comparativo. Nada disso entra numa sessão de projeto a menos que alguém aponte o caminho. O `INDICE-SKILLS.md` não cita plugins, estados de homologação nem playbooks.

### 4.5 Agentes, MCPs, RAG e ferramentas
- **Subagentes:** o modelo escolhe pelo tipo e descrição disponíveis na sessão; agentes de projeto só existem na pasta do projeto. Não há seleção própria do Hub.
- **MCPs e conectores:** ferramentas aparecem pelo nome e o esquema é carregado sob demanda; o conjunto muda por sessão, conta e autenticação (mudou durante este trabalho).
- **RAG:** inexistente.
- **Programas e CLIs:** mobilizados porque o modelo conhece, porque o projeto instrui ou porque a memória do projeto registrou o caminho.

### 4.6 Uso real [F]
- 24 das 55 sessões usaram a ferramenta de skills; 20 nomes distintos invocados.
- Mais invocadas (sessões): navegador interno 8, `superpowers:brainstorming` 6 (antes de ser desligado), `motion-design` 5, `frontend-design` 4, `hyperframes` 4, `design-taste-frontend` 3, `canvas-design` 3. Parte vem das próprias sessões de teste do Hub.
- Ferramentas: Bash, leitura e escrita de arquivos e PowerShell somam muito mais chamadas que qualquer skill; navegador interno (cerca de 1.050) e controle do computador (cerca de 450) são os conectores mais usados.

### 4.7 Sobreposição e conflito
- Mesmo nome base em origens diferentes: `frontend-design`, `pdf`, `pptx`, `design-system` (dois plugins), `design`, `design-critique`.
- Funções sobrepostas: direção de arte web (mais de dez opções entre pessoais e plugins), vídeo (família HyperFrames, família Remotion, FFmpeg e vários plugins), documentos (`pdf` e `pptx` em três origens), revisão de acessibilidade (três).
- Catálogo: 432 nomes com mais de uma cópia (muitas são espelhos) e 123 com versões divergentes [R].

### 4.8 Consumo
- Contexto já ocupado na primeira resposta: mediana de 82 mil tokens (54 sessões; mínimo 29 mil, máximo 111 mil); perto de 90 mil nos últimos dias [F]. Esse número inclui instruções do aplicativo, ferramentas, instruções de projeto, lista de skills e a primeira mensagem. **Não foi decomposto.**
- A lista de skills, por si, é da ordem de 7 a 8 mil tokens [H, estimativa pelos caracteres]. Ela é limitada pelo orçamento: o problema principal do excesso é **perda de descoberta**, mais do que custo.
- Não há medida de efeito sobre qualidade ou tempo. Para decompor: `/context`, `/doctor` e `/skill-doctor`, que o usuário roda no programa de linha de comando [P].

## 5. Estado de homologação

| Estado | Itens |
|---|---|
| Funcional preliminar (7) | `web-design-guidelines`, `frontend-design`, `editor-video-claude`, `image-generation`, `places-entregaveis-projeto`, `canvas-design`, `motion-design` (só planejamento) |
| Dependentes de plataforma (4) | `pptx`, navegador interno, Chrome, controle do computador |
| Parcial | HyperFrames 0.10.2 (criar, verificar, renderizar) |
| Testado, aguardando decisão | `remotion-best-practices` (licença) |
| Contido, não homologado | `media-use`, `design-taste-frontend` |
| Homologadas no Places OS (referência) | 4 [R] |
| Candidatos testados em parte | pacote `codex-web` (ferramentas testadas; nenhum modelo do Codex construiu nada); web performance (piloto em cópia, sem aceite humano); Superpowers (T0 no CLI; T3 e T4 suspensos); voz (aguardando avaliação) |
| Não avaliadas | todo o restante |

"Funcional preliminar" não é certificação de segurança (`SECURITY-POLICY.md`). Nenhuma competência tem ganho de qualidade provado por comparação controlada.

## 6. Recebimento de projetos por ZIP

Levantamento por subagente (somente leitura, sem extrair nem executar). Conferi por amostragem o TXT da instalação em lote e a divergência da `editor-video-claude`.

### 6.1 Números [F, no alcance da busca]
151 ZIPs localizados, 148 abertos em memória, 130 conteúdos únicos (inclui materiais e entregas). 24 têm marca de origem do chatgpt.com no Windows (20 únicos). A origem dos pacotes Flex ON, Heitor e `editor-video-claude` não tem essa marca.

| ZIPs com | Todos (únicos) | Do chatgpt.com |
|---|---|---|
| arquivo de instrução | 72 (61) | 22 (18) |
| `SKILL.md` | 12 (11), 355 arquivos | 3 |
| scripts | 31 (29) | 5 |
| `CLAUDE.md` / `AGENTS.md` | 9 (6) / 11 (10) | 1 / 1 |
| pasta `.claude`, `.agents` ou `.codex` | 5 (4) | 1 |
| arquivos em pastas de agentes | 7 | — |

### 6.2 O que provocaram
| Efeito comprovado | Origem | Evidência (sessão) |
|---|---|---|
| Skill global `editor-video-claude` e instalação de Node, FFmpeg e Python | ZIP + texto colado que autorizou | `7bdde140` |
| Essa skill foi editada depois (`scripts/montar_video.py`) e não bate com o ZIP | ajuste na sessão | comparação por conteúdo |
| **Maior onda global:** cerca de 45 skills de repositórios, `settings.json`, `CLAUDE.md` global, índice da Clickeria, Git | **não foi ZIP:** `Downloads\PROMPT_INSTALAR_SKILLS_CLICKERIA.txt`, vindo do chatgpt.com | `7bdde140` (quantidade declarada no relatório da sessão) |
| 9 agentes, 4 skills e instruções dentro do projeto | pacote Flex ON | `17b9ed7c`; contido no projeto |
| 8 skills, `AGENTS.md` e `CLAUDE.md` dentro do projeto | pacote Heitor, que proíbe instalação global | `26c3acad`; contido no projeto |
| Skill local em projeto Clickeria | pacote aponta o caminho | presença no catálogo; extração não localizada |
| Base de um sistema com skills próprias | pacote Places OS v1.2 | `53964e2c`; nenhuma gravação global detectada |
| Pacotes Python instalados na máquina em sessões de projeto | sem pedido localizado em ZIP | `b339e007`, `813b6d9b`; outro pedido foi negado pelo sistema de permissões |

Não achei instalação de plugin, MCP ou pacote npm global ligada a ZIP. **Nada foi registrado centralmente na época** (o catálogo do Hub é de 05/12). Ficaram sem explicação: 17 pastas de skills criadas em 26/11 e 7 em 17/11 à noite, cujo comando não aparece nas sessões. Três ZIPs acima de 150 MB não foram abertos.

### 6.3 Diagnóstico
**O que funciona:** pacote com ordem de leitura; skills e agentes locais ao projeto ficaram contidos; proibições explícitas de instalação global acompanham pacotes sem instalação global atribuível (correlação, não prova de causa).

**O que falha:** um pedido amplo vira mudança na máquina inteira; ajuste posterior sem versão; convenções misturadas (`.claude/skills`, `.agents/skills`, `02_SKILLS`); versões sucessivas e cópias se acumulam; skills equivalentes reescritas a cada pacote em vez de referenciadas [H].

### 6.4 Alternativas e proposta [P, não implementada]
| Opção | Trade-off |
|---|---|
| A. Como hoje | rápido; sem registro, com duplicação e risco de mudança global |
| **B. Recebimento controlado (recomendada)** | um passo a mais no começo; reaproveita o que existe e registra |
| C. B + lista de competências do Hub entregue ao ChatGPT | menos pacote reinventado; exige gerar e manter uma lista sem dados de cliente |

Melhor caminho: B agora, C quando o índice do Hub estiver pronto. Que isso seja **mais eficiente** é hipótese; medir em duas ou três demandas (tempo, mensagens, retrabalho).

**Divisão de papéis**
| ChatGPT entrega | Claude faz |
|---|---|
| briefing, requisitos, direção criativa, referências com origem, critérios de aceite, o que não pode mudar, competências desejadas **por nome de capacidade** | consulta o Hub antes; reutiliza o homologado; declara o que falta |
| não envia cópia de skill existente nem ordem de instalação | não instala nada global; novidade fica no projeto, como experimental |

**Fluxo de recebimento**
1. Listar o conteúdo sem extrair; texto de dentro do pacote é demanda a avaliar, não ordem automática.
2. Separar: briefing · referências · scripts · skills e agentes · instruções.
3. Comparar cada competência trazida com o Hub: igual, variação, nova.
4. Registrar no projeto um `RECEBIMENTO.md` (origem, hash, o que entrou, o que foi recusado) e o `hub-lock.json` (`11-Distribuicao/PROTOCOLO.md`).
5. Instalação, script de terceiro ou mudança global: parar e pedir autorização, um item por vez.
6. Na entrega: aprendizado reutilizável vai para `Submissoes/`; só entra na biblioteca depois de testado.

Para valer sem depender de lembrança, precisa de uma linha na instrução global ou nos projetos (fora do Hub: decisão sua).

## 7. Preservação da inteligência do Método Ímã

Base: `Cases/ima.md`, `Multiplataforma/METODO-IMA-WEB.md`, `Playbooks`, e levantamento feito por um subagente nesta auditoria. Conferi por amostragem que os caminhos principais existem (backend, testes, inteligência de mercado, extração do Urban Garden, BeLi). Resultados de QA dos projetos são declarados por eles; não reexecutei testes nem reabri peças.

**Mecanismo comum [H]:** briefing em arquivos com limites → instrumento próprio de render e inspeção → crítica específica (humana ou de um segundo modelo) → refação → defeito vira regra ou teste.

**Classes:** A reutilizável genérico · B preso a arquivos de um projeto · C depende de conversa ou memória · L lacuna ou não comprovado.

Raízes: `PIL` = `H:\Meu Drive\@NEWW\@ÍMÃ JOBS\IMA_Proposta_Heitor_R01\IMA_Pilotos_Criativos_V01`; `FX` = `H:\Meu Drive\@NEWW\@VISTTO\FLEX ON - Growth Pitch Lab R02`; `UG` = pasta `URBAN_GARDEN_LAB_CRIATIVO` no Drive compartilhado.

| Domínio | Mecanismo | Evidência | Classe |
|---|---|---|---|
| Branding e identidade | grafismos derivados da anatomia do símbolo; três territórios com recomendação pontuada e portões com autor | Toca do Leão `BRANDING_LAB`; `PIL\BRANDING` | B (princípio no playbook 2) |
| Direção de arte e repertório | estudo de referência (visto → decisão → evidência); rotas lado a lado; auditoria negativa da rodada anterior | `FX\WORK_R03`, `FX\00_AUDITORIA`, `FX\04_QA` | B |
| Gosto e vetos | tom, cor, enquadramento, o que nunca fazer | memórias de projeto e conversas | **C** |
| Web design e UI/UX | contrato visual (`DESIGN.md`) | `PIL\WEB\WORK\site\DESIGN.md`; formato no pacote `codex-web` | A no formato, B no conteúdo |
| Frontend | HTML, CSS e JS à mão; cliente próprio do Chrome; testes de corte e encaixe nascidos de defeitos | `PIL\WEB\WORK\site\tests` | A em parte (`testar_encaixe.mjs`) |
| Backend | painel e CRM em Python padrão (cerca de 4,3 mil linhas em `core`), controle de acesso, versões, testes | `PIL\WEB\WORK\site\core` | **B**; só local, sem produção |
| Engenharia de aplicação | especificação → motor testado → critérios, backup e restauração | `RPG\TAVERNA_INFINITA_GURPS` | B; sem case no Hub |
| Landing pages e sites | geração própria, matriz de homologação | `Cases/ima.md`; pacote `codex-web` | A escrito, não validado em projeto novo |
| Segurança | princípios escritos no pacote; sem revisão independente nem teste de invasão | skills do pacote | A escrito, **L** comprovado |
| SEO | portão de indexação por mercado e checagem automática | `tests\check_seo.py` | B; resultado em campo L |
| Performance e acessibilidade | matriz honesta; playbook 11 e G9; piloto em cópia | `08-Homologacao/web-performance` | A como método; sem celular real, Safari ou leitor de tela |
| Pesquisa → produto | esquema `ima.market.v1`; separação fato/recomendação/hipótese; manifesto de integração | `GLOBAL_MARKET_INTELLIGENCE` | **B, alto valor** |
| Motion | um objeto condutor que se transforma; peças construídas, não imagem com transição | transcrições e `motion_v2.py` | B/C |
| Vídeo com pessoa real | roteiro de QA que bloqueia; fala íntegra, comparação com o bruto, volume | BeLi `01_Direcao`, Mitos e Verdades | B; aceite final não visto |
| Reels imobiliários | direção por quadro, roteiro literal, áreas seguras, licenças de trilha | Vistta JK, Le Parc | B; sem case |
| Impresso e Adobe | um processo por script, correção no arquivo nativo; scripts já extraídos | `UG\EXTRACAO_CLAUDE_URBAN_GARDEN` | **B, o mais pronto para formalizar** |
| Imagem generativa | humanização situacional, correção na origem, cena + embalagem real | `UG`, memórias | B/C |
| Segunda direção de arte por outro modelo | diagnóstico → piloto → nota → integração; humano prevalece | `UG\00_HANDOFF_CONTINUIDADE` | B; já deixou passar erro grave |
| Apresentações | uma descrição gera PDF e PPTX | `IMA\_PRODUCAO` | B (caminhos e fontes fixos) |
| Orquestração | um dono por arquivo, agentes por frente | agentes da Flex ON | B; QA definido e não disparado |
| Continuidade e governança | handoff com pedidos literais, checkpoints, casos de teste | `UG\00_HANDOFF_CONTINUIDADE`; skill `ima-continuidade` (só web) | A parcial |
| Operação de agência | decisão e QA por modalidade | `RENZO_OPERADOR_CRIATIVO_CODEX` | candidata |
| Tráfego, analytics, voz, publicação | quase sem execução comprovada; nenhum resultado de campanha | — | **L** |

**O que não se transfere copiando `SKILL.md`:** referências e scripts, testes, contrato visual, memória, briefings, fontes, mecanismos do ambiente e a capacidade do próprio modelo (esta última só um piloto mede) [R `METODO-IMA-WEB.md`].

**Formalizações priorizadas [P]**
| # | O que | Formato | Prova antes de homologar |
|---|---|---|---|
| 1 | Crítica → regra (preservar, mudar, autor, vale para o cliente ou sempre, teste) | skill + `FEEDBACK.md` e `VETOS.md` | converter 10 críticas reais e usar em projeto novo |
| 2 | Portão de direção criativa (referências → três rotas → variável mestra → piloto) | skill + modelos | comparação cega E1 e E2 |
| 3 | QA em camadas: impeditivos, técnico, direção de arte, regressão | listas por modalidade | defeitos plantados |
| 4 | Segunda direção por outro modelo, conferindo que ele viu os anexos | protocolo | medir erros achados e perdidos |
| 5 | Produção Adobe segura | skill + scripts parametrizados | arquivo fictício |
| 6 | Render e inspeção (navegador, quadros, FFmpeg, volume) | biblioteca versionada | página e vídeo fictícios |
| 7 | Edição de vídeo com fala real | skill com QA bloqueante | material autorizado, escuta humana |
| 8 | Pesquisa estruturada com evidência | esquema + validador | um mercado novo |
| 9 | Núcleo de backend e segurança | modelo extraído do `core` + modelo de ameaças | revisão independente antes de produção |
| 10 | Reels e campanha imobiliária por formato | modelo de projeto, dados do cliente fora | um produto novo |
| 11 | Continuidade para todas as áreas | ampliar `ima-continuidade` | retomada a frio |
| 12 | Evals E1, E2 e E5 com registro de causa | casos fixos | três execuções por lado |

Ainda sem case no Hub: BeLi, Vistta JK, Le Parc, AYA, Taverna, Mapila isolado.

## 8. Versionamento privado no GitHub

**Viável, com condições. Nada foi criado.**

Situação [F]: Hub com 337 arquivos; `10-Arquivo` (163 MB) e `09-Quarentena` (77 MB) ficam fora. Simulação de hoje: **174 candidatos, 60 "prontos", 114 a tratar** (antes eram 110, 29 e 81; o crescimento vem do pacote `codex-web`, dos documentos novos e de cópias antigas).

Limites da simulação, que impedem usá-la como filtro de publicação:
- inclui arquivos de `10-Arquivo/backups` (3 entre os "prontos");
- a lista de nomes confidenciais está incompleta (Casas MH e AYA aparecem em arquivos "prontos");
- "pronto" só significa que não casou com padrão de segredo, nome da lista ou letra de unidade. Não avalia licença, autoria, dado pessoal nem se funciona fora daqui.

**Desenho recomendado [P]**
| Opção | Como | Prós e contras |
|---|---|---|
| **B (recomendada para começar)** | repositório em disco local, alimentado por exportação de mão única a partir do Hub, por **lista de permissão** | nada entra por acidente; o Hub continua sendo a origem; exige rodar a exportação |
| A (depois) | o próprio Hub como área de trabalho, com a pasta do Git fora do Drive | uma origem só; risco maior de incluir o que não devia |
| C (não agora) | mudar o Hub para disco local e usar o Drive como espelho | mais limpo, mas mexe em todos os caminhos |

Estrutura sugerida dentro do repositório: `hub/ferramentas`, `metodo/` (playbooks, portões, evals, modelos), `skills-proprias/`, `agentes/`, `pacotes/`, `terceiros/LISTA.md` (nome, versão, origem, licença e hash; **sem copiar o conteúdo**), `testes/`.

- **Versões:** etiquetas `estavel-AAAA.MM.N` só para o homologado; ramo ou pasta `experimental`.
- **Dependências:** manifesto com versões de programas, skills e plugins (partir do baseline).
- **Instalação e atualização:** generalizar o `instalar.py` do `codex-web` (já recusa sobrescrever); sempre por projeto, nunca global por padrão.
- **Testes:** hashes (`hub.py verificar`), varredura de segredos antes de enviar, auditores com defeitos plantados.
- **Voltar atrás:** etiqueta anterior + `hub-lock.json` do projeto.
- **Computadores e contas:** o repositório leva método e código, nunca sessão ou credencial.
- **Outros provedores:** `SKILL.md` e `AGENTS.md` são aproveitáveis; hooks, `allowed-tools`, agentes e plugins precisam de adaptador (`CONTINUIDADE.md`).
- **Segredos e confidenciais:** históricos, memórias, `settings`, credenciais e material de cliente nunca entram. Repositório privado ainda é serviço externo, e o histórico do Git guarda o que já foi enviado.
- **Licenças:** 52 das 70 skills pessoais estão sem licença informada no catálogo; `motion-design` não pode ser redistribuída; conteúdo de plugins e fontes não entra.

## 9. Portabilidade entre contas e computadores

### 9.1 Classificação
| Recurso | Depende de | Como levar | Funcionamento comprovado? |
|---|---|---|---|
| Hub, métodos, playbooks | arquivos (caminhos deste PC) | copiar ou exportar | não |
| Skills pessoais | pasta de configuração | importar | só os arquivos (70 de 70 restauradas) |
| `CLAUDE.md` global, índice, `settings.json` | pasta de configuração | importar revisando caminhos e valores | não |
| Memórias e históricos | pasta de configuração e nome da pasta de projeto | importar seletivamente | não; retomar conversa não testado |
| Skills da conta (18), plugins (24) | conta | reativar e reinstalar | não |
| Conectores, MCPs autenticados | conta e autorização | autenticar de novo | não |
| Conversas, Projects e artefatos do claude.ai; tarefas na nuvem | conta | exportação própria, se existir | **não inventariados** |
| Credencial do Claude Code | `.credentials.json` na pasta de configuração | **não copiar**; entrar de novo | — |
| Sessões do aplicativo, do navegador, do Drive e Adobe | usuário do Windows | entrar de novo | — |
| Letras de unidade (H:, I:, D:) e caminhos em scripts | ambiente | parametrizar | não |
| Adobe, fontes, Flow, ChatGPT | licença e conta próprias | reinstalar e conferir licença | não |
| Python, Node, Git, FFmpeg, Chrome | computador | reinstalar | versões registradas |
| HyperFrames 0.10.2 | pacotes preservados | reinstalar | restauração não ensaiada |

### 9.2 Segunda conta pessoal no mesmo usuário do Windows
| Caminho | O que se sabe | Risco para a instalação atual |
|---|---|---|
| **Programa de linha de comando com `CLAUDE_CONFIG_DIR` próprio** | documentado: cada pasta tem login, ajustes e histórico separados, e serve a contas lado a lado [F: code.claude.com/docs/en/authentication e /env-vars] | baixo, se a variável for definida só naquele atalho. Exige instalar ou localizar o programa e começar sem as skills (copiar em cópia) |
| Aplicativo de desktop com a segunda conta | nas partes lidas da documentação não achei modo lado a lado. Definir `CLAUDE_CONFIG_DIR` como variável do usuário do Windows **afetaria também o aplicativo atual** | alto; não fazer sem teste isolado |
| Outro usuário do Windows | isolamento forte | baixo, mas não é a preferência |
| Segunda conta só no navegador | simples | nenhum; sem skills nem arquivos locais |

Mesmo com pastas separadas continuam **compartilhados**: arquivos e Drives, `CLAUDE.md` dos projetos, programas globais, Adobe, navegador e `~/.codex`. Duas contas escrevendo no mesmo Hub exigem a regra de um dono por arquivo.

**Places OS:** independente. Não entrei no ambiente nem no perfil de homologação; nada dele entra em migração automática.

## 10. Riscos e lacunas
| # | Risco ou lacuna | Consequência | Grau |
|---|---|---|---|
| 1 | Cópia local desatualizada, sem criptografia, no mesmo computador; `D:\HOMOLOG_VOZ`, `D:\HUB_PILOTO_WEBPERF` e `D:\HUB_HOMOLOG_CODEX` fora dela | perda de trabalho recente ou de tudo num sinistro | alto |
| 2 | Método preso a projetos e conversas | queda de qualidade em projeto novo ou em outra conta | alto |
| 3 | Nenhuma comparação controlada | decisões sobre skills por impressão | alto |
| 4 | Descoberta degradada por excesso de skills | capacidade instalada que não é usada | médio-alto |
| 5 | Memórias e handoffs de projeto contêm ordens amplas de autonomia ("não pedir permissão", assumir a tela) | se virarem skill genérica ou forem importados, ampliam o comportamento em contexto indevido | médio-alto |
| 6 | Hub sem Git e com várias sessões escrevendo | sobrescrita sem retorno simples | médio |
| 7 | Licenças não informadas | impedimento para distribuir | médio |
| 8 | Dependência de caminhos e letras de unidade | scripts quebram em outro ambiente | médio |
| 9 | Retorno por interface (Flow, ChatGPT) | fluxo frágil | médio |
| 10 | Sem RAG nem índice de repertório | reencontrar referência depende de memória | médio |
| 11 | Pacotes e textos de instrução sem recebimento controlado | instalação global ampla e competências sem registro | médio-alto |
| 12 | Pendências de segurança já registradas (`SECURITY-POLICY.md`) | — | acompanhar |

## 11. Recomendações priorizadas [P]
**Primeiro (protege o que existe)**
1. Atualizar a cópia local e criar a segunda cópia criptografada fora do computador; incluir ou documentar as três pastas de D:.
2. Formalizar os itens 1 a 3 e 5 da tabela do §7, a partir de evidência, sem copiar dados de cliente.
3. Revisar memórias e handoffs antes de reutilizar: separar método de autorização local.

**Depois (melhora a escolha de competências)**
4. Medir o consumo com `/context`, `/doctor` e `/skill-doctor`.
5. Reduzir o que disputa descrição: desligar por projeto os plugins sem uso; `name-only` nas subskills do Remotion. Uma mudança por vez, com retorno.
6. Gerar o índice de roteamento a partir do Hub (job → skill principal, estado de homologação, playbook), no lugar do índice manual.
7. Adotar o método de recebimento do §6.
8. Rodar E1 (sites), E5 (vídeo) e E9 (agentes) com avaliação cega.

**Mais adiante**
9. Corrigir a exportação portátil (excluir `10-Arquivo`, lista de permissão) e só então criar o repositório privado.
10. Pilotar a segunda conta pelo programa de linha de comando, em pasta separada, com material fictício.
11. Avaliar busca sobre o patrimônio (começar por busca textual em cases e playbooks).

## 12. Decisões que dependem de você
| # | Decisão | Envolve |
|---|---|---|
| 1 | Novo backup local e segunda cópia criptografada externa | gravação; talvez um disco |
| 2 | Autorizar a formalização do Método Ímã (começando por quais itens) | só escrita no Hub |
| 3 | Adotar o recebimento controlado de ZIPs | regra nas instruções (parte fora do Hub) |
| 4 | Ajustar plugins e skills visíveis | mudança global ou por projeto |
| 5 | Rodar as comparações | consumo de tokens |
| 6 | Criar repositório privado | serviço externo; depende do item de exportação |
| 7 | Pilotar a segunda conta | segunda assinatura, instalação do programa, login feito por você |
| 8 | Continuidade das pendências 2 a 22 de `DECISIONS.md` | várias |

## Anexo: como conferir
| Afirmação | Evidência |
|---|---|
| Visibilidade das skills | anexos `skill_listing` nas transcrições em `%USERPROFILE%\.claude\projects`; CSV |
| Uso de skills, MCPs e contexto | mesmas transcrições; scripts temporários desta sessão (não preservados no Hub) |
| Regras de descoberta e de contas | code.claude.com/docs/en/skills, /authentication, /env-vars, /desktop (lidas em parte) |
| Inventário e versões | `10-Arquivo/baseline`, `SKILLS-REGISTRY.json` |
| Cópia local | `preservar.py verificar`: versão `20261205-034332`, 6.872 arquivos, 0 com problema |
| Portabilidade | `preservar.py portatil` (simulação) |

## 13. Integração bidirecional Claude ⇄ Codex

### 13.1 Requisito incorporado

O Skill Hub e o Migration Kit passam a ter como requisito prioritário uma camada de conhecimento compartilhada entre Claude e Codex. A primeira finalidade é recuperar retroativamente o patrimônio intelectual, criativo e técnico existente no Claude e nos projetos anteriores. A segunda é disponibilizar esse patrimônio no Codex por arquivos, adaptadores e registros de continuidade. A terceira é devolver ao Hub as melhorias homologadas em qualquer plataforma.

O fluxo deve funcionar por arquivos compartilhados, scripts locais, locks, registros versionados e mecanismos nativos. A entrada de cada projeto deve consultar o índice local sem depender de uma consulta manual ao chat do Hub. Places OS permanece fora do acervo compartilhado, com namespace, dados, agentes, memórias e homologações próprios.

### 13.2 Evidências e limites

O registro mestre contém 2.284 skills, o registro de agentes contém 56 itens e o registro de MCPs contém 72 servidores. O pacote candidato `11-Distribuicao/pacotes/codex-web-v0.1` contém seis skills próprias do Método IMA, quatro complementos copiados, ferramentas, modelos de projeto, continuidade e instalação por projeto. Ferramentas e instalação foram ensaiadas em ambiente isolado, mas nenhum modelo do Codex produziu uma entrega homologada.

O Método IMA está parcialmente formalizado em cases, playbooks, contratos visuais, scripts, critérios de QA e no pacote `codex-web`. Taste tem alto valor criativo, contenção aplicada e nenhuma homologação no Codex. Impeccable possui muitas cópias e variantes, scripts e possível download. Frontend Design tem homologação funcional preliminar. UI Animation exige revisão de scripts, processos e dependências. Remotion tem skills diretamente compatíveis e outras dependentes de rede, scripts, chaves ou licença. HyperFrames depende de runtime, rede e processo. FFmpeg pode ser tratado como CLI parametrizada. Superpowers está desligado e só possui evidência parcial de procedimento.

### 13.3 Equivalências que não devem ser confundidas

| Tipo | Critério |
|---|---|
| Equivalência de capacidade | as duas plataformas conhecem o mesmo objetivo, método, entradas e critérios |
| Compatibilidade técnica | o artefato carrega e executa após adaptar formato, caminho, permissões e autenticação |
| Equivalência de qualidade | as entregas atingem os mesmos critérios de aceite e detectam os mesmos defeitos em comparação controlada |

O pacote Codex atual demonstra capacidade parcial e compatibilidade parcial. A equivalência de qualidade continua pendente e será declarada somente por E1, E2, E5 e regressões equivalentes.

### 13.4 Fonte canônica e adaptadores

Cada capacidade reutilizável deve ter um registro estável com `capability_id`, versão, finalidade, etapas, fontes, hashes, autor, licença, dependências, sensibilidade, evidências, estado de compatibilidade e adaptadores Claude e Codex. O `SKILLS-REGISTRY.json` permanece índice de descoberta. O conteúdo canônico deve guardar método, critérios, playbooks, modelos, scripts e referências sanitizadas.

Skills Markdown sem dependência de plataforma podem ser reutilizadas. Agentes, MCPs, hooks, `allowed-tools`, autenticação e descoberta exigem adaptadores. Scripts precisam de caminhos parametrizados, licença e limites de execução. RAG continua fora do escopo de infraestrutura nova. O primeiro índice será lexical e versionado a partir dos registros existentes.

### 13.5 Recuperação retroativa

| Ordem | Entrega | Evidência de aceite |
|---|---|---|
| R0 | inventariar históricos, memórias, scripts, decisões, críticas, referências, testes e métodos dos projetos Claude | origem, hash, sensibilidade e destino por item |
| R1 | transformar crítica em regra, portão, teste ou critério; formalizar IMA, Adobe, render, QA e continuidade | leitura a frio sem depender da conversa original |
| R2 | ampliar `codex-web-v0.1` para trilhas web, audiovisual, Adobe e engenharia | manifesto, adaptadores e fixtures sem instalação global |
| R3 | emitir índice e roteador para cada projeto e registrar toda consulta | entrada de projeto gera log local |
| R4 | devolver submissões do Codex ao Hub e propagar versões homologadas | hash, lock, changelog e regressão |

Taste e Impeccable entram primeiro como repertório, vetos, critérios e `craft-floor`. Scripts, gates, executáveis e downloads ficam em trilha de homologação. Remotion, HyperFrames e FFmpeg são separados por criação, render, legendas, inspeção e runtime. Superpowers é tratado como procedimento e adaptação de plugin, sem ativação automática.

### 13.6 Descoberta e continuidade

Cada projeto recebe um índice derivado, uma entrada de início e um roteador que usa intenção, etapa, complexidade, dependências e complementaridade. A arquitetura permite carregar Taste, Frontend Design, Impeccable, UI Animation e IMA QA em etapas diferentes do mesmo workflow. O roteador registra timestamp, fingerprint, versão do índice, capacidades selecionadas e complementares.

O handoff comum deve conter projeto, etapa, arquivos, decisões, critérios, estado, evidências, hashes, capacidades usadas, plataforma, modelo, pendências e próximo passo. Transcrições, credenciais, cookies e segredos ficam fora. A plataforma seguinte retoma pelo arquivo, sem consultar o chat anterior.

### 13.7 Drive, GitHub e segurança

O Drive permanece área de trabalho do Hub e guarda artefatos grandes. GitHub privado pode receber uma exportação por lista de permissão com método sanitizado, adaptadores, scripts próprios, manifests, testes, locks e changelog. O fluxo de retorno é por submissão revisada, não por espelhamento cego.

São obrigatórios classificação de dados, lista de permissão, varredura de segredos, verificação de licença, hash, um proprietário de escrita por arquivo, detecção de conflito, atualização explícita do projeto e rollback por lock. Históricos, memórias, credenciais, clientes, quarentena, conteúdo de plugin e Places OS ficam fora do repositório compartilhado.

### 13.8 Critérios de aceitação e prioridades

1. O patrimônio reutilizável do Claude e dos projetos é inventariado com origem, hash e sensibilidade.
2. O Método IMA é lido no Codex sem depender de conversa anterior.
3. Um `capability_id` aponta para a fonte canônica e para os adaptadores das duas plataformas.
4. Claude e Codex consultam o roteador na entrada de projeto e registram a consulta.
5. Uma melhoria homologada cria versão nova sem alterar projetos presos ao lock anterior.
6. Conflitos de escrita são detectados e o rollback restaura o estado anterior.
7. E1, E2 e E5 comparam qualidade, defeitos, retrabalho e consumo por plataforma.
8. Nenhum item do Places OS entra no fluxo.

Prioridade P0 é recuperação retroativa, esquema canônico, handoff, locks, índice e roteador. P1 é ampliar o pacote candidato e criar adaptadores. P2 é homologar compatibilidade e qualidade. P3 é exportar por allowlist para GitHub privado e atualizar projetos antigos por bump explícito.

Esta seção atualiza o diagnóstico consolidado. Nenhuma instalação, publicação, autenticação ou configuração foi realizada para incorporá-la.

### 13.9 Primeira exportação canônica sanitizada

Foi criada a pasta `11-Distribuicao/pacotes/migration-kit-canonico-v0.1` a partir de uma lista de permissão. Ela contém 93 arquivos e aproximadamente 1,01 MB, distribuídos entre Método IMA, continuidade, QA, Taste, Impeccable, templates e seis ferramentas próprias de QA e inspeção.

O pacote inclui `CANONICAL-MANIFEST.json` com origem lógica, tamanho, hash da fonte, hash da exportação, transformação aplicada e exclusões. Assets, demos, scripts internos de Taste e Impeccable, executáveis, plugins, MCPs, históricos, memórias, credenciais, dados de clientes e Places OS ficaram fora.

Durante a revisão, uma referência absoluta de projeto e IDs de sessões Claude presentes no documento-fonte do Método IMA foram substituídos por uma frase genérica na cópia exportada. O arquivo de origem permaneceu intacto. A verificação posterior não encontrou caminhos Windows, identificadores de cliente, Places OS ou padrões de segredo no conteúdo exportado.

Esta exportação é documental e de ferramentas próprias. Ela ainda não é instalação Codex nem prova de equivalência de qualidade.

### 13.10 Cinco passos estáticos do inventário concluídos

O lote inicial continha 15 `capability_id`. A reconciliação estática posterior acrescentou `cap-reference-contract` e `cap-market-intelligence`, elevando a matriz e os dois adaptadores para 17 capacidades. `qa/CRITICAS-E-TESTES.md` mantém dez críticas reais convertidas em regras genéricas e `scripts/MAPA-SCRIPTS.md` registra dependências e licenças.

O índice local do roteador foi regenerado com os mesmos `capability_id` por grupo de workflow. A consulta pode carregar capacidades concorrentes e complementares em etapas diferentes, sem excluir combinações produtivas.

O lote preserva as skills originais e registra licença ou revisão necessária. Conteúdo de terceiros, plugins, assets e executáveis continuam fora da distribuição. Nenhum material de cliente ou Places OS entrou no pacote.

### 13.11 Correções estáticas do staging canônico

As correções autorizadas foram aplicadas sem instalação, publicação, alteração global ou teste de modelo. Os 16 `desktop.ini` gerados no pacote foram removidos e permanecem explicitamente excluídos pela regra do manifesto. A matriz, os adaptadores Claude/Codex e o índice foram reconciliados para 17 capacidades, incluindo `cap-reference-contract` e `cap-market-intelligence`; a inteligência de mercado foi representada somente pelo esquema `ima.market.v1` e seu hash, sem dados de cliente.

O roteador deixou de ficar isolado em `C:\Users\USUARIO\Documents\ChatGPT\Renzo\router_prototype` e passou a ser preservado em `11-Distribuicao/pacotes/migration-kit-canonico-v0.1/router/`, com código, índice, README e log local. O diretório original mantém apenas o relatório de integração e o cache gerado, sem ser a fonte canônica. O manifesto registra o caminho canônico, a origem histórica e os quatro artefatos do roteador.

A verificação estática final encontrou 102 arquivos listados no manifesto, todos presentes e com hash de exportação correspondente, sem arquivos não listados além do próprio manifesto e sem `desktop.ini`. Nenhum modelo foi executado e nenhum crédito de assinatura foi consumido.
