# Portões de qualidade (candidatos)

Origem: práticas observadas nos cases Ímã Brand Lab (`07-Base-de-Conhecimento/Cases/ima.md`; portões Gate A e Gate B e modelo `GATES_E_HANDOFF.md`), Urban Garden e Flex ON. O Flex ON nasceu dentro do ambiente Ímã e herdou o método. Em 06/12 o dono registrou o Ímã como o case de resultado mais assertivo (ver `DECISIONS.md`, item 31); isso é julgamento do dono, não comparação controlada. São **candidatos**: nenhum foi validado como causa de qualidade por comparação controlada.

| # | Portão | Quando | Passa se | Quem decide | Origem |
|---|---|---|---|---|---|
| G0 | Fontes e fidelidade | antes de criar | briefing, marca oficial, dados e fotos reais identificados; o que é suposição está marcado | quem produz | Ímã (briefings com limites), Urban Garden, Flex ON |
| G1 | Direção antes de volume | antes de desdobrar | uma peça matriz ou um piloto aprovado por pessoa | usuário / diretor de criação | Ímã (Gate A e Gate B, aprovação humana antes de ampliar); Urban Garden (comprovada a prática); Flex ON R03 |
| G2 | Impeditivos | toda peça | sem anatomia errada, dado incorreto, ilegibilidade, erro comercial ou rótulo de imagem ausente quando exigido. **Reprovam com qualquer nota** | quem revisa | Urban Garden |
| G3 | QA técnico | antes de entregar | arquivos abrem, medidas, perfil de cor, fontes, links, funcionamento no navegador/vídeo | automático + conferência | Flex ON, Urban Garden |
| G4 | Direção de arte | antes de entregar | avaliação separada do QA técnico; QA técnico aprovado **não** é aceite criativo | pessoa | Ímã (aprovação criativa separada, marcas aprovadas e rejeitadas pelo dono); Flex ON (R01 passou 72/72 e foi reprovada) |
| G5 | Segunda leitura | peças de risco | outro modelo ou auditor independente; não substitui G2 nem G4 (já deixou passar erro grave) | auditor + pessoa | Urban Garden |
| G6 | Correção comprovada | após revisão | cada correção declarada é conferida no arquivo; o que não foi pedido permanece idêntico (sha256) | quem produz | Urban Garden |
| G7 | Preservação | sempre | rodada anterior guardada; um dono por arquivo quando há vários agentes | coordenador | Ímã (uma sessão por frente, escrevendo só na própria pasta); Flex ON; Urban Garden (houve sobrescrita) |
| G8 | Aprovação registrada | para publicar | aprovação humana escrita; sem ela o estado é "não aprovado" | usuário / cliente | todos (no Ímã, Gate A e Gate B) |
| G9 | Performance (sites e apps) | planejamento, marcos e entrega | perfil do tipo de projeto atendido; antes/depois rotulado como laboratório; sem regressão visual ou funcional; nenhum dado de campo declarado sem existir | quem produz + pessoa | referência web performance 05/12; piloto em cópia, sem aceite humano ainda |

## Nomes: Gate A/Gate B x G0–G9
Gate A e Gate B são as duas paradas de aprovação **da entrega de marca** (`Playbooks/ENTREGA-DE-MARCA.md`): A = três territórios, B = marca aprovada e pacote completo. G0–G9 são os portões gerais de qualquer demanda. Não são a mesma numeração; o Gate A/B cumpre G1, G4 e G8 na marca.

## Avaliação informal x estruturada
O que existe nos projetos é avaliação **informal ou semiestruturada** (revisão humana, notas de IA, testes técnicos). Avaliações estruturadas e repetíveis ainda são plano: ver `EVALS-PLAN.md`.
