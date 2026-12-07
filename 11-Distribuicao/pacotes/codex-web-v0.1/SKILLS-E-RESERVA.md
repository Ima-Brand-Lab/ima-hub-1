# Núcleo, complementos e reserva (05/12/2026)

**O pacote é uma seleção inicial. Não substitui nem descarta capacidade nenhuma.** Tudo continua instalado no Claude deste computador e catalogado no Hub. Não ter sido acionada no site da IMÃ não é motivo de exclusão.

## Critério
1. **Núcleo:** o que nenhuma skill existente cobria como processo da IMÃ.
2. **Complemento:** reforça o núcleo sem disputar a direção; leve de carregar.
3. **Reserva:** útil em certos trabalhos, mas disputa a direção de arte, é pesada, traz scripts, depende de download ou só serve a uma tecnologia. Entra por projeto, quando houver motivo.

## Núcleo: 6 skills escritas para o pacote
| Skill | Papel |
|---|---|
| `ima-metodo-web` | direção, construção e refinamento (principal) |
| `ima-qa-web` | revisão, testes e evidências |
| `ima-rastreamento-privacidade` | GTM, GA4, pixels, consentimento, pop-up, painel |
| `ima-publicacao-web` | hospedagem, DNS, SSL, rollback |
| `ima-continuidade` | começo, fim e troca de plataforma |
| `ima-referencias-psd` | auxiliar: ler PSD como referência |

## Complementos: 4 skills copiadas do Claude (daí as 10 do teste)
| Skill | Por que entra | Ativação no Codex | Licença vista |
|---|---|---|---|
| `web-design-guidelines` | revisão de interface; usada no site da IMÃ; homologação funcional preliminar no Claude | automática | sem arquivo na pasta |
| `ui-animation` | implementação e revisão de movimento | automática | MIT |
| `emil-design-eng` | acabamento de componentes e microinterações | automática | sem arquivo na pasta |
| `frontend-design` | segunda direção estética; homologação funcional preliminar no Claude | **só por `$frontend-design`** | Apache-2.0 |

Além delas, `--craft-floor` copia **um arquivo** de referência de acabamento da Impeccable para dentro do `ima-metodo-web` (não conta como skill).

Contagem do teste: 6 + 4 = **10 skills no projeto**. O Codex listou 13 = 9 de projeto em automático (`frontend-design` fica fora da lista) + 4 de sistema dele.

## Reserva: disponível com `--portar nome1,nome2`
Direção de arte concorrente entra sempre como **chamada explícita** (`$nome`): não ocupa a lista automática nem disputa com o método.

| Skill | Quando vale | O que pesar antes |
|---|---|---|
| `design-taste-frontend` (Taste) | crítica anti-genérico e segundo olhar na landing; há indício de que moldou decisões no site da IMÃ | cerca de 39 MB, 12 scripts e um gate de navegador; no Claude o gancho foi removido (contenção); não revisada nem testada no Codex; o texto mudou depois do uso no site |
| `impeccable` | auditoria e polimento por comandos; boas referências de acabamento, performance e robustez | no Claude é só manual; 12 scripts; no primeiro uso baixa um executável do GitHub (exige autorização). Ler as referências não exige o download |
| `ui-ux-pro-max` | consulta de padrões, paletas e UX | 39 scripts; sem licença na pasta |
| `high-end-visual-design`, `minimalist-ui`, `industrial-brutalist-ui`, `web-prototype-taste-brutalist`, `apple-design`, `kami-landing`, `open-design-landing` | quando o briefing pedir aquele estilo | uma por vez; estilo não substitui a identidade do cliente |
| `motion-design` | planejar roteiro de movimento | homologada só para planejamento; não redistribuir (licença) |
| `review-animations`, `animation-vocabulary` | revisar e nomear movimento | sem licença na pasta |
| `color-expert` | paleta e contraste | CC BY 4.0 |
| `reference-design-contract`, `design-brief` | transformar referências em contrato visual | Apache-2.0 |
| `shadcn` | projeto React com shadcn/ui | só nesse contexto; pede rede |
| `threejs`, `d3-visualization`, `mockup-device-3d`, `figma` | 3D, dados, mockup, Figma | por necessidade |
| `hyperframes`, `remotion-best-practices` e afins | vídeo da campanha, fora do site | trabalho separado |

Skills que vêm de **plugins ou da conta** do Claude (por exemplo as de design, segurança e animação de terceiros) não são copiadas por `--portar`: dependem de instalação própria no Codex e de revisão. Ver `07-Base-de-Conhecimento/Multiplataforma/CLASSIFICACAO-CODEX.csv`.

Nenhuma skill desta lista está homologada no Codex. A marcação de chamada explícita foi comprovada só com `frontend-design`.

## Proporção para uma landing page
Estar disponível não obriga a usar. Conduzir com `ima-metodo-web`, revisar com `ima-qa-web` e chamar o resto quando houver uma pergunta concreta. Painel, rastreamento e publicação entram na etapa deles. Sem framework, banco ou serviço sem necessidade.
