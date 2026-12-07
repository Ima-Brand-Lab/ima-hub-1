# Registro de decisões

| Data | Decisão | Quem |
|---|---|---|
| 05/12 | Backup das instalações globais | usuário |
| 05/12 | `superpowers` desligado por padrão; telemetria dele desligada | usuário |
| 05/12 | Plugin `remotion` desligado; `web-design-guidelines` 1.1.0 | usuário |
| 05/12 | Direcionamento V4: o Hub passa a governar conhecimento, capacidades e tecnologias | usuário |
| 05/12 | 7 skills homologadas (funcional preliminar), nos comportamentos, versões e escopos avaliados; `canvas-design` sem baixar fontes sem autorização; `motion-design` só planejamento e sem redistribuir | usuário (V4, seção 09) |
| 05/12 | 4 skills de plataforma registradas, sem homologação do Hub | usuário (V4) |
| 05/12 | Teste do Remotion em ambiente descartável | usuário (V4) |
| 05/12 | Contenção das três skills aplicada (gancho, versão do HyperFrames, 4 variáveis) | usuário |
| 05/12 | Registros mestre são gerados a partir de `00-Gestao/data/`; sem cópias físicas | Hub |
| 05/12 | Referência de web performance (31 práticas): auditoria somente leitura; playbook 11 e portão G9 criados como candidatos; fluxo de entrada de referências registrado | usuário (pedido) / Hub |
| 05/12 | Piloto de web performance em cópia (H1 a H3) autorizado e executado; Lighthouse 13.7.0 em pasta isolada fora do Drive | usuário |
| 05/12 | Superpowers e Agent Browser: auditoria somente leitura; registrados como candidatos; nada alterado | usuário (pedido) / Hub |
| 05/12 | Autorizado somente o T0 do Superpowers, isolado; T3 e T4 suspensos; N0 a N3 registrados como proposta transversal | usuário |
| 05/12 | Preservação local autorizada, não destrutiva e sem segredos, como estratégia permanente; HyperFrames 0.10.2 mantido em homologação parcial; nenhuma ferramenta substituída sem comparação; novos downloads, serviços e custos só com apresentação prévia | usuário |
| 05/12 | Ampliação multiplataforma: o Hub passa a preparar Claude Code e Codex; prioridade Casas MH (campanha 12/12) | usuário |
| 05/12 | Realinhamento: PSD é referência e fonte de ativos; o núcleo é o Método IMÃ de desenvolvimento web | usuário |
| 05/12 | Piloto da Casas MH roda em sessão independente no Codex, não no Hub; resultados voltam ao Hub. O pacote é seleção inicial: nada é descartado por não ter sido usado no site da Ímã; uso proporcional à landing page | usuário |
| 05/12 | Método IMÃ: transformação em conhecimento reutilizável aprovada em conceito; **a extração aguarda a auditoria independente do ChatGPT**. Autorizada só a atualização da cópia local. Suspensas novas instalações, desativações, mudanças de configuração e homologações caras; nada externo; cópia externa criptografada será autorizada à parte. Prioridade: qualidade e capacidade, descoberta das skills e economia de tokens, sem regressão | usuário |

## Pendentes de decisão
1. ~~Aplicar a contenção das três skills~~ (aplicada em 05/12).
2. Homologar `remotion-best-practices` no escopo testado, após confirmar a licença.
3. "Toque Leão" é a Toca do Leão?
4. ~~Cópia local de plugins, memórias e transcrições~~ (feita em 05/12).
5. Rodar as primeiras avaliações comparativas (consomem tokens).
6. Levar PR-01 a PR-10 ao projeto Places OS.
7. Web performance: aplicar ao site original da Ímã as correções C1, C6 e C8 do piloto (H4).
8. Incluir a linha do playbook 11 no índice `~/.claude/clickeria/INDICE-SKILLS.md` (fora do Hub).
9. Site da Ímã: licença web das fontes, hospedagem e solução do formulário.
10. Superpowers: T0 autorizado e aprovado no CLI (05/12). **T3 e T4 suspensos** até concluir a auditoria de eficiência e consumo do Hub.
11. Níveis N0 a N3: registrados como **proposta** de metodologia transversal; implementação global não autorizada. Falta aprovar conteúdo e limites de custo.
12. Agent Browser e Playwright: autorizar instalação isolada para o comparativo E12.

13. Preservação: criptografar a cópia (BitLocker no D: ou pacote com senha guardada pelo usuário) e ter uma segunda cópia fora do computador.
14. Preservação: agendar `preservar.py gravar` automaticamente (configuração persistente).
15. Gerar o primeiro pacote portátil sanitizado na pasta New (exige generalizar 81 arquivos).
16. HyperFrames: ensaiar `npm ci --offline` em pasta isolada e apontar o lançador para ela (instalação e mudança em skill ativa).
17. HyperFrames: testes de `preview`, blocos e `media-use`, com os downloads listados na ficha.

18. ~~Casas MH: piloto nesta sessão~~ (05/12: será feito em sessão independente no Codex; ver `07-Base-de-Conhecimento/Multiplataforma/CASAS-MH-ABERTURA.md`).
19. Casas MH: arquitetura do painel (preliminar: alternativa B de `07-Base-de-Conhecimento/Multiplataforma/NUCLEO-WEB.md`).
20. Instalar por projeto `axe-core` e Lighthouse; Chrome DevTools MCP só se necessário.
21. Plano do Codex para a semana da entrega (`Multiplataforma/CUSTOS.md`).
22. Repositório Git remoto privado.

23. Casas MH (06/12, decidido pelo usuário): trabalho de construção no Claude Code; Codex só para tarefas curtas. Migration Kit feito aqui, não no Codex.
24. Casas MH: atualizações do site por reenvio via CLI da Vercel ou repositório GitHub (a decidir); pop-up e IDs pelo `/admin`.
25. Casas MH: criar modelo reutilizável de painel por landing (`api/admin.js`, `api/config.js`, `api/_store.js`, `admin.html`) para as próximas landing pages.

26. Entrega de marca (06/12, pedido do usuário): todo pedido de marca segue `Playbooks/ENTREGA-DE-MARCA.md` (padrão Brand Lab: brandbook PDF+INDD, kit de logo, aplicações, motion 16:9 e 9:16, AI/PSD, tokens, QA, documentação). Um `.md`, um SVG e um HTML não são entrega de marca. Teste ruTHOR preservado como antiexemplo.
27. Escopo padrão (06/12, usuário): "entrega padrão" ou escopo não informado = entrega COMPLETA (marca, brandbook, aplicações, motion, Adobe nativos, site, tokens, documentação e QA). O agente pode fazer uma pergunta de escopo; o usuário reduz por módulo. Todo início de demanda registra skills, agentes, referências, RAG, MCPs e CLIs em `00_INICIO.md`.
28. Instruções globais do Codex (06/12, autorizado pelo usuário): criado `~/.codex/AGENTS.md` com o texto de `11-Distribuicao/pacotes/codex-web-v0.1/AGENTS-GLOBAL-PROPOSTA.md`, para o Codex ler o Hub e aplicar a entrega completa sem prompt colado. Reverter: apagar esse arquivo.
29. Local das entregas (06/12, usuário): tudo o que for criado fica em `<DEMANDAS>` (uma pasta por demanda), nunca no Hub nem em `11-Distribuicao/entregas`. O Hub só recebe aprendizado validado pelo usuário, como submissão com ponteiro.
30. Gate A com nível mínimo (06/12, usuário): presença de arquivo não basta; ver `ENTREGA-DE-MARCA.md`, seção 11. Instruções dos agentes são gerais (sem comando específico de marca ou projeto) e mandam reler o Hub a cada demanda.
31. Case de referência (06/12, usuário): o Ímã Brand Lab é o case de resultado mais assertivo (marcas, site, filme, anúncios; design, responsividade e animações). O Flex ON é desdobramento do mesmo ambiente; o Urban Garden foi importante para o desenvolvimento. É julgamento do dono, sem comparação controlada; `QUALITY-GATES.md` passa a citar o Ímã como origem.
32. Autoria e publicação (06/12, usuário): crédito de commits só do dono; qualquer IA pode commitar, dar push e fazer merge na `main` do `code-hub` sem perguntar (ver `CLAUDE.md` e `AGENTS.md`).
