# Relatório consolidado — direcionamento V4

Data: 05/12/2026, retrato por volta das 02h35. Para consultar com filtros e busca, abra `PAINEL.html`.

> Outras sessões abertas nesta mesma pasta (VoiceStudio e Web Performance) acrescentam registros em paralelo; as contagens podem mudar. O que elas fizeram não está avaliado neste relatório.

## Antes de tudo: alertas de segurança

| Componente (ativo hoje) | Gravidade | O que é preciso para dar problema | O que pode acontecer |
|---|---|---|---|
| Gancho automático da `design-taste-frontend` | alta, condicionada | usar a skill e, na mesma sessão, trabalhar numa pasta recebida de terceiro com `.taste-skill/build.json` de menos de 24 h | a página do terceiro abre sozinha num Chrome oculto e pode ler arquivos sob a pasta que o próprio projeto escolher e enviá-los para fora |
| `hyperframes` e `media-use` | alta | usar a skill normalmente | baixam e executam a versão mais nova publicada no npm |
| `hyperframes usage` (a skill manda rodar ao iniciar vídeo novo) | alta | o comando ser executado | lê o login do Claude/Codex e usa o token junto ao próprio provedor. Não há registro de que tenha rodado |
| `media-use`: geração paga | média, latente | haver chave ou login de HeyGen, ElevenLabs ou Gemini (não há hoje) | gasto sem informar o preço |

Não encontrei gate armado em nenhuma das pastas pesquisadas. Nada foi provado em execução: é leitura de código.

**Atualização: contenção aplicada em 05/12, com autorização.** O gancho foi retirado (os critérios de qualidade continuam no texto da skill), o HyperFrames foi fixado na versão 0.10.2 e quatro variáveis desligam telemetria e instalações automáticas. A tabela acima descreve o estado anterior. Continuam como risco: o comando `usage`, a geração paga e o verificador rodado à mão em projeto de terceiro. Falta conferir em sessão nova. A versão 0.10.2 foi testada com um vídeo fictício (criar, verificar e gerar funcionaram); no primeiro uso pelo caminho normal o npm vai baixar pacotes. Há cópias e desfazer. Detalhe: `08-Homologacao/investigacao-3-skills/RELATORIO.md`.

**Correções ao que informei antes:** (1) a telemetria do HyperFrames está desligada hoje na configuração local; (2) o gancho não executa um `gate.mjs` colocado dentro do projeto enquanto a cópia global estiver intacta, o risco real é o da primeira linha; (3) a origem e a licença da Taste Skill foram encontradas (`leonxlnx/taste-skill`, MIT).

Outros riscos: biblioteca `ws` no Remotion (não expor o Studio à rede); ponte local do Flow no Urban Garden com escrita liberada por CORS; riscos latentes do Places OS (item 14).

## 1. Estado do inventário
| Medida | Valor |
|---|---|
| Competências no acervo | 520 |
| Arquivos `SKILL.md` encontrados | 3.386 |
| Disponíveis globalmente / só em projetos | 353 / 45 |
| De plugins desligados | 15 |
| Só no Codex ou outros agentes / dispersas | 88 / 42 |
| Só em cache de ferramentas | 1.764 |
| Com cópias duplicadas / com versões divergentes | 432 / 123 |
| Tecnologias e capacidades registradas | 63 |
| Entradas de MCP (com chamadas registradas) | 72 (18) |
| Agentes registrados | 56 |
| Cases | 4 |

Os hashes do `skills.lock.json` conferem, e a comparação com o Golden Baseline não acusa diferença nas instalações. A varredura de pastas é das 00:53 de 05/12.

## 2. Homologação preliminar do lote 1
**Homologadas (funcionais, preliminares): 7.** `web-design-guidelines`, `frontend-design`, `motion-design` (só planejamento, sem redistribuir), `canvas-design` (sem baixar fontes sem autorização), `image-generation` (só redação de prompt), `places-entregaveis-projeto`, `editor-video-claude`. Cada uma vale para o comportamento, a versão e o escopo testados.

**Registradas como dependentes de plataforma, sem homologação do Hub: 4.** `pptx`, `built-in-browser`, `chrome-browser`, `computer-use`.

**Testada, aguardando decisão:** `remotion-best-practices`. Pacotes fixados (4.0.547), em pasta descartável, assinaturas conferidas; vídeo de 2 s correto e dois quadros idênticos entre renders. Não testados: criar projeto, Studio, legendas, mapas. Licença para empresa por confirmar.

**Com risco identificado:** as três do alerta acima.

Homologação funcional não é certificação de segurança.

## 3. Estratégia de preservação
- Backup verificado das instalações globais (05/12 02:15, 3.430 arquivos, somente leitura) e o anterior, em `10-Arquivo/backups/`.
- Retrato do ambiente com hashes e comando para detectar mudanças (`baseline.py --comparar`).
- Plano de migração (`MIGRATION-PLAN.md`) e de reversão (`ROLLBACK-PLAN.md`).
- **Não estão no backup:** conteúdo dos plugins e skills da conta, memórias, transcrições, projetos e fontes. A migração nunca foi ensaiada.

## 4. Golden Baseline identificado
70 skills pessoais, 18 da conta, 6 do Codex, 24 plugins (`superpowers` e `remotion` desligados), `CLAUDE.md` global e índice de skills, Python 3.13, Node 26, FFmpeg 9, Adobe 2026, modelos Opus 5.5, Sonnet 5.5 e Haiku 5.5.

É o retrato de hoje, não a configuração de cada sessão antiga. Os cases foram feitos antes de três mudanças autorizadas (superpowers desligado, plugin remotion desligado, web-design-guidelines atualizada); há cópias para reconstituir o anterior. Detalhe: `GOLDEN-BASELINE.md`.

## 5. Tecnologias recuperadas das conversas da Ímã
A lista preliminar coincide com a página 18 da proposta R03.1. Conferência com transcrições e arquivos:

| Afirmação | Veredito |
|---|---|
| Sonnet 5.5 | confirmada para 03 a 05/12; antes, Opus 5.5; leitura web com Haiku 5.5 |
| Agentes e subagentes | confirmada: 34 acionamentos em 12 sessões |
| Adobe, Python, Node, Chrome sem janela, FFmpeg, MCPs | confirmada |
| Taste Skill | usada como critério, sem rodar scripts e verificador |
| Impeccable | parcial: lida e aplicada à mão, nunca acionada |
| Web Design Guidelines | acionada no site, conferência por amostragem |
| HyperFrames | só consultado na Ímã; o filme teve render próprio |
| Remotion | não usado na Ímã; usado no vídeo sobre habitação em Portugal, projeto separado |
| RAG estruturado, Skill Creator, evals formais | não implementados |

Também usadas e fora da lista: motion-design, frontend-design, pptx, superpowers, places-entregaveis-projeto, Google Flow, automação Adobe, motor próprio de PDF e PPTX, memória de projeto.

## 6. Usadas, disponíveis e propostas
| Situação | Quantidade | Exemplos |
|---|---|---|
| Utilizadas com evidência | 41 | Chrome sem janela, FFmpeg, Adobe por script, motion como código, portões humanos |
| Homologadas (preliminar) | 7 | item 2 |
| Testada | 1 | plataforma de sites da Ímã (laboratório) |
| Instaladas, sem uso comprovado nos cases ou em avaliação | 3 | Remotion (usado fora dos cases), media-use, Skill Creator |
| Em investigação | 5 | HyperFrames, ViewMax, VoiceStudio, Whisper, gate de direção da Flex ON |
| Só descobertas | 5 | RAG, evals formais, After Effects, APIs no produto, Playwright |
| Em revisão | 1 | ponte local do Flow (CORS) |

A lista exata por estado está no painel, aba Tecnologias.

## 7. Configurações e combinações observadas
| Case | Modelo | Competências com uso comprovado | Agentes |
|---|---|---|---|
| Ímã | Sonnet 5.5 (antes Opus 5.5) | Taste como critério, motion-design, frontend-design, web-design-guidelines, pptx | sessões paralelas e subagentes |
| Toca do Leão | Sonnet 5.5 | motion-design; método herdado da Ímã | 1 de pesquisa |
| Urban Garden | Opus 5.5 | nenhuma skill na sessão principal | 2 genéricos |
| Flex ON | Sonnet 5.5 | frontend-design, motion-design, hyperframes | coordenador e 8 subagentes |

## 8. Os quatro cases
**Ímã.** Proposta em R01, R02, R03 e R03.1; pilotos de marca, site, plataforma e filme. Nada publicado; não encontrei resposta do Heitor. A melhora do motion **não pode ser atribuída** à skill: crítica humana, skill e nova solução mudaram juntas.

**"Toque Leão".** Provavelmente é a Toca do Leão, **não comprovado**. A Toca foi uma ampliação de marca ("A Fresta") em cerca de 1h10 em 04/12, entregue, sem aprovação registrada. Não teve calendário editorial nem estratégia comercial (o briefing excluiu). Se o trabalho que você chama de Toque Leão teve isso, é outro.

**Urban Garden.** Última entrega E19 (03/12), 209 arquivos e PDF de 72 páginas. Sem aprovação do cliente ou do diretor de criação registrada. **Atenção antes de veicular:** a E19 retirou os avisos de imagem (decisão sua, registrada), inclusive em peças com pessoas inseridas por IA. Uma sessão sobrescreveu a biblioteca criada por outra ferramenta e o original se perdeu.

**Flex ON (em andamento, não toquei).** R01 passou em 72 de 72 testes do site e foi reprovada como criação; R02 pausada e reprovada; R03 começando. O agente de controle de qualidade nunca foi disparado. **Divergência:** o controle da R01 diz que o Meta Ads não foi acessado, mas há 2 buscas na biblioteca de anúncios por esse conector.

Detalhes em `07-Base-de-Conhecimento/Cases/`.

## 9. Fatores de sucesso e evidências
| Fator | Onde | Confiança |
|---|---|---|
| Crítica humana específica seguida de refação | Ímã, Urban Garden | fortemente indicada |
| Peça matriz ou piloto aprovado por pessoa antes do volume | Urban Garden, Ímã | fortemente indicada |
| Briefings com limites e portões | Ímã | fortemente indicada |
| Ativos oficiais, scripts e motor de layout reaproveitados | Ímã, Toca | fortemente indicada |
| Uma frente por sessão, com dono único dos arquivos | Ímã, Flex ON | fortemente indicada |
| Render e inspeção antes de entregar | todos | fortemente indicada |
| Subagentes dão volume e prazo | Flex ON | comprovada; **não garantiu aceite criativo** |
| Ganho causado por uma skill específica | todos | hipotética ou não identificada |

## 10. Métodos reaproveitáveis
Dez playbooks **candidatos** (produtos digitais, branding, identidade, campanha imobiliária, interfaces, web, audiovisual, motion, Adobe, controle de qualidade) mais coordenação de agentes. Nenhum testado fora do projeto de origem. Regras específicas de cliente estão marcadas como confidenciais e não devem migrar. Ver `07-Base-de-Conhecimento/Playbooks/PLAYBOOKS-CANDIDATOS.md`.

## 11. As três skills investigadas
| Skill | O que é | Recomendação |
|---|---|---|
| `design-taste-frontend` | é a mesma "Taste Skill" da Ímã; critérios visuais mais um verificador em navegador | manter como critério, sem o gancho; verificador só manual e em projeto próprio |
| `hyperframes` | vídeo a partir de HTML, com cerca de 450 blocos | usar com versão fixada, sem `usage`, sem telemetria; envio e gasto só com autorização |
| `media-use` | busca e geração de mídia para esses vídeos | mesmos controles; teto de créditos zero até haver orçamento |

Comparação: `impeccable` sobrepõe em crítica e acabamento; `frontend-design` tem a mesma intenção, só em texto; Unslop complementa em redesenho; UI/UX Pro Max é base de consulta. Nenhuma comparação de resultado foi executada.

## 12. As dez skills novas (todas continuam em quarentena, salvo a que você já tinha)
| Recomendação | Repositórios |
|---|---|
| Pilotar em sessão isolada | unslop, humanizer, diagram-design |
| Aproveitar em parte | ui-ux-pro-max, book-to-skill, ponytail (só as skills), caveman (só o texto, nunca em criação) |
| Manter em quarentena | last30days (lê a transcrição), Scrapling (contorna bloqueios) |
| Manter desligada | superpowers; religar por projeto de código |

Ver `08-Homologacao/AVALIACAO-10-REPOS.md`.

## 13. MCPs, agentes, RAG e capacidades
- **MCPs mais chamados:** navegador do aplicativo (1.051), controle do computador (447), openbot (109), Claude in Chrome (77), Google Drive (26). Há também MCPs internos do aplicativo.
- **Agentes registrados:** Agency OS 26, B3 Hotels 12, Flex ON 9, Places OS 8, 1 de plugin. Registrado não significa usado. Não há agentes pessoais globais.
- **RAG:** não há recuperação estruturada no Hub nem nos cases. O Places OS tem recuperação lexical funcionando, quase sem conteúdo.
- Registros: `MCP-REGISTRY.json`, `AGENT-REGISTRY.json`, `TECHNOLOGY-REGISTRY.json`.

## 14. Places OS (análise consultiva, só leitura)
- Existe um núcleo local funcionando. Agentes Claude chamados um a um (Atlas, Apolo, Íris), Hermes em código, Atena via ChatGPT com transporte manual. Orfeu, Dédalo e Clio não ativados.
- Produção, agentes Adobe, acesso remoto e Mercúrio desligados.
- **A técnica está mais madura que a criação:** nenhuma competência criativa homologada profissionalmente.
- Os testes (469 relatados) não foram repetidos.
- Riscos latentes: saída de rede por script livre; acesso acumulado entre demandas; outras pastas e rede interna não sondadas; caixa de resultados gravável; sem controle de versão e backup automático; material de cliente no Drive.
- Não toquei em `D:\PLACES_HOMOLOG` nem no perfil `places_homolog`.

## 15. Oportunidades de integração
Dez propostas (PR-01 a PR-10) com evidência, riscos, testes e reversão. **PR-01 (controlar a rede) e PR-02 (retirar acesso ao encerrar demanda) antes de ligar os agentes Adobe.** Depois: isolamento ampliado, versão e backup, prova comparativa cega, calibração da Atena, transferência de identidade, conferência de textos e dados comerciais, conhecimento do Hub como pacotes por função, estado atualizado. Cada agente recebe o mínimo da sua função; quem audita não recebe o método de quem produziu. Ver `07-Base-de-Conhecimento/Places-OS-Integracao/ANALISE.md`.

## 16. Avaliações e regressão
Nove suítes (sites, branding, imobiliário, publicidade, vídeo, motion, apresentações, Adobe, agentes), comparação de uma mudança por vez e julgamento criativo cego por pessoa. **É plano: nenhuma suíte foi executada.** Ver `EVALS-PLAN.md` e `QUALITY-GATES.md`.

## 17. Painel
`PAINEL.html` ganhou: busca em tudo, Tecnologias, Relações entre tecnologia e projeto, Cases e fatores, Homologação, Segurança, Golden Baseline, MCPs, Agentes, Playbooks, Qualidade e evals, Places OS, Backlog e Portabilidade, além do filtro por pasta da biblioteca. Cores separam instalada, usada, testada, homologada, em investigação e risco. Testado num navegador sem janela: 22 abas abriram sem erro de código, e busca, filtros e ficha responderam. Não testado em celular. O painel só lê; não altera nada.

## 18. Backlog tecnológico
| Prioridade | Itens principais |
|---|---|
| P1 | conter o gancho; fixar o HyperFrames; preservar memórias e transcrições fora de pasta compartilhada; cópia local dos plugins; rede e acesso do Places OS |
| P2 | suítes de sites e de subagentes; rubrica cega; busca sobre os registros e playbooks; pilotar três skills; decidir Remotion; versionar scripts dos cases; testar voz em português |
| P3 | Skill Creator e book-to-skill; ensaiar migração; inventariar outras origens |

Lista completa: `TECHNOLOGY-BACKLOG.md`.

## 19. Limitações
- Auditorias são leitura estática; nos pacotes grandes, por busca e amostragem. Nada de risco foi reproduzido em execução.
- Não avaliei visualmente as peças dos cases.
- Conversas do ChatGPT, do claude.ai e de outro computador não foram examinadas; a apresentação Verbo e as primeiras rodadas do Urban Garden não têm transcrição aqui.
- Transcrições analisadas por contagens, nomes de ferramentas e trechos dirigidos, não lidas inteiras.
- Instalado não significa usado, e usado não prova causa.
- A Flex ON estava em andamento: o retrato é das 02h20 de 05/12.
- Servidor de rede e outros discos não foram varridos por inteiro.

## 20. Decisões que dependem de você
**A. Segurança**
1. Feito: contenção das três skills aplicada.

**B. Preservação**

2. Fazer cópia local, fora do Drive, de plugins, memórias e transcrições dos cases.

**C. Confirmações**

3. "Toque Leão" é a Toca do Leão?
4. A licença do Remotion para empresas serve à agência? Com isso, homologar no escopo testado.
5. Esclarecer a divergência do Meta Ads na Flex ON e validar os avisos de imagem do Urban Garden antes de veicular.

**D. Quando quiser avançar**

6. Rodar as primeiras comparações (consomem tokens).
7. Levar PR-01 a PR-10 ao projeto Places OS, depois da homologação em curso.

## O que mudou fora do Hub
Só a contenção autorizada (três arquivos). Nada em projetos ou no Places OS. O teste do Remotion e os testes de comportamento rodaram em pasta temporária.
