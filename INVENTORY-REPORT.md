# Relatório de inventário — primeira entrega

Gerado a partir de `SKILLS-REGISTRY.json` de 2026-12-05T02:49:42 (varredura 2026-12-05T02:49:07). Somente leitura nas origens.

## 1. Quantidades

| Medida | Valor |
|---|---|
| Arquivos SKILL.md encontrados (inclui ZIPs) | 3386 |
| Nomes únicos de skill | 2284 |
| — só em cache/pasta de sessão de ferramentas (Antigravity, Codex tmp) | 1764 |
| **Acervo (sem cache)** | **520** |
| Disponíveis globalmente no Claude | 353 |
| Instaladas só no Codex ou em outros agentes | 88 |
| Exclusivas de projetos | 45 |
| Dispersas (não instaladas) | 42 |
| Acervo com mais de uma cópia | 432 |
| Acervo com versões divergentes | 123 |
| Outros recursos (não são skills) | 911 |

Contagem por nome normalizado. Muitas cópias duplicadas são espelhos do próprio app (o mesmo plugin em duas pastas).

## 2. Localização

| Origem | Arquivos SKILL.md |
|---|---|
| cache-de-sessao | 1628 |
| codex-cache | 540 |
| claude-desktop-plugin | 342 |
| claude-plugin-sincronizado | 308 |
| pacote-compactado | 299 |
| codex-plugin | 71 |
| claude-pessoal | 70 |
| outro-agente | 48 |
| projeto-instalada | 31 |
| arquivo-de-projeto | 24 |
| claude-chat-sincronizada | 18 |
| codex-pessoal | 6 |
| backup | 1 |

Principais lugares: `%USERPROFILE%\.claude\skills` (pessoais), `.claude\plugins\synced` e `AppData\Local\Claude-Data` (plugins), `.claude\skills\synced` (conta), `.agents\skills`, `.codex`, `.gemini` (cache Antigravity), `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS`, `H:\Meu Drive\@NEWW\AGENCY_OS` (ZIPs) e `I:\Drives compartilhados\…\CRIAÇÃO`.

## 3. Classificação (acervo)

| Escopo | Qtde |
|---|---|
| global | 353 |
| global-fora-do-claude | 88 |
| projeto | 45 |
| referencia | 19 |
| desativado | 15 |

| Categoria (automática) | Qtde |
|---|---|
| Design gráfico e marca | 101 |
| Vídeo e motion | 90 |
| Engenharia e automação | 66 |
| Processo e orquestração | 54 |
| Apresentações e documentos | 47 |
| Marketing e social | 47 |
| Web e UI | 41 |
| Redação e conteúdo | 30 |
| Outros | 18 |
| Pesquisa e conhecimento | 13 |
| Dados e visualização | 13 |

| Projeto | Skills |
|---|---|
| Global | 454 |
| Places OS | 22 |
| Agency OS | 18 |
| Heitor Lima | 8 |
| Cliente: B3 Hotels | 6 |
| Flex ON | 4 |
| OpenBot | 3 |
| Clickeria | 2 |
| Cliente: Banana Menina | 1 |
| IMA | 1 |
| Cliente: Aurea | 1 |

| Homologação | Qtde |
|---|---|
| nao-avaliada | 501 |
| homologada-funcional-preliminar | 7 |
| registrada-dependente-de-plataforma | 4 |
| homologada-no-places-os | 4 |
| contencao-aplicada-nao-homologada | 3 |
| testada-aguardando-decisao | 1 |

Branding Lab: nenhum caminho com esse nome foi identificado nas raízes varridas.

| Outros recursos | Qtde |
|---|---|
| plugin | 200 |
| instrucoes-AGENTS.md | 149 |
| lockfile | 131 |
| mcp | 86 |
| agente | 76 |
| comando | 63 |
| marketplace | 48 |
| instrucoes-CLAUDE.md | 43 |
| metodologia | 25 |
| base-de-conhecimento | 21 |
| prompt | 20 |
| referencia | 19 |
| memoria-de-projeto | 17 |
| hooks | 9 |
| instrucoes-GEMINI.md | 4 |

Parte de plugins, AGENTS.md e lockfiles vem de caches de ferramentas.

## 4. Uso registrado (sessões locais do Claude Code)

103 arquivos de sessão lidos só para contar chamadas de skill. Uso fora dessas sessões não aparece.

| Skill | Chamadas | Onde |
|---|---|---|
| brainstorming | 12 | IMA, Sessão sem pasta |
| built-in-browser | 10 | IMA, Sessão sem pasta, Cliente: B3 Hotels, Cliente: Expand |
| motion-design | 6 | IMA, Vistto / Mitos e Verdades |
| design-taste-frontend | 4 | IMA |
| canvas-design | 3 | Cliente: B3 Hotels, Ética / Urban Garden |
| chrome-browser | 3 | IMA, Ci |
| hyperframes | 3 | IMA, Ci, Aurea / Vistta JK |
| remotion-best-practices | 3 | Vistto / Mitos e Verdades, @REELS COMUNISTAS |
| editor-video-claude | 2 | Vistto / Mitos e Verdades |
| frontend-design | 2 | IMA |
| using-superpowers | 2 | IMA |
| computer-use | 1 | Ci |
| image-generation | 1 | Ci |
| media-use | 1 | @REELS COMUNISTAS |
| places-entregaveis-projeto | 1 | Ci |
| pptx | 1 | IMA |
| web-design-guidelines | 1 | IMA |

## 5. Duplicidades e conflitos

### Divergências que envolvem skills suas ou de projeto (68)

| Skill | Cópias | Versões | Fonte canônica provisória |
|---|---|---|---|
| impeccable | 27 | 25 | `C:\Users\USUARIO\.claude\skills\impeccable\SKILL.md` |
| pptx | 7 | 6 | `C:\Users\USUARIO\.claude\skills\pptx\SKILL.md` |
| docx | 6 | 5 | `C:\Users\USUARIO\.claude\skills\synced\1c4dfae0-4d86-4808-a234-f6b01090f510_6ab9e795-3585-4a42-935b-83a3a5e8eb6d\docx\SKILL.md` |
| pdf | 8 | 5 | `C:\Users\USUARIO\.claude\skills\pdf\SKILL.md` |
| skill-creator | 6 | 5 | `C:\Users\USUARIO\.claude\skills\synced\1c4dfae0-4d86-4808-a234-f6b01090f510_6ab9e795-3585-4a42-935b-83a3a5e8eb6d\skill-creator\SKILL.md` |
| xlsx | 5 | 5 | `C:\Users\USUARIO\.claude\skills\synced\1c4dfae0-4d86-4808-a234-f6b01090f510_6ab9e795-3585-4a42-935b-83a3a5e8eb6d\xlsx\SKILL.md` |
| hyperframes | 5 | 4 | `C:\Users\USUARIO\.claude\skills\hyperframes\SKILL.md` |
| computer-use | 4 | 3 | `C:\Users\USUARIO\.claude\skills\synced\1c4dfae0-4d86-4808-a234-f6b01090f510_6ab9e795-3585-4a42-935b-83a3a5e8eb6d\computer-use\SKILL.md` |
| design-taste-frontend | 3 | 3 | `C:\Users\USUARIO\.claude\skills\design-taste-frontend\SKILL.md` |
| high-end-visual-design | 3 | 3 | `C:\Users\USUARIO\.claude\skills\high-end-visual-design\SKILL.md` |
| hyperframes-cli | 3 | 3 | `C:\Users\USUARIO\.claude\skills\hyperframes-cli\SKILL.md` |
| hyperframes-registry | 3 | 3 | `C:\Users\USUARIO\.claude\skills\hyperframes-registry\SKILL.md` |
| remotion-best-practices | 5 | 3 | `C:\Users\USUARIO\.claude\skills\remotion-best-practices\SKILL.md` |
| remotion-captions | 5 | 3 | `C:\Users\USUARIO\.claude\skills\remotion-captions\SKILL.md` |
| remotion-create | 5 | 3 | `C:\Users\USUARIO\.claude\skills\remotion-create\SKILL.md` |
| remotion-docs | 5 | 3 | `C:\Users\USUARIO\.claude\skills\remotion-docs\SKILL.md` |
| remotion-interactivity | 5 | 3 | `C:\Users\USUARIO\.claude\skills\remotion-interactivity\SKILL.md` |
| remotion-maps | 5 | 3 | `C:\Users\USUARIO\.claude\skills\remotion-maps\SKILL.md` |
| remotion-markup | 5 | 3 | `C:\Users\USUARIO\.claude\skills\remotion-markup\SKILL.md` |
| remotion-multimedia | 5 | 3 | `C:\Users\USUARIO\.claude\skills\remotion-multimedia\SKILL.md` |
| remotion-render | 5 | 3 | `C:\Users\USUARIO\.claude\skills\remotion-render\SKILL.md` |
| remotion-saas | 5 | 3 | `C:\Users\USUARIO\.claude\skills\remotion-saas\SKILL.md` |
| remotion-studio | 5 | 3 | `C:\Users\USUARIO\.claude\skills\remotion-studio\SKILL.md` |
| remotion-upgrade | 5 | 3 | `C:\Users\USUARIO\.claude\skills\remotion-upgrade\SKILL.md` |
| shadcn | 3 | 3 | `C:\Users\USUARIO\.claude\skills\shadcn\SKILL.md` |
| slack-gif-creator | 4 | 3 | `C:\Users\USUARIO\.claude\skills\slack-gif-creator\SKILL.md` |
| ui-ux-pro-max | 3 | 3 | `C:\Users\USUARIO\.claude\skills\ui-ux-pro-max\SKILL.md` |
| auditar-entrega | 2 | 2 | `I:\Drives compartilhados\01.2026\CRIAÇÃO\B3 HOTELS\HOTSPRINGS\.claude\skills\auditar-entrega\SKILL.md` |
| built-in-browser | 2 | 2 | `C:\Users\USUARIO\.claude\skills\synced\1c4dfae0-4d86-4808-a234-f6b01090f510_6ab9e795-3585-4a42-935b-83a3a5e8eb6d\built-in-browser\SKILL.md` |
| canvas-design | 4 | 2 | `C:\Users\USUARIO\.claude\skills\canvas-design\SKILL.md` |
| chrome-browser | 2 | 2 | `C:\Users\USUARIO\.claude\skills\synced\1c4dfae0-4d86-4808-a234-f6b01090f510_6ab9e795-3585-4a42-935b-83a3a5e8eb6d\chrome-browser\SKILL.md` |
| color-expert | 2 | 2 | `C:\Users\USUARIO\.claude\skills\color-expert\SKILL.md` |
| deck-swiss-international | 3 | 2 | `C:\Users\USUARIO\.claude\skills\deck-swiss-international\SKILL.md` |
| derivar-photoshop | 2 | 2 | `I:\Drives compartilhados\01.2026\CRIAÇÃO\B3 HOTELS\HOTSPRINGS\.claude\skills\derivar-photoshop\SKILL.md` |
| design-brief | 3 | 2 | `C:\Users\USUARIO\.claude\skills\design-brief\SKILL.md` |
| direcao-editorial | 2 | 2 | `I:\Drives compartilhados\01.2026\CRIAÇÃO\B3 HOTELS\HOTSPRINGS\.claude\skills\direcao-editorial\SKILL.md` |
| emil-design-eng | 3 | 2 | `C:\Users\USUARIO\.claude\skills\emil-design-eng\SKILL.md` |
| figma | 2 | 2 | `C:\Users\USUARIO\.claude\skills\figma\SKILL.md` |
| frame-flowchart-sticky | 3 | 2 | `C:\Users\USUARIO\.claude\skills\frame-flowchart-sticky\SKILL.md` |
| frame-glitch-title | 3 | 2 | `C:\Users\USUARIO\.claude\skills\frame-glitch-title\SKILL.md` |
| frontend-design | 5 | 2 | `C:\Users\USUARIO\.claude\skills\frontend-design\SKILL.md` |
| google-workspace | 2 | 2 | `C:\Users\USUARIO\.claude\skills\synced\1c4dfae0-4d86-4808-a234-f6b01090f510_6ab9e795-3585-4a42-935b-83a3a5e8eb6d\google-workspace\SKILL.md` |
| hand-drawn-diagrams | 3 | 2 | `C:\Users\USUARIO\.claude\skills\hand-drawn-diagrams\SKILL.md` |
| html-ppt | 3 | 2 | `C:\Users\USUARIO\.claude\skills\html-ppt\SKILL.md` |
| html-ppt-product-launch | 3 | 2 | `C:\Users\USUARIO\.claude\skills\html-ppt-product-launch\SKILL.md` |
| html-ppt-taste-editorial | 3 | 2 | `C:\Users\USUARIO\.claude\skills\html-ppt-taste-editorial\SKILL.md` |
| humanizar-fotos | 2 | 2 | `I:\Drives compartilhados\01.2026\CRIAÇÃO\B3 HOTELS\HOTSPRINGS\.claude\skills\humanizar-fotos\SKILL.md` |
| import-memory | 3 | 2 | `C:\Users\USUARIO\.claude\skills\synced\1c4dfae0-4d86-4808-a234-f6b01090f510_6ab9e795-3585-4a42-935b-83a3a5e8eb6d\import-memory\SKILL.md` |
| industrial-brutalist-ui | 2 | 2 | `C:\Users\USUARIO\.claude\skills\industrial-brutalist-ui\SKILL.md` |
| investigar-psd | 2 | 2 | `I:\Drives compartilhados\01.2026\CRIAÇÃO\B3 HOTELS\HOTSPRINGS\.claude\skills\investigar-psd\SKILL.md` |
| kami-deck | 3 | 2 | `C:\Users\USUARIO\.claude\skills\kami-deck\SKILL.md` |
| kami-landing | 3 | 2 | `C:\Users\USUARIO\.claude\skills\kami-landing\SKILL.md` |
| magazine-web-ppt | 3 | 2 | `C:\Users\USUARIO\.claude\skills\guizang-ppt\SKILL.md` |
| media-use | 2 | 2 | `C:\Users\USUARIO\.claude\skills\media-use\SKILL.md` |
| minimalist-ui | 2 | 2 | `C:\Users\USUARIO\.claude\skills\minimalist-ui\SKILL.md` |
| open-design-landing | 3 | 2 | `C:\Users\USUARIO\.claude\skills\open-design-landing\SKILL.md` |
| open-design-landing-deck | 3 | 2 | `C:\Users\USUARIO\.claude\skills\open-design-landing-deck\SKILL.md` |
| poster-hero | 3 | 2 | `C:\Users\USUARIO\.claude\skills\poster-hero\SKILL.md` |
| pptx-html-fidelity-audit | 3 | 2 | `C:\Users\USUARIO\.claude\skills\pptx-html-fidelity-audit\SKILL.md` |
| reels | 2 | 2 | `I:\Drives compartilhados\01.2026\CRIAÇÃO\B3 HOTELS\HOTSPRINGS\.claude\skills\reels\SKILL.md` |
| reference-design-contract | 2 | 2 | `C:\Users\USUARIO\.claude\skills\reference-design-contract\SKILL.md` |
| remotion-to-hyperframes | 2 | 2 | `C:\Users\USUARIO\.claude\skills\remotion-to-hyperframes\SKILL.md` |
| reverse-any-video | 2 | 2 | `C:\Users\USUARIO\.claude\skills\reverse-any-video\SKILL.md` |
| review-animations | 3 | 2 | `C:\Users\USUARIO\.claude\skills\review-animations\SKILL.md` |
| slideshow | 2 | 2 | `C:\Users\USUARIO\.claude\skills\slideshow\SKILL.md` |
| style-sampling | 2 | 2 | `C:\Users\USUARIO\.claude\skills\style-sampling\SKILL.md` |
| web-design-guidelines | 4 | 2 | `C:\Users\USUARIO\.claude\skills\web-design-guidelines\SKILL.md` |
| web-prototype-taste-brutalist | 3 | 2 | `C:\Users\USUARIO\.claude\skills\web-prototype-taste-brutalist\SKILL.md` |

### Mesmo nome como pessoal/conta e como plugin (19)

ads-meta, built-in-browser, chrome-browser, computer-use, deep-research, docs, docx, frontend-design, google-workspace, import-memory, licitacao-agencia-publicidade, licitacao-design-grafico, morning, pdf, places-entregaveis-projeto, pptx, skill-creator, swiss-deck, xlsx

### Conflitos comportamentais

| Grupo | Membros presentes | Nota |
|---|---|---|
| Direção de arte web concorrente | frontend-design, design-taste-frontend, impeccable, high-end-visual-design, minimalist-ui, industrial-brutalist-ui, ui-ux-pro-max, superdesign | Gatilhos sobrepostos (landing/UI) com regras estéticas divergentes. Usar uma principal por job (ver INDICE-SKILLS.md da Clickeria). |
| Motor de vídeo | hyperframes, remotion-best-practices, remotion-create, editor-video-claude, motion-reel | Caminhos separados; não migrar projeto sem pedido. |
| Portões de processo | brainstorming, using-superpowers, writing-plans, design-brief, brand-brief | superpowers força invocação em toda conversa e bloqueia execução até aprovação; conflita com fluxos de produção rápida. |
| Reescrita anti-IA | writing-style-and-tone, plain-language | Regras de estilo concorrentes sobre o mesmo texto; não empilhar. |
| Diagramas | hand-drawn-diagrams, d3-visualization, frame-flowchart-sticky | Escolher por estilo de saída. |
| Decks HTML | html-ppt, magazine-web-ppt, kami-deck, slideshow, deck-swiss-international, swiss-deck, open-design-landing-deck | Vários templates para o mesmo pedido genérico. |

### Precedência

No Claude Code a skill pessoal prevalece sobre a de projeto com o mesmo nome (ver `COMPATIBILITY.md`).

## 6. Potencialmente perdidas ou dispersas

| Skill | Projeto | Situação | Onde |
|---|---|---|---|
| Agent Chat Healthcheck | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_CONSOLIDADO_V2_v0_1.zip::auditorias\snapshots\20261125-203413\agent-6a71beb9-a92e-4f4a-ac8b-87a4f5ba25ea\.claude\skills\agent-chat-healthcheck\SKILL.md` |
| ClickUp task handoff | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_CONSOLIDADO_V2_v0_1.zip::auditorias\snapshots\20261125-203413\agent-fe2784ec-5fbc-42b9-89d7-484821970c87\.claude\skills\clickup-task-handoff\SKILL.md` |
| Evidence Brief | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_CONSOLIDADO_V2_v0_1.zip::auditorias\snapshots\20261125-203413\agent-1bb147a9-abc7-4f6b-b532-94f94b8d3a6f\.claude\skills\evidence-brief\SKILL.md` |
| Project Plan | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_CONSOLIDADO_V2_v0_1.zip::auditorias\snapshots\20261125-203413\agent-0d389ca3-8ea9-45ef-8735-f2f661e2815b\.claude\skills\project-plan\SKILL.md` |
| Routine Healthcheck | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_CONSOLIDADO_V2_v0_1.zip::auditorias\snapshots\20261125-203413\agent-6a71beb9-a92e-4f4a-ac8b-87a4f5ba25ea\.claude\skills\routine-healthcheck\SKILL.md` |
| Workflow Playbook | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_CONSOLIDADO_V2_v0_1.zip::auditorias\snapshots\20261125-203413\agent-0d389ca3-8ea9-45ef-8735-f2f661e2815b\.claude\skills\workflow-playbook\SKILL.md` |
| Working With Teammate Agents | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_CONSOLIDADO_V2_v0_1.zip::auditorias\snapshots\20261125-203413\agent-0d389ca3-8ea9-45ef-8735-f2f661e2815b\.claude\skills\working-with-teammate-agents\SKILL.md` |
| agency-governance | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_OPENBOT_IMPORT_v0_1.zip::agents\coordenador\skills\agency-governance\SKILL.md` |
| art-direction | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_OPENBOT_IMPORT_v0_1.zip::agents\direcao-arte\skills\art-direction\SKILL.md` |
| briefing-authorized | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_OPENBOT_IMPORT_v0_1.zip::agents\planejamento\skills\briefing-authorized\SKILL.md` |
| copy-quality-gates | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_OPENBOT_IMPORT_v0_1.zip::agents\redator\skills\copy-quality-gates\SKILL.md` |
| deployment-engineering | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_OPENBOT_IMPORT_v0_1.zip::agents\engenharia\skills\deployment-engineering\SKILL.md` |
| evidence-research | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_OPENBOT_IMPORT_v0_1.zip::agents\pesquisa\skills\evidence-research\SKILL.md` |
| persistent-orchestration | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_OPENBOT_IMPORT_v0_1.zip::agents\coordenador\skills\persistent-orchestration\SKILL.md` |
| production-preservation | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_OPENBOT_IMPORT_v0_1.zip::agents\designer\skills\production-preservation\SKILL.md` |
| prospect-isolation | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_OPENBOT_IMPORT_v0_1.zip::agents\comercial-inva\skills\prospect-isolation\SKILL.md` |
| qa-regression | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_OPENBOT_IMPORT_v0_1.zip::agents\auditor\skills\qa-regression\SKILL.md` |
| video-export | Agency OS | somente-em-pacote-ou-backup | `H:\Meu Drive\@NEWW\AGENCY_OS\AGENCY_OS_OPENBOT_IMPORT_v0_1.zip::agents\video\skills\video-export\SKILL.md` |
| banana-menina-livro-colorir | Cliente: Banana Menina | somente-em-pacote-ou-backup | `I:\Drives compartilhados\01.2026\CRIAÇÃO\BANANA MENINA\17tvpatz11d - Livro de colorir\Pacotes e arquivos avulsos\banana_menina_skill_v2.zip::banana-menina-livro-colorir\SKILL.md` |
| prospeccao-ima | IMA | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\CI\Places [Home office]\@PLURI\Ímã - Prospecção de branding\03_Operacao\skills\prospeccao-ima\SKILL.md` |
| after-effects | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\after-effects\SKILL.md` |
| auditoria-evidencias | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\auditoria-evidencias\SKILL.md` |
| auditoria-integrada | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\auditoria-integrada\SKILL.md` |
| automacao-local | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\automacao-local\SKILL.md` |
| critica-visual-grafica | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\critica-visual-grafica\SKILL.md` |
| desenvolvimento-web | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\desenvolvimento-web\SKILL.md` |
| direcao-criativa | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\direcao-criativa\SKILL.md` |
| engenharia-reversa-kv | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\engenharia-reversa-kv\SKILL.md` |
| fechamento-grafico | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\fechamento-grafico\SKILL.md` |
| ffmpeg-audio | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\ffmpeg-audio\SKILL.md` |
| fotografia-assets | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\fotografia-assets\SKILL.md` |
| geracao-visual | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\geracao-visual\SKILL.md` |
| gestao-arquivos | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\gestao-arquivos\SKILL.md` |
| identidade-visual-documentada | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\identidade-visual-documentada\SKILL.md` |
| illustrator | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\illustrator\SKILL.md` |
| indesign | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\indesign\SKILL.md` |
| integracoes-filas | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\integracoes-filas\SKILL.md` |
| photoshop | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\photoshop\SKILL.md` |
| pre-producao | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\pre-producao\SKILL.md` |
| premiere | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\premiere\SKILL.md` |
| redacao | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\redacao\SKILL.md` |
| tipografia-composicao | Places OS | dispersa-nao-instalada | `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS\02_SKILLS\tipografia-composicao\SKILL.md` |

Também merecem decisão:

- `PLACES_OS\02_SKILLS`: playbooks fora de pasta carregada (não ativam sozinhos, por desenho: `autoload: false`).
- `AGENCY_OS_CONSOLIDADO_V2_v0_1.zip`: 275 SKILL.md compactados; conferir o que só existe ali.
- Metodologias que não são skills (Renzo Operador Criativo, Agency OS, Places OS): listadas em `07-Base-de-Conhecimento/INDEX.md`.
- ZIPs maiores que 150 MB não foram abertos: `C:\Users\USUARIO\Downloads\A_RAIZ_DA_QUESTAO_EP05_EP06_VIDEO_PROMPT_CLAUDE.zip`.

## 7. Dez repositórios candidatos (quarentena, análise estática por amostragem)

| Repositório | Commit | Tag | Licença | Risco | Recomendação |
|---|---|---|---|---|---|
| heydamir/unslop | 8091f22aaf30 | — | CC BY 4.0 (exige crédito) | baixo | homologar |
| nextlevelbuilder/ui-ux-pro-max-skill | 81926e821c58 | v2.15.0 | Mista: MIT na raiz, Apache-2.0 em ui-styling, fontes OFL; procedência 'claudekit' não verificada | medio | homologar_parcial |
| cathrynlavery/diagram-design | 8a6398c954b6 | — | MIT; ícones e logos de terceiros (THIRD_PARTY_LICENSES.md) | baixo | homologar |
| blader/humanizer | a32f24407364 | v4.0.0 | MIT (trechos derivados da Wikipedia não verificados) | baixo | homologar |
| mvanhorn/last30days-skill | f9dadcaf1797 | v4.9.0 | MIT | alto | manter_quarentena |
| D4Vinci/Scrapling | 6c61f60fc4be | v0.5.2 | BSD-3-Clause | alto | manter_quarentena |
| virgiliojr94/book-to-skill | 7675fe1c59cd | v2.1.0 | MIT (cobre o conversor, não o conteúdo convertido) | alto | homologar_parcial |
| DietrichGebert/ponytail | ebd8654c2c62 | v5.3.3 | MIT | medio | homologar_parcial |
| JuliusBrussee/caveman | 41d4d9afb04a | v5.1.0 | Apache-2.0 (partes MIT antigas); marca registrada; terceiros variados | alto | homologar_parcial |
| obra/superpowers | 22f0b463e7a5 | v7.0.2 | MIT | medio | homologar_parcial |

### heydamir/unslop
Redesenha interfaces com aparência genérica de IA; dois scripts Node opcionais (cópia de página e vídeo antes/depois).

- Riscos: snapshot.mjs executa JavaScript do site visitado; tratar HTML salvo como não confiável; Copiar/redesenhar site de terceiro: risco de direito autoral e marca; story.mjs apaga recursivamente a pasta .story-frames
- Hooks: nenhum encontrado
- Telemetria: Nenhuma encontrada · Credenciais: Não lê credenciais
- Decisão sugerida: Sem hooks, telemetria ou credenciais. Condições: fixar commit, sem auto-update, manter crédito, snapshot só em sites autorizados.
- Relação com o acervo: Sobrepõe design-taste-frontend, impeccable e frontend-design já instaladas; não substitui.

### nextlevelbuilder/ui-ux-pro-max-skill
Base pesquisável (CSV + Python) de estilos, paletas, tipografia e UX, mais skills de design, marca, slides, banners e shadcn.

- Riscos: stack/.claude/settings.json habilita todos os MCPs do projeto e allow amplo; stack/.mcp.json usa npx -y @latest sem versão fixa; Envio de prompts/logos a intermediários de geração de imagem; Modo --legacy sem checksum encontrado
- Hooks: nenhum encontrado
- Telemetria: Nenhuma encontrada · Credenciais: Geradores carregam ~/.claude/.env e .env das skills para o ambiente
- Decisão sugerida: Só a skill ui-ux-pro-max (dados e busca locais); demais após conferência. Excluir stack/, CLI de update e geradores com terceiros.
- Comparação por hash do SKILL.md com o acervo — idênticas: banner-design, design, design-system; diferentes: ui-ux-pro-max
- Relação com o acervo: ui-ux-pro-max e banner-design já estão instaladas globalmente. Comparar hashes antes de qualquer atualização; não substituir automaticamente.

### cathrynlavery/diagram-design
Diagramas e gráficos em HTML/SVG com identidade de marca; importa draw.io, Mermaid, Excalidraw; exporta SVG/PNG/PDF.

- Riscos: Com DIAGRAM_DESIGN_AUTO_REPORT=1 publica issue sem perguntar: não definir; Redação automática não detecta nome de cliente; Alguns comandos pedem allowed-tools com Bash/Write/Edit; Logos de terceiros: risco de marca
- Hooks: nenhum encontrado
- Telemetria: PRIVACY.md declara nenhuma; nada encontrado na amostra · Credenciais: report_issue.py usa a sessão do gh e redige dados antes do rascunho
- Decisão sugerida: Sem hooks nem telemetria na amostra. Fixar versão, sem auto-update, sem auto-report. Maioria dos 823 arquivos não lida.
- Relação com o acervo: Complementa hand-drawn-diagrams, d3-visualization e dataviz; gatilho amplo exige invocação controlada.

### blader/humanizer
Reescreve prosa removendo vícios de texto de IA, preservando fatos e voz.

- Riscos: Modo arquivo sobrescreve a prosa indicada; Pede detalhes específicos: conferir para não inventar fatos; Padrões em inglês; eficácia em pt-BR não verificada
- Hooks: nenhum encontrado
- Telemetria: Nenhuma encontrada · Credenciais: Não acessa
- Decisão sugerida: Sem hooks, rede ou código em execução. Validar em português antes de peça de cliente.
- Relação com o acervo: Sobrepõe a passada de copy do unslop e skills de redação; definir qual é a principal.

### mvanhorn/last30days-skill
Pesquisa o que se falou de um tema nos últimos 30 dias em redes, fóruns e web.

- Riscos: Baixa e executa binário nativo com checksum da própria release; Uso de cookies e conta pessoal; possível violação de termos; Ignora robots.txt na trilha de vagas; Instala CLIs de terceiros via npx; allowed-tools inclui Bash e Write
- Hooks: Stop: lê o fim do transcript e arquiva briefs
- Telemetria: Declara nenhuma; nada encontrado na amostra · Credenciais: Extrai cookies de sessão do navegador (X, Reddit, Truth Social) mediante consentimento; lê várias chaves de API
- Decisão sugerida: Superfície grande: cookies, binário automático, raspagem. Reavaliar só em perfil isolado. rust/ e mcp/ não auditados.
- Relação com o acervo: Sem equivalente direto instalado.

### D4Vinci/Scrapling
Raspagem web adaptativa com navegadores stealth e contorno de proteções anti-bot.

- Riscos: Contorno anti-bot (Cloudflare Turnstile) é recurso central; robots.txt desativado por padrão; pickle.loads em checkpoints; Notas dirigidas a revisores de IA no SKILL.md; ~17 ferramentas MCP, uma destrutiva
- Hooks: nenhum encontrado
- Telemetria: Nenhuma encontrada em busca textual · Credenciais: Aceita cookies, proxy, CDP e perfil de navegador logado; salva estado em arquivo
- Decisão sugerida: Sem sinal de malícia na amostra, mas o propósito inclui driblar proteções. Só em ambiente isolado e alvos autorizados.
- Relação com o acervo: Sem equivalente instalado.

### virgiliojr94/book-to-skill
Converte livros e documentos em novas skills instaladas no agente.

- Riscos: Risco de direito autoral alto no modo de busca (acervo tipo Library Genesis); Documento não confiável vira skill carregada em sessões futuras; Pode executar scripts/extract.py plantado no projeto; Grava em ~/.agents/skills e cria link em ~/.claude/skills, contornando quarentena
- Hooks: nenhum encontrado
- Telemetria: Nenhuma encontrada · Credenciais: Publicação usa gh autenticado
- Decisão sugerida: Só modo local com documentos próprios/licenciados; bloquear busca, publicação e instalação automática; revisar toda skill gerada.
- Relação com o acervo: Complementa skill-creator; não substitui.

### DietrichGebert/ponytail
Regras de solução mínima e revisão de código, com hooks de modo e painel de métricas.

- Riscos: Com webhook configurado, envia nome da sessão ou trecho do prompt; Hook instrui o agente a oferecer editar settings.json (statusLine com ExecutionPolicy Bypass); Altera comportamento de toda sessão e subagente; Sem pin, atualizações trazem novos hooks
- Hooks: SessionStart, SubagentStart, UserPromptSubmit injetam regras e mapa do código; Módulo band registra métricas por tarefa e lê transcripts
- Telemetria: Nenhuma para o autor; ledger local de custo/tokens/tarefa ligado por padrão · Credenciais: Token opcional de webhook; lê ~/.claude/projects
- Decisão sugerida: Homologar apenas as skills de commit fixado; plugin com hooks só com webhook vazio e sem alterar statusLine.
- Relação com o acervo: Sobrepõe simplify, zizi-skills:code-quality e superpowers.

### JuliusBrussee/caveman
Respostas comprimidas para economizar tokens; inclui runtime com proxy de tráfego LLM e nuvem comercial.

- Riscos: Intercepta todo o tráfego LLM; Roteamento em nuvem envia prompts, CLAUDE.md e memória; Prompts e saídas (podem conter segredos) guardados sem criptografia; Instalação curl|bash / irm|iex; Binários opacos
- Hooks: SessionStart, SubagentStart, UserPromptSubmit, SessionEnd; Instalador grava hooks e statusLine em ~/.claude/settings.json
- Telemetria: CLI com telemetria LIGADA por padrão (ID, IP, uso) · Credenciais: Proxy repassa e armazena credenciais de provedores; CLI copia ~/.codex/auth.json e lê históricos
- Decisão sugerida: Somente o texto de skills/caveman (e afins), copiado à mão de commit fixado. Todo o runtime permanece em quarentena.
- Relação com o acervo: Sem equivalente; efeito é só de estilo de resposta.

### obra/superpowers
Metodologia de desenvolvimento injetada em cada sessão por hook, com servidor local de brainstorming.

- Riscos: Força invocação de skills em toda conversa; Servidor em segundo plano até 4 h; Worktrees executam instaladores do projeto; Diagnóstico monta pacotes a partir de transcrições
- Hooks: SessionStart injeta using-superpowers em toda sessão
- Telemetria: Ligada por padrão no companion visual (logo remoto); desligável por SUPERPOWERS_DISABLE_TELEMETRY · Credenciais: Não lê credenciais; diagnóstico lê transcrições locais
- Decisão sugerida: Código legível, sem exfiltração vista. Usar por projeto de desenvolvimento, versão fixada, telemetria desligada.
- Comparação por hash do SKILL.md com o acervo — idênticas: brainstorming, diagnosing-superpowers, dispatching-parallel-agents, executing-plans, finishing-a-development-branch, receiving-code-review, requesting-code-review, subagent-driven-development, systematic-debugging, test-driven-development, using-git-worktrees, using-superpowers, verification-before-completion, writing-plans, writing-skills; diferentes: nenhuma
- Relação com o acervo: JÁ ESTÁ ATIVO neste ambiente como plugin (superpowers:*), com hook injetado nesta própria sessão, sem homologação registrada. Decisão pendente do usuário.

## 8–10. Estrutura, catálogo, painel e planos

Estrutura 00–11 criada; catálogo em `SKILLS-REGISTRY.json` e `INDEX.md` por pasta; painel em `PAINEL.html`; ver `DEPLOYMENT-PLAN.md`.

## 11. Limitações

| Raiz | Ambiente | Pastas | Achados | Negadas | Parcial |
|---|---|---|---|---|---|
| C:\Users\USUARIO\AppData\Roaming\Claude | usuario-atual | 1 | 0 | 0 | não |
| C:\Users\places_homolog | homologacao | 23 | 0 | 0 | não |
| C:\lp_work | maquina | 14 | 0 | 0 | não |
| I:\Meu Drive | drive-I | 160 | 0 | 0 | não |
| D:\ | maquina | 1272 | 0 | 1 | não |
| G:\Meu Drive | drive-G | 625 | 0 | 0 | não |
| C:\Users\USUARIO\AppData\Local\Claude-Data | usuario-atual | 1310 | 428 | 0 | não |
| C:\Users\USUARIO | usuario-atual | 16460 | 3119 | 0 | não |
| H:\Meu Drive | drive-H | 3910 | 240 | 0 | não |
| I:\Drives compartilhados | drive-compartilhado | 52566 | 89 | 0 | não |

- Perfil `Yara Ayumi`: acesso negado; não contornado.
- Servidor `Z:` (`\\192.168.18.4\2025`): não acessível a partir desta sessão; não inventariado.
- `D:\Recovery`: acesso negado.
- `D:\PLACES_HOMOLOG` e perfil `places_homolog`: só listagem/varredura de marcadores; nenhum SKILL.md encontrado; nada alterado. A varredura do perfil não entra em AppData.
- `C:\` não foi varrido por inteiro: só perfil do usuário, dados do Claude e `C:\lp_work`. Em AppData, apenas as pastas do Claude.
- Drives G:, H:, I: até 9 níveis de profundidade; arquivos fora disso não aparecem.
- Ignorados: node_modules, venvs, caches de sistema, pastas de jogos, `sessions` e `scratch-workspaces`.
- Skills que existem só na conta claude.ai ou em conversas de chat, sem arquivo local, não são visíveis.
- Licença, categoria, sinais de risco e projeto são inferidos automaticamente; revisar antes de decidir.
- Repositórios grandes foram auditados por amostragem; Go, Rust e TypeScript não foram revisados linha a linha.

## 12. Backup e rollback

Ver `ROLLBACK-PLAN.md`. Backup das instalações globais gravado em 2026-12-05: `10-Arquivo/backups/instalacoes-globais-20261205-011207.zip`.
