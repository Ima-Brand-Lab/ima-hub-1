# Método IMÃ web: o que produziu a qualidade e como atravessa para o Codex

> Versão completa (com caminhos e sessões). A cópia em `11-Distribuicao/pacotes/migration-kit-canonico-v0.1/method/ima/` é a exportação sem caminhos de projeto, com o mesmo conteúdo.

05/12/2026. Fonte: estudo somente leitura do projeto do site (arquivos e transcrições), feito por um agente desta sessão; não reabri visualmente as peças nem reexecutei os testes do projeto. Confiança: **C** comprovada, **I** indicada, **H** hipótese. Uso interno. Complementa `../Cases/ima.md`.

## O que o site realmente usou
- **C** Sem framework, bundler ou `package.json`. HTML, CSS e JavaScript escritos à mão; geração em Python. **Tailwind, GSAP, Three e Lenis não foram usados.**
- **C** Sessão principal em Claude Sonnet 5.5, esforço médio. Skills acionadas: brainstorming, design-taste-frontend, web-design-guidelines, systematic-debugging. `frontend-design` **não** foi acionada neste site; Impeccable foi lida como arquivo.
- **C** Agentes para leitura de documentação, traduções e exploração, com modelos menores. Sem MCP de design, SEO ou performance. Cerca de cem imagens lidas pelo modelo.
- **C** Ferramentas próprias: cliente do Chrome para captura e medição, testes de corte, encaixe, performance, SEO e painel.

## De onde veio a qualidade
| Fator | Confiança | Como atravessa |
|---|---|---|
| Manual e ativos oficiais; uma ideia de marca traduzida em código | I | skill `ima-metodo-web`, passos 1 e 2 |
| Briefings longos com limites e portões | I | `docs/BRIEFING.md`, portões; autoria dos prompts não identificada |
| Agente construindo o próprio instrumento e olhando o resultado | C (prática) | `ferramentas/` + navegador do Codex; ciclo obrigatório |
| Defeito virando teste permanente | C | `testar_encaixe.mjs` (generaliza os testes de corte e encaixe) |
| Texto de skills visível em decisões (Taste, craft-floor, Web Interface Guidelines) | I | portar guidelines e craft-floor; Taste como braço de comparação no piloto |
| Crítica humana | C no Mapila (estética); no site da IMÃ quase não houve crítica visual (C) | portões e aceite humano |
| Capacidade do próprio modelo (parte do repertório de movimento) | H | **não se transfere**; só um piloto no Codex mede |

## Iteração e defeitos tardios
Acentos cortados em 8 páginas e um preço sem um dígito passaram por testes "sem falhas" e várias capturas; depois, um botão de pausa cobrindo a chamada em notebook. Teste de estouro não detecta corte nem sobreposição.

## O que se perde copiando só os SKILL.md
Referências e scripts das skills; ferramentas e testes do projeto; contrato visual, memória e briefings; fontes locais; mecanismos do ambiente (reanexação de skills, hooks, agentes tipados, navegador embutido, leitura de imagem, mensagens entre sessões), cuja equivalência no Codex **não foi verificada**.

## Correções a registros anteriores
Impeccable está como somente chamada manual nas configurações (explica não ter sido acionada). A `web-design-guidelines` usada no site buscava regras na rede; a instalada hoje é cópia fixada. O texto da Taste mudou em 05/12, depois do uso. A matriz de homologação do site mostra hoje 91 itens e 50 testados (o case registra 90 e 49).

## Outras capacidades encontradas além da lista pedida
Leitura de manual como imagem; instrumento próprio de captura; memória de projeto; registro de decisões com autor; coordenação entre sessões; absorção de pedidos no meio; estados honestos codificados no produto; delegação com modelo menor.

## Evidência
Sites: `H:\Meu Drive\@NEWW\@ÍMÃ JOBS\IMA_Proposta_Heitor_R01\IMA_Pilotos_Criativos_V01\WEB\WORK`. Transcrições em `C:\Users\USUARIO\.claude\projects\` (sessões `47c0912b`, `af6091e6`, `77a69d1b`, `0f87b9b6`).
