# Web Performance Engineering: auditoria da referência de 31 práticas

Data: 05/12/2026. Uso interno e confidencial. **Auditoria somente leitura**: nada instalado, nenhuma skill, configuração ou arquivo do site alterado, nada publicado.

> Piloto executado depois desta auditoria: [PILOTO.md](PILOTO.md). Onde houver diferença, vale o piloto.

## 1. Resposta curta

- **Nenhuma das 31 práticas está homologada como capacidade de performance.** A skill homologada `web-design-guidelines` contém regras de imagem, fonte e lista longa, mas o teste de homologação só comprovou, deste assunto, imagem sem largura e altura.
- **Já temos boa orientação de front-end**, espalhada por quatro skills instaladas e não avaliadas para performance. Falta unir, escolher quem manda em cada caso e medir.
- **As lacunas reais estão em medição** (Lighthouse não instalado, nenhum dado de usuário real) **e em itens de servidor** (timeout, pool, cache distribuído, filas, balanceamento, proximidade banco/servidor).
- **O site da Ímã já parte bem em laboratório**, mas **não está pronto para publicar**: faltam fontes no build de produção, formulário real, hospedagem e textos legais.
- Recomendação: **não instalar uma skill nova de performance agora e não substituir nada.** Consolidar como playbook do Hub, testar no site da Ímã numa cópia e só depois decidir se vira skill.

## 2. Método e limites

| Fonte | O que foi feito | Limite |
|---|---|---|
| Registros do Hub | leitura de skills, tecnologias, MCPs, agentes, cases, portões e backlog | retrato de 05/12 |
| Conteúdo das skills | busca por padrão nos textos de 501 skills fora de cache (`00-Gestao/tools/comparar_referencia.py`); 19 sem arquivo acessível | é indício textual; linhas principais abertas à mão, sem leitura integral. "Não localizado" não prova inexistência |
| Site da Ímã | leitura de código e da homologação V04; cópia temporária gerada com `build --seed --production` e analisada | usa o conteúdo de `content/`, não o banco do painel. Nenhuma medição nova em navegador |
| Medições de velocidade | reaproveitadas de `HOMOLOGACAO_V04/evidencias/qualidade.json` | laboratório, 1 execução por página; **anteriores** à correção de cortes feita depois no mesmo dia |
| Fontes oficiais | 12 páginas lidas em 05/12 por subagente (seção 11) | resumo do subagente; revalidar antes de instalar |
| Fora da auditoria | Places OS (não aberto), contas externas, conversas de chat | |

Evidências: pasta `evidencias/`.

## 3. Inventário das capacidades relacionadas

| Capacidade | Onde | Estado no Hub | O que cobre | Papel proposto |
|---|---|---|---|---|
| `frontend` (plugin zizi-skills, MIT): `web-performance.md`, `public-site-checklist.md`, `scripts/lh-audit.sh` | skills da conta/plugin | instalada, não avaliada | roteiro de medição com Lighthouse, ordem de correção, portão de regressão, imagens | **principal candidata para medir e corrigir** (exemplos em Vue; o script exige `lighthouse` instalado e não o baixa) |
| `design-taste-frontend` 2.5.1: `references/perf.md`, `scripts/perf.mjs` | `~/.claude/skills` | **risco identificado, contenção proposta e não aplicada** | orçamento de peso, imagens, fontes, CLS, tempo em Chrome sem janela (Node 22+) | referência de orçamentos; não executar o script antes de resolver a contenção |
| `impeccable` (Apache 2.0): `reference/optimize.md`, `harden.md`, `audit.md`, `adapt.md` | `~/.claude/skills` (25 variantes no acervo) | instalada, não avaliada; usada como critério na Ímã | lista ampla de otimização e robustez | complemento de consulta |
| `ui-ux-pro-max` | `~/.claude/skills` | instalada, não avaliada | regras curtas de performance, React | redundante com as acima; manter, sem papel principal |
| `web-design-guidelines` 1.1.0 | `~/.claude/skills` | **homologada (revisão de interface)** | imagens, virtualização, preconnect, preload de fonte, leitura de layout | **revisor padrão** |
| `shadcn` | `~/.claude/skills` | instalada | `Skeleton`, componentes | só em projeto que usa shadcn |
| `database-optimization` (MIT) | plugin zizi-skills | instalada, não avaliada | consultas, N+1, índices, ajuste Postgres | principal para banco (exemplos TypeORM/Postgres) |
| `code-quality`, `monitoring`, `security-and-hardening`, `service-architecture` | plugin zizi-skills | instaladas, não avaliadas | código morto (knip, ts-prune), logs e menção a OpenTelemetry, segurança | complemento pontual |
| `accessibility-audit`, `design:accessibility-review` | plugins | instaladas, não avaliadas | acessibilidade | complemento do portão |
| `frontend-design`, `motion-design` | `~/.claude/skills` | homologadas (escopo limitado) | direção visual; planejamento de movimento | **preservar**; performance não as substitui |
| `emil-design-eng`, `ui-animation` | `~/.claude/skills` | instaladas | polimento e animação | preservar |
| `claude-api` | skill embutida do Claude Code (fora do registro) | disponível na sessão | streaming de respostas de IA | principal para produto com IA |
| `vercel-react-best-practices` / `react-best-practices` (MIT na origem) | **só em cache** do Codex e do Antigravity | não instalada | React e Next.js: requisições em cascata, tamanho do pacote, re-renderizações | candidata a instalação **por projeto** React/Next |
| `vercel-optimize`, `vercel-queues`, `seo-audit` e afins | só em cache | não instaladas | plataforma Vercel, filas, SEO | avaliar só quando um projeto pedir |
| Testes próprios da Ímã: `tests/perf.mjs`, `cortes.mjs`, `browser.mjs`, `e2e.mjs`, `check_seo.py`, `auditoria/a_qualidade.mjs` | projeto Ímã | método próprio, usado com evidência | celular simulado com rede lenta e CPU 4x, LCP, CLS, TBT, SEO, funcional | **ativo mais valioso**; generalizar por cópia |
| Navegador interno e Claude in Chrome | aplicativo | plataforma | inspeção, rede, console, larguras | apoio |
| Chrome sem janela, Node 26, Python/Pillow, FFmpeg | máquina | usados com evidência | medição, capturas, imagens e vídeo | base, sem instalar nada |

Agentes: nenhum agente pessoal ou especializado em performance localizado. MCP: nenhum específico de performance. RAG: não implementado no Hub. Playwright, Lighthouse e axe-core: não instalados (`where lighthouse` sem resultado).

## 4. Matriz das 31 práticas: cobertura

Classes: **ENH** existente não homologada · **PAR** parcialmente coberta · **COM** complementar (já disponível por outra capacidade) · **RED** redundante entre skills · **AUS** ausente (a lista pedida não tinha essa categoria; usá-la evita chamar de parcial o que não existe) · **NA** não aplicável ao site da Ímã.
Nenhuma prática foi classificada como homologada, candidata à substituição ou incompatível: não há teste comparativo que sustente substituição.

| # | Prática | Classe | Evidência (skill: arquivo) | Sobreposição | Lacuna real | Site da Ímã |
|---|---|---|---|---|---|---|
| 1 | Skeleton | ENH, RED | shadcn: SKILL.md; impeccable: harden.md; ui-ux-pro-max: quick-reference.md | 3 skills | critério de quando não usar | NA (HTML pronto) |
| 2 | WebP e AVIF | ENH, RED | frontend: public-site-checklist.md; Taste: perf.md; impeccable: optimize.md; ui-ux-pro-max | 4 skills | conversão e comparação visual padronizadas | parcial: WebP sim; sem AVIF; 0 de 601 `img` com `srcset` |
| 3 | Chamadas duplicadas | AUS nas instaladas | só na skill Vercel em cache | nenhuma | regra e teste | NA hoje |
| 4 | Debounce | ENH | impeccable: harden.md; ui-ux-pro-max | 2 | teste | NA (sem busca) |
| 5 | Paginação | PAR | database-optimization; impeccable: harden.md | baixa | contrato de API paginada | painel: contatos limitados a 500, sem páginas |
| 6 | CDN | PAR | impeccable: optimize.md; frontend: web-performance.md passo 5 | 2 | escolha e configuração | não publicado |
| 7 | Filas | AUS | só menção; `vercel-queues` em cache | nenhuma | desenho de filas | NA |
| 8 | N+1 | ENH | database-optimization: SKILL.md | baixa | detecção por teste | achado menor: `core/admin.py:276` refaz a consulta a cada etapa do funil |
| 9 | Brotli/Gzip | PAR | frontend: web-performance.md; impeccable | 2 | verificação automática de cabeçalho | **não há** (R51). Texto do build: ~1,19 MB para ~0,39 MB com gzip |
| 10 | Redis | AUS | só em diagramas | nenhuma | nenhuma enquanto não houver projeto que peça | NA |
| 11 | Dependências sem uso | ENH | code-quality: dead-code.md; impeccable: audit.md | 2 | incluir arquivos de mídia órfãos | sem pacotes npm; `pattern-concentric.webp` e `pattern-waves.webp` (1,17 MB) vão no build sem citação |
| 12 | Timeout em API externa | PAR | ui-ux-pro-max cobre só o aviso na tela | baixa | **regra de timeout, repetição e idempotência** | `start.js` envia o formulário por `fetch` sem timeout |
| 13 | Streaming de IA | COM | claude-api (embutida); shadcn: rules/chat.md | baixa | teste de interrupção e erro | NA |
| 14 | Atualização otimista | ENH | impeccable: harden.md; skills de interação | 2 | quando é proibida | NA; não usar no envio do formulário |
| 15 | Lazy loading | ENH, RED (revisão por skill homologada, regra não testada) | web-design-guidelines: command.md; frontend; Taste; impeccable | 4+ | teste com defeito semeado | parcial: 466 de 601 (os demais podem ser acima da dobra; conferir) |
| 16 | Requisições em paralelo | PAR | frontend: web-performance.md (cascatas); impeccable; Vercel em cache | média | regra fora de React | NA (estático) |
| 17 | Índices | ENH | database-optimization (+ postgres-tuning.md) | baixa | bancos além de Postgres | SQLite sem índice declarado além das restrições; volume atual não pede |
| 18 | OpenTelemetry | PAR | monitoring: uma regra "se um dia" | baixa | implantação | NA |
| 19 | Servidor perto do banco | AUS | não localizado | nenhuma | item de checklist de arquitetura | NA (SQLite no mesmo processo) |
| 20 | Renderização no servidor/build | ENH | frontend: SKILL.md e web-performance.md | baixa | critério por tipo de projeto | **já atende**: HTML gerado no build, texto sem JavaScript |
| 21 | Scripts de terceiros depois | ENH | ui-ux-pro-max; impeccable; frontend | 3 | consentimento junto | sem terceiros hoje; exigir ao ligar medição ou pixel |
| 22 | Divisão de JavaScript | ENH | frontend: web-performance.md; impeccable | 3 | só para apps com bundler | **já atende**: arquivos por página, 39 KB no total |
| 23 | Virtualização | ENH (regra em skill homologada, não testada) | web-design-guidelines; impeccable; ui-ux-pro-max | 3 | teste | NA |
| 24 | Só colunas necessárias | PAR | database-optimization | baixa | regra explícita e teste | `SELECT *` no painel; irrelevante no volume atual |
| 25 | Pool de conexões | AUS | não localizado | nenhuma | regra para Postgres e serverless | NA (SQLite) |
| 26 | Re-renderizações | ENH | impeccable: audit.md; ui-ux-pro-max (React); Vercel em cache | 3 | roteiro com profiler | NA (sem framework) |
| 27 | Cache no navegador | PAR | frontend: web-performance.md passo 5 | baixa | versionar arquivo antes de cache longo | **não há**: tudo `no-store` no servidor local; nomes sem hash |
| 28 | Várias instâncias | AUS | só em diagramas | nenhuma | nenhuma até haver aplicação que peça | NA |
| 29 | Fontes próprias e pesos | ENH, RED | Taste: perf.md (máx. 4 arquivos); impeccable; frontend; web-design-guidelines | 4 | licença e subconjunto | **bloqueio**: 70 de 75 páginas pedem `/_fonts/`, que não vai no build; 9 páginas usam Google Fonts; arquivos OTF/TTF |
| 30 | Usuários reais (RUM) | AUS | não localizado; só aviso de que laboratório não é campo | nenhuma | **coleta de LCP, INP, CLS** | sem dado (site não publicado) |
| 31 | Celular e rede lenta | ENH (método próprio) | Ímã: tests/perf.mjs; impeccable: adapt.md | média | aparelho físico, Safari | laboratório sim; aparelho físico não |

Contagem pela primeira classe: **ENH 15** (1, 2, 4, 8, 11, 14, 15, 17, 20, 21, 22, 23, 26, 29, 31) · **PAR 8** (5, 6, 9, 12, 16, 18, 24, 27) · **AUS 7** (3, 7, 10, 19, 25, 28, 30) · **COM 1** (13).

## 5. Matriz: aplicação, instalação, teste e impacto

Tipos: **LP** landing · **INS** institucional · **IMO** imobiliário · **INT** internacional · **ECO** e-commerce · **APP** aplicação web · **SaaS** · **IA** produto com IA. "Todos" = os oito.
Impacto: T técnico · O operacional · $ financeiro. B baixo, M médio, A alto. São estimativas, não medições.

| # | Ativar quando | Tipos | Instalar/configurar | Teste proposto | T/O/$ |
|---|---|---|---|---|---|
| 1 | dado chega depois da tela | ECO APP SaaS IA | não | rede lenta: sem salto (CLS) e sem piscar em resposta rápida | B/B/B |
| 2 | sempre que houver foto | Todos | Pillow disponível; suporte AVIF a conferir | peso antes/depois e comparação visual lado a lado | A/B/B |
| 3 | interface que consome API | APP SaaS IA ECO | biblioteca do próprio framework | contar pedidos idênticos na aba de rede | M/B/B |
| 4 | busca ou autocomplete | IMO ECO APP SaaS | não | digitar 10 letras: pedidos e ordem das respostas | M/B/B |
| 5 | listas que crescem | IMO ECO APP SaaS | não | 10 mil registros fictícios: tempo e peso | A/M/B |
| 6 | site publicado | Todos | hospedagem com CDN | cabeçalhos e TTFB de duas regiões | A/M/B |
| 7 | tarefa lenta ou sujeita a falha | ECO APP SaaS IA | serviço de fila, **só se pedir** | derrubar o consumidor: nada se perde, nada duplica | A/A/M |
| 8 | banco relacional com listas | ECO APP SaaS IMO | não | contar consultas por tela com 1 e 100 itens | A/B/B |
| 9 | publicado | Todos | opção da hospedagem | `content-encoding` em HTML, CSS, JS, SVG | A/B/B |
| 10 | leitura cara e repetida **medida** | ECO SaaS APP IA | Redis gerenciado, **só com prova** | latência e acerto; invalidação correta | A/A/M a A |
| 11 | antes de entregar | Todos | knip só em projeto JS | lista de órfãos, conferida à mão antes de remover | B/B/B |
| 12 | qualquer chamada externa | Todos com integração | não | serviço que não responde: erro claro, sem duplicar envio | A/B/B |
| 13 | texto gerado por IA | IA SaaS APP | não | tempo até o 1º trecho; cancelar; cair a conexão | M/M/B |
| 14 | ação reversível e frequente | APP SaaS ECO | não | forçar erro: tela volta ao estado real | M/M/B |
| 15 | imagens abaixo da dobra | Todos | não | atributo presente; imagem do LCP **sem** lazy | M/B/B |
| 16 | chamadas independentes | APP SaaS ECO IA | não | cascata na aba de rede | M/B/B |
| 17 | consulta lenta medida | ECO APP SaaS IMO | não | plano de execução antes/depois | A/M/B |
| 18 | vários serviços | SaaS IA APP | SDK e destino dos dados, **só se pedir** | um pedido rastreado de ponta a ponta | M/A/M |
| 19 | banco remoto | ECO APP SaaS IA | escolha de região | tempo de ida e volta | A/B/B |
| 20 | conteúdo público e SEO | LP INS IMO INT ECO | conforme o framework | ler a página sem JavaScript | A/M/B |
| 21 | analytics, pixel, chat | Todos | consentimento | TBT e pedidos antes do consentimento (zero na Europa) | A/B/B |
| 22 | app com bundler | ECO APP SaaS IA | configuração do bundler | tamanho por rota | A/M/B |
| 23 | mais de ~50 itens pesados | IMO ECO APP SaaS | biblioteca ou `content-visibility` | rolagem com 5 mil itens; busca da página e teclado | M/M/B |
| 24 | consultas em listas | ECO APP SaaS | não | bytes por resposta | M/B/B |
| 25 | muitas conexões ou serverless | ECO APP SaaS IA | pooler do provedor | carga fictícia sem estourar conexões | A/M/B a M |
| 26 | lentidão **medida** em interação | APP SaaS ECO | não | profiler e INP antes/depois | M/M/B |
| 27 | publicado | Todos | nomes versionados + cabeçalhos | 2ª visita; nova versão aparece | A/B/B |
| 28 | tráfego ou disponibilidade pedem | ECO SaaS | plano de hospedagem | derrubar uma instância | A/A/A |
| 29 | fonte de marca | Todos | licença web; subconjunto se a licença permitir | sem pedido externo; sem salto; acentos inteiros | A/M/variável |
| 30 | publicado com visitas | Todos | `web-vitals` (Apache-2.0) + endpoint + privacidade | evento chega; p75 por aparelho | A/M/B |
| 31 | sempre | Todos | não; aparelho real para o aceite | perfil lento fixo + um Android e um iPhone | A/M/B |

Perfil mínimo por tipo (o resto só entra se a arquitetura pedir):

| Tipo | Sempre | Se houver |
|---|---|---|
| LP, INS | 2, 6, 9, 11, 15, 20, 21, 27, 29, 30, 31 | 12 (formulário ou integração) |
| IMO | os de LP | 4, 5, 8, 17, 23 (busca e catálogo) |
| INT | os de LP | CDN com pontos nos mercados atendidos e medição por país |
| ECO | os de LP + 5, 8, 12, 17, 24 | 1, 3, 4, 7, 10, 14, 19, 22, 25, 28 |
| APP, SaaS | 3, 5, 8, 9, 12, 16, 17, 22, 24, 27, 30, 31 | 1, 4, 7, 10, 14, 18, 19, 23, 25, 26, 28 |
| IA | os de APP + 13 | 7, 18 |

## 6. Recomendações

**Manter (sem tocar):** `frontend-design`, `motion-design`, Taste, Impeccable, `emil-design-eng`, `ui-animation`, método e testes próprios da Ímã, portões G0–G8.

**Integrar (camada do Hub, sem editar skill de terceiro):** playbook 11 (`../../07-Base-de-Conhecimento/Playbooks/PLAYBOOKS-CANDIDATOS.md`) e portão G9 (`../../QUALITY-GATES.md`), com esta precedência quando as skills divergirem:
1. Pedido e design aprovados pelo usuário.
2. Metas do projeto (tabela da seção 8).
3. Medir e corrigir: `frontend/web-performance.md`. Revisar: `web-design-guidelines`. Banco: `database-optimization`. IA: `claude-api`.
4. Taste, Impeccable e ui-ux-pro-max: consulta.

**Complementar depois, com autorização e teste:** Lighthouse (Apache-2.0, Node 22+), axe-core (MPL-2.0), `web-vitals` (Apache-2.0, ~3 KB, mede INP), Lighthouse CI quando houver repositório, Playwright (Apache-2.0) apenas se Safari/WebKit e Firefox entrarem no aceite, skill React da Vercel (MIT) só dentro de projeto React/Next.

**Substituir:** nada. **Rejeitar por ora:** Redis, filas, OpenTelemetry, balanceamento e observabilidade paga como padrão; criar skill nova antes de o playbook passar no piloto; instalar globalmente skills em cache.

## 7. Plano de homologação

| Etapa | O que | Passa se | Precisa de autorização |
|---|---|---|---|
| H0 | decidir a contenção das três skills (pendência anterior) | decisão registrada | sim |
| H1 | página fictícia com defeitos de performance semeados; revisar com `web-design-guidelines`, `frontend` e Impeccable | defeitos achados por skill, falsos positivos contados | sim (tokens) |
| H2 | instalar Lighthouse em versão fixada, em pasta isolada (`npm`, sem global); rodar em página fictícia | 3 execuções, mediana, resultado repetível | sim (instalação) |
| H3 | **cópia** do site da Ímã: linha de base, uma correção por vez | métrica melhora, testes existentes passam, comparação visual aprovada por pessoa | sim (escrever na cópia; tokens) |
| H4 | levar correções aprovadas ao projeto, com ponto de recuperação | G4, G6, G7 | sim |
| H5 | publicar e medir campo | PageSpeed/CrUX quando houver dado; RUM próprio | sim (publicação) |
| H6 | promover o playbook; avaliar transformá-lo em skill com Skill Creator | usado com sucesso em 2 projetos | sim |

Regressão visual sem instalar nada: capturas em 375, 768, 1280 e 1440 pelos scripts já existentes, comparadas com Pillow; movimento conferido por gravação. Diferença não explicada reprova.

## 8. Metas e linha de base

**Campo (p75, celular e computador separados):** LCP ≤ 2,5 s · INP ≤ 200 ms · CLS ≤ 0,1 (web.dev). **Hoje não existe dado de campo.** Sites com pouco tráfego podem não aparecer no CrUX; por isso o RUM próprio.

**Laboratório:** serve para comparar antes e depois. INP não é medido; TBT é só um indício.

| Ímã V04, celular simulado (390 px, 1,6 Mbps, 150 ms, CPU 4x, servidor local sem compressão, 1 execução, 05/12) | Resultado |
|---|---|
| Medições | 35 (7 tipos de página × 5 mercados) |
| Maior LCP | 2,43 s |
| CLS acima de 0,1 | `/us/blog/` 0,16 e `/it/blog/` 0,169 |
| Maior TBT | 192 ms |
| Página mais pesada | 2,36 MB (identidade visual) |
| Web design: maior elemento é o pôster do vídeo | LCP 2,25 a 2,28 s |
| Nota Lighthouse / PageSpeed | **não executados** |

Ressalva: foi medido com as fontes oficiais instaladas neste computador. O build de produção não as leva, então esses números **não representam o site que seria publicado hoje**.

## 9. Proposta para o site da Ímã (piloto)

| Ordem | Ação | Práticas | Risco ao design | Custo |
|---|---|---|---|---|
| P0 | Confirmar licença web das fontes (Maglith, Neue Haas, Satoshi) e incluí-las no build; WOFF2/subconjunto só se a licença permitir | 29 | alto se trocar fonte; nenhum se licenciar | licença: não verificada |
| P0 | Escolher hospedagem e solução do formulário; publicar canal de contato, privacidade e identificação | 6, 12 | nenhum | ver seção 10 |
| P0 | Timeout no envio, mensagem de erro e reenvio sem duplicar: o servidor próprio ignora `id` repetido, mas `start.js` gera um `id` novo a cada tentativa; o reenvio precisa reaproveitá-lo | 12 | nenhum | nenhum |
| P1 | Corrigir o salto no blog (EUA e Itália): o relatório aponta os botões de categoria mudando de linha | CLS | baixo | nenhum |
| P1 | Compressão, cache e cabeçalhos de segurança (HSTS, CSP, nosniff) na hospedagem; antes do cache longo, pôr versão no nome dos arquivos | 9, 27 | nenhum | nenhum a baixo |
| P1 | Conferir e retirar do build os arquivos órfãos (patterns; os vídeos sem citação podem ser montados por código: verificar) | 11 | nenhum se conferido | nenhum |
| P1 | Hospedar as fontes das demonstrações SaaS (licença de cada uma conferida) | 29 | nenhum | nenhum |
| P2 | `srcset` nas imagens grandes, começando pela página de identidade; testar AVIF com comparação visual | 2 | baixo | nenhum |
| P2 | Reduzir o pôster do vídeo da página Web Design (é o LCP) | 2 | baixo | nenhum |
| P2 | Medição com consentimento; `web-vitals` ligado a `/api/events` (hoje o evento não carrega valor: exige mudar o contrato) | 21, 30 | nenhum | endpoint hospedado |
| P3 | Lighthouse, axe, leitor de tela, Safari, Firefox, iPhone e Android reais; Lighthouse CI quando houver git (hoje não há) | 31 | nenhum | tempo |

Demais exigências pedidas:

| Tema | Situação (homologação V04) | Próximo passo |
|---|---|---|
| SEO técnico | forte em laboratório; 5 páginas de caso saltam nível de título; nada indexado | corrigir e rodar Rich Results Test após publicar |
| Acessibilidade | checagens próprias; sem axe, leitor de tela ou zoom 200% | H2 e teste manual |
| Segurança | painel com sessão e CSRF; servidor é de desenvolvimento, sem segundo fator, limite em memória | revisão antes de hospedar o painel |
| Vídeos e animação | `preload="none"`, pausa fora da tela e com movimento reduzido | preservar; não remover movimento aprovado |
| Eficiência de JavaScript | 39 KB, por página | manter sem framework |
| Formulário e conversão | simulado em produção; eventos só locais; sem analytics | P0 e P2 |
| Testes funcionais e visuais | funcionais próprios; sem regressão visual automática; testes unitários disputam pasta | acrescentar comparação de capturas |

**Regra de preservação:** nenhuma correção altera composição, tipografia, cor ou movimento aprovados sem comparação antes/depois e aceite de uma pessoa.

## 10. Padrão para sites de clientes

| Momento | Obrigatório | Entregável |
|---|---|---|
| Planejamento | tipo de projeto, práticas ativadas (seção 5), orçamento de peso, licenças de fonte e mídia, hospedagem | ficha de uma página no briefing |
| Desenvolvimento | dimensões e formato de imagem, LCP sem lazy, terceiros adiados, timeout | revisão por `web-design-guidelines` a cada marco |
| Validação | laboratório com perfil lento fixo, 3 execuções, comparação visual, funcional, formulário de ponta a ponta | antes/depois **rotulado "laboratório"** |
| Entrega | cabeçalhos conferidos no endereço publicado; RUM ligado | relatório sem prometer nota |
| Acompanhamento | p75 de campo após volume suficiente | registro mensal |

Orçamentos iniciais **propostos, a calibrar no piloto** (página pública): transferência inicial até 1,5 MB (alerta) e 3 MB (reprova); maior imagem 350 KB / 700 KB; até 4 arquivos de fonte; CLS de laboratório ≤ 0,1; LCP de laboratório móvel ≤ 2,5 s no perfil fixo. Os limites de peso e imagem vêm de `Taste: perf.md`.
Venda: não prometer "100 no PageSpeed" nem Core Web Vitals aprovados; prometer método, relatório e metas.

## 11. Riscos, custos e dependências

| Risco | Consequência | Mitigação |
|---|---|---|
| Gancho da Taste Skill (contenção não aplicada) | comportamento automático indesejado ao usar a skill | H0 |
| Skills divergentes sobre performance | regras conflitantes no mesmo trabalho | precedência da seção 6 |
| Otimizar estragando o design | perda do que foi aprovado | regra de preservação e comparação visual |
| Apresentar laboratório como resultado real | promessa falsa a cliente | rótulo obrigatório |
| Cache longo sem versão no nome | visitante preso em versão antiga | versionar antes |
| Fontes sem licença | problema jurídico; identidade quebrada | P0 |
| Site sem controle de versão | difícil comparar e voltar | adotar git antes de H4 (R08) |
| Drive sincronizado | lentidão e conflito ao instalar `node_modules` | instalar fora do Drive |
| Dados pessoais no RUM | obrigação de consentimento e privacidade | coletar só métrica, página e mercado |
| API PageSpeed vai deixar de trazer dado de campo | integração quebraria | usar a API do CrUX |

Custos: esta auditoria não teve gasto externo (consumiu tokens da assinatura). Ferramentas sugeridas são de código aberto. Hospedagem e formulário, conforme lido pela homologação V04 (não revalidado hoje): Fly.io a partir de US$ 2,19/mês + volume; Render US$ 7/mês + volume; Hetzner a partir de € 5,49/mês. Cloudflare Pages grátis (lido hoje): 500 builds/mês, 20 mil arquivos, 25 MiB por arquivo; o site atual (241 arquivos, maior de 5,3 MB) cabe nesses limites. Termos comerciais de qualquer hospedagem: conferir na contratação. Domínio e licença de fontes: não cotados.

Fontes oficiais lidas em 05/12/2026: [web.dev/articles/vitals](https://web.dev/articles/vitals) · [CrUX](https://developer.chrome.com/docs/crux) · [Lighthouse](https://github.com/GoogleChrome/lighthouse) · [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci) · [web-vitals](https://github.com/GoogleChrome/web-vitals) · [PageSpeed API](https://developers.google.com/speed/docs/insights/v5/get-started) · [axe-core](https://github.com/dequelabs/axe-core) · [Playwright](https://playwright.dev/docs/intro) · [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · [Cloudflare Pages](https://developers.cloudflare.com/pages/platform/limits/) · [Cloudflare compressão](https://developers.cloudflare.com/speed/optimization/content/compression/)

## 12. Descoberta futura (para não esquecer)

Registrado no Hub: tecnologia no `TECHNOLOGY-REGISTRY.json`, playbook 11, portão G9, suíte E10, backlog e fluxo de entrada de referências (`07-Base-de-Conhecimento/Submissoes/MODELO.md`).
**Limite honesto:** o Hub não é carregado automaticamente em outros projetos. Para o playbook ser acionado sozinho em um trabalho de site, falta uma linha no índice `~/.claude/clickeria/INDICE-SKILLS.md`, que fica fora do Hub. Linha proposta, **não aplicada**:

```
| Performance de site ou app (planejar, medir, entregar) | playbook 11 do Claude Skills Hub | frontend (web-performance), web-design-guidelines, database-optimization |
```
