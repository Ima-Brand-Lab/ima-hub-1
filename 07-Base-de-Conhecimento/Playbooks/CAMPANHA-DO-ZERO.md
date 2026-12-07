# Campanha: do planejamento às peças (candidato)

07/12/2026. **Candidato, não testado.** Junta duas coisas que o dono avaliou como fortes e que nunca rodaram juntas:
- **Gestão do Urban Garden:** laboratório em etapas, peça matriz, auditoria com nota, correção na origem (`../Cases/urban-garden.md`).
- **Execução do Ímã:** referência por segmento, briefing com régua de entrega, Gate A com territórios, ferramentas reais e registro de uso (`../Marca/00_COMECE-AQUI.md`, `../Auditoria-IMA-2026-12-07/RELATORIO-METODO-IMA.md`).

A hipótese do dono é que o Urban Garden teria saído ainda melhor com a execução do Ímã. Ela é plausível, mas **não foi comparada**: no Urban Garden nenhuma skill foi acionada na sessão principal, e a auditoria do Ímã conclui que o acerto veio de "referência + pacote + gate + verificação", não de uma skill. Por isso o guia fixa o método e trata a escolha de skills como parte a medir (registrar em `SKILLS_USO`).

## Quando usar
Campanha com várias peças e formatos (digital, impresso, mídia exterior, vídeo curto), de qualquer segmento. Para uma peça só, use `COMO-ESCOLHER-SKILLS.md`. Para marca, `../Marca/00_COMECE-AQUI.md`. Para site ou landing, `METODO-IMA-WEB.md`.

## Duas entradas
| Entrada | Ponto de partida | Pula |
|---|---|---|
| **A. Planejamento pronto** | o usuário traz estratégia, públicos, frentes e prazos | etapas 1 e 2 |
| **B. Do zero** | só o objetivo e o cliente | nada; as etapas 1 e 2 são do agente, com aprovação humana |

## Etapas

| # | Etapa | Origem | O que sai | Parada humana |
|---|---|---|---|---|
| 0 | **Abertura.** Pasta da demanda fora do Hub (`@JOBS` ou Drive do cliente); `00_INICIO.md`; escopo (sem instrução, entrega completa; uma pergunta permitida); o que não publicar, gastar ou tocar | Hub | `00_INICIO.md`, `BRIEFING.md` | |
| 1 | **Fontes e fidelidade (G0).** Marca oficial, fotos reais, dados comerciais, caderno de redação do cliente. O que é suposição fica marcado | Urban Garden, Ímã | inventário de fontes | |
| 2 | **Estratégia e conceito** (só entrada B). Objetivo, público por frente, argumento de cada frente, ideia central, tom, regras de texto | skills de planejamento (abaixo) | `ESTRATEGIA.md` com frentes e lista de peças por frente | **aprova estratégia** |
| 3 | **Referências do segmento.** Ficha de segmento em `../Marca/referencias/`; se não existir, criar a ficha. Referência é consulta, nunca ativo | Ímã | ficha lida, referências registradas | |
| 4 | **Territórios (Gate A).** Três caminhos visuais reais, em peças de verdade, não em texto. Parar | Ímã | 3 peças comparáveis | **escolhe território** |
| 5 | **Peça matriz (G1).** Uma peça aprovada por pessoa orienta todas as outras por consulta visual, não por cópia. Aprova-se "preservar" e "mudar" | Urban Garden | matriz aprovada | **aprova matriz** |
| 6 | **Famílias de composição.** Nascem do argumento da peça, não do formato. Cada proporção tem composição própria: display não é redimensionamento; stories respeitam área segura; outdoor lê rápido | Urban Garden | repertório de componentes com status (aprovado, reservado, descartado) e regras de uso | |
| 7 | **Produção.** Por código ou script quando possível (texto vivo, correção localizada); render e inspeção visual. Execução com a forma de trabalhar do Ímã: briefing com limites, ferramenta real, ver–medir–corrigir | Ímã | peças por frente | |
| 8 | **Auditoria.** Impeditivos primeiro (anatomia, dado, legibilidade, erro comercial, rótulo de imagem): reprovam com qualquer nota. Depois nota de direção de arte por **segunda leitura** (outro modelo ou auditor), resposta salva em texto bruto. QA técnico separado do aceite criativo | Urban Garden, G2–G5 | relatório com nota e lista de correções | |
| 9 | **Correção na origem.** Achar todos os usos, arquivar a versão com o motivo, rerenderizar. Peças não citadas ficam idênticas (sha256) | Urban Garden, G6 | rodada nova, anterior preservada | |
| 10 | **Entrega e registro.** Manifesto sha256; PDF de apresentação se pedido; `SKILLS_USO` com o que foi realmente usado; pergunta única sobre o que vira referência | Hub | entrega + registro | **aceite humano (G8)** |

Repetir 7 a 9 até os impeditivos zerarem e uma pessoa aceitar. A nota de IA informa; **pessoas decidem** (G4, G8).

## Regras do laço de auditoria (o que funcionou e o limite)
- A segunda leitura deu notas crescentes no Urban Garden (7,1, 8,6, 9,3, 9,3), mas **deixou passar um erro anatômico grave** e a última rodada não passou por ela. Ela não substitui impeditivos nem aceite humano.
- O auditor independente da R8 achou contraste insuficiente e uma correção declarada que não estava feita: sempre conferir a correção no arquivo.
- Conferência humana de produto é indispensável (o usuário corrigiu a localização de uma área comum).

## Skills: onde olhar (nenhuma é homologada por este guia)
Antes de acionar, consultar `python 00-Gestao/tools/hub.py ficha <nome>`.
- **Estratégia e planejamento** (etapa 2): `social-media-skills:campaign-and-launch-planning`, `social-media-skills:content-pillars`, `social-media-skills:goals-and-kpis`, `brand-studio:brand-strategy`, `brand-studio:brand-brief`. Estão no ambiente; o Hub não mediu qualidade delas. Se o resultado for genérico, o briefing e a ficha de segmento mandam, não a skill.
- **Criação de peças** (etapas 4 a 7): as que o Ímã efetivamente consultou (`brainstorming`, `motion-design`; `design-taste-frontend` só como crítica e só para site), mais `canvas-design`, `banner-design`, `color-expert`, `pdf`, `hyperframes` para vídeo curto e Adobe por automação. O peso real do Ímã está nas ferramentas (Python, Chrome headless, FFmpeg, Adobe por script), não nas skills.
- **Segundo modelo de auditoria:** qualquer leitor independente com resposta salva. Não está definido qual (o Urban Garden usou o ChatGPT desktop).

## Não transportar
Do Urban Garden: ângulo, paleta, fontes, "monólito reservado" e regras de fachada e piscina de **um** empreendimento. Rótulo de imagem imobiliária vale só para campanha imobiliária. Conteúdo de cliente fica no projeto; aqui só método.

## O que falta provar
- Rodar uma campanha real por este guia e comparar com o histórico (notas, rodadas, retrabalho).
- Medir se as skills de planejamento ajudam ou só geram texto genérico.
- Definir o segundo modelo de auditoria e onde guardar a resposta.
- Registrar o resultado em `../Submissoes/MODELO.md`; só então sair de candidato.
