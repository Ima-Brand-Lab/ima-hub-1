# Como escolher skills, referências e forma de trabalhar

Regra única de escolha do Hub. Complementa `GUIA-START-DE-DEMANDA.md` (o que fazer) com **qual skill usar** em cada tipo de demanda e etapa.

**Estado:** consolidação de práticas já usadas (índice de skills da Clickeria, playbooks, Método IMA e o protótipo de roteador). É uma regra de trabalho, não um resultado comprovado: ninguém comparou de forma controlada o ganho de cada skill. O estado de homologação de cada skill está em `SKILLS-REGISTRY.json` e no `PAINEL.html`.

## 1. Princípios
1. **Uma skill principal por job.** As complementares entram só quando a tarefa pedir. Não carregue tudo.
2. **Precedência quando houver conflito:** design aprovado pelo cliente > metas e restrições do projeto > skill principal > demais skills como consulta.
3. **Skill homologada antes de não homologada.** Antes de acionar uma skill de terceiro, consulte `hub.py ficha <nome>`. Estados como `contencao-aplicada-nao-homologada` ou `testada-aguardando-decisao` pedem cautela e aprovação do usuário.
4. **Skill nova ou de terceiro:** passa por `09-Quarentena` (nunca executar nada de lá) e `08-Homologacao` antes de entrar em uso.
5. **Conflito de nome** entre skills bloqueia a instalação global (`hub.py compat "<projeto>"`).
6. **Sem geração paga, compra, publicação ou envio externo** sem pedido explícito.
7. **Registrar o que foi realmente usado** em `SKILLS_USO` no projeto. Isso alimenta o Hub com evidência, não com suposição.

## 2. Passo a passo da escolha
0. **Escopo:** sem instrução do usuário, entrega completa (marca: `ENTREGA-DE-MARCA.md`, seção 0). Registre escolhas em `00_INICIO.md`.
1. **Classificar o nível** (playbook 12, proposta): N0 direto · N1 verificado · N2 planejado (site com integração) · N3 orquestrado (aplicação ou plataforma). Suba de nível se houver dado de usuário, pagamento, autenticação ou integração.
2. **Identificar o tipo de job** na tabela da seção 3.
3. **Pegar a skill principal.** Confirmar o estado em `hub.py ficha <nome>`.
4. **Adicionar complementares só por etapa** (seção 4).
5. **Aplicar o playbook** do tipo de demanda (`07-Base-de-Conhecimento/Playbooks/PLAYBOOKS-CANDIDATOS.md`) e os portões `QUALITY-GATES.md`.
6. **Registrar** a escolha e o resultado.

Atalho: o protótipo `router_prototype.py` (no migration kit) sugere principal e complementares a partir de projeto, etapa e complexidade. Suas rotas são candidatas, não ordens de ativação.

## 3. Tabela de escolha por job
Fonte: índice de skills da Clickeria. `/nome` = chamada explícita do usuário.

| Job | Principal | Complementares |
|---|---|---|
| Card, post, carrossel, story estático | canvas-design | color-expert, banner-design |
| Anúncio e banner (Meta, Google, display) | banner-design | canvas-design, color-expert |
| Outdoor, panfleto, impresso | canvas-design | color-expert, pdf (sangria, área segura, resolução) |
| Infográfico, comparativo, gráfico | d3-visualization | hand-drawn-diagrams |
| Mockup de tela ou produto | mockup-device-3d | |
| Paleta, contraste, cores da marca | color-expert | |
| **Criar ou entregar uma marca (identidade visual completa)** | seguir `Playbooks/ENTREGA-DE-MARCA.md`; skills: canvas-design, color-expert, motion-design, hyperframes (motion), pdf; Adobe local (Illustrator, InDesign, Photoshop) por automação | brand-studio:*, design-skills:design-systems, mockup-device-3d |
| Reel ou vídeo comercial com motion em HTML | hyperframes | hyperframes-cli, hyperframes-registry, motion-design, animation-vocabulary |
| Vídeo em projeto Remotion existente | remotion-best-practices | remotion-captions, remotion-render, remotion-multimedia, remotion-markup |
| Montagem de fotos e clipes por roteiro | editor-video-claude | |
| Trilha, ducking, áudio | media-use | hyperframes |
| Copiar a linguagem de um vídeo de referência | reverse-any-video | style-sampling |
| Apresentação .pptx | pptx | |
| Landing page de empreendimento, resort, restaurante | design-taste-frontend | ui-ux-pro-max, emil-design-eng, ui-animation, web-design-guidelines |
| Página nova a partir de briefing | frontend-design | |
| Revisar e polir landing existente | /impeccable | web-design-guidelines |
| Projeto que já usa shadcn/ui | shadcn | |
| Relatório de campanha com gráficos | data-report | |
| Conferir ou gerar PDF | pdf | |

**Campanha com várias peças e formatos:** a tabela acima escolhe skill por peça; o processo da campanha inteira (estratégia, matriz, famílias, auditoria) está em `07-Base-de-Conhecimento/Playbooks/CAMPANHA-DO-ZERO.md`.

Regras de produção que valem para todos os jobs: preservar identidade, logos, fotos, dados comerciais e textos aprovados; usar o acervo do cliente antes de material genérico; nunca sobrescrever originais; Remotion e HyperFrames são caminhos separados (não migrar sem pedido).

## 4. Complementares por etapa (demandas web)
Seguem o Método IMA (`11-Distribuicao/pacotes/migration-kit-canonico-v0.1/method/ima/`):

| Etapa | Capacidade | Skills típicas |
|---|---|---|
| Descoberta e direção | direção visual web | design-taste-frontend, frontend-design, /impeccable, reference-design-contract |
| Implementação | desenvolvimento web | frontend-design, shadcn (se o projeto usa) |
| Refino | animação de interface | ui-animation, emil-design-eng, motion-design |
| Validação | diretrizes, performance, QA | web-design-guidelines, playbook 11 (web performance), ima-qa |

## 5. Referências: de onde tirar e como registrar
- Referência do cliente ou aprovada vem primeiro. Estilo de template não substitui a identidade do cliente.
- Referência externa nova (prática, ferramenta, repositório): seguir "Referência técnica externa" em `07-Base-de-Conhecimento/Submissoes/MODELO.md`. Ela entra como candidata, com origem, licença e dados usados.
- Cases reais de comparação: `07-Base-de-Conhecimento/Cases/`.
- Conteúdo de cliente fica no projeto; no Hub, só ponteiros e metadados.

## 6. Como trabalhar (resumo)
Briefing em arquivos com limites → uma sessão ou agente por frente, cada um na sua pasta → direção aprovada em piloto antes de multiplicar (G1) → produção por código, render e inspeção (G3) → crítica específica e refação → QA técnico separado da aprovação criativa (G4) → entrega com manifesto sha256 → registro em `STATUS`, `DECISIONS`, `SKILLS_USO`, `QA`.

## 7. Limites conhecidos
- O roteador é protótipo. O Claude não o consulta sozinho.
- A divisão `01-Skills-Mestre` / `02-Skills-Especializadas` é automática, por uso registrado, e não é selo de qualidade.
- Playbooks e portões são candidatos, ainda não validados fora do projeto de origem.
- A tabela da seção 3 vem do índice da Clickeria e deve ser revisada quando o índice mudar.
