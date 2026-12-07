# Case 04 · Flex ON (Growth Pitch Lab, operação em andamento)

Investigação consultiva, somente leitura. **Retrato de 05/12/2026, por volta das 02h20 (hora local).** O projeto está ativo: uma sessão trabalhava na R03 durante a leitura, então tudo aqui pode ter mudado. Nada foi alterado no projeto.
Registro estruturado: `00-Gestao/data/cases/flex-on.json`.

Pastas: `R01` = `H:\Meu Drive\@NEWW\@VISTTO\FLEX ON - Growth Pitch Lab`; `R02` = `H:\Meu Drive\@NEWW\@VISTTO\FLEX ON - Growth Pitch Lab R02` (contém `WORK_R02` e `WORK_R03`).

## 1. O que é

Demonstração comercial para um prospect de saúde corporativa B2B, antes de qualquer reunião de descoberta: marca expandida, fotografia conceitual, motion, site demonstrativo, campanha, pitch e minuta de proposta. É uso interno; a identidade é estudo, não rebranding aprovado.

## 2. Três rodadas

| Rodada | Estado no retrato | Resumo |
|---|---|---|
| R01 | entregue em "revisão"; depois reprovada como padrão criativo (pesquisa e estratégia preservadas) | coordenador mais 8 subagentes por frente; pitch em vídeo de 114 s, deck, site (72 de 72 testes), mini brand book, social, minuta sem preços |
| R02 | pausada pelo usuário; direção visual reprovada | nova direção derivada das formas da logo; site de várias páginas com teste funcional, 9 posts, carrosséis, stories e feed, 5 clipes Flow. Filme, brand book e proposta não estavam nas pastas de trabalho |
| R03 | recém-iniciada | curadoria de referências, antirreferências, três experimentos e um piloto com uma validação humana antes de escalar |

## 3. Configuração observada (por transcrição)

| Item | R01 | R02/R03 |
|---|---|---|
| Onde rodou | sessão própria na pasta R01 | dentro da sessão do ambiente Ímã (pasta de projeto "Proposta Heitor R01") |
| Modelo | `claude-sonnet-5-5` (principal e subagentes) | `claude-sonnet-5-5`; um agente de leitura web com `claude-haiku-5-5` |
| Skills invocadas | `frontend-design`, `motion-design` | `frontend-design`, `hyperframes`, `anthropic-skills:built-in-browser` |
| Agentes | research, growth, commercial, web, motion, creative, brand, pitch | só um agente de verificação web no trecho observado |
| Skills locais do pacote (4) | nenhuma invocação nem leitura encontrada | não existem no pacote |
| Ferramentas | Node, Chrome headless, FFmpeg, Python, Google Flow no navegador embutido | as mesmas, mais captura das referências no navegador |

O agente `qa-playbook` foi definido e não foi disparado; o status da R01 declara que não houve QA independente. O controle de ferramentas da R01 diz que Meta Ads não foi acessado, mas a transcrição do agente de pesquisa mostra 2 buscas na biblioteca de anúncios por esse conector. Divergência a esclarecer.

## 4. Competências usadas

| Competência | Como apareceu | Confiança |
|---|---|---|
| Estratégia e oferta | PDF estratégico de entrada, matriz de oferta, três modelos de contratação, funil e métricas, valores internos separados do material externo | comprovada |
| Pesquisa com evidência | tabela de evidências com identificador, claims liberados, condicionados e proibidos, alerta regulatório conferido em fonte | comprovada |
| Branding | uma marca só, vetor extraído sem alterar geometria, contrato de marca com tokens e proibições, estudo rotulado | comprovada |
| Direção de arte contemporânea | R01: eixo, corte inclinado e ponto derivados da logo; R02: "contraforma"; R03: três territórios concorrentes | comprovada como processo; **qualidade ainda não aceita** |
| Direção fotográfica | conceito de luz, banco gerado no Flow, ampliação do universo além da indústria a pedido do usuário | comprovada |
| Comunicação e redação | tom B2B direto, sem alarme regulatório, sem promessa de resultado | comprovada |
| Aplicações digitais | site demonstrativo sem envio de dados, orientador por perfil, testes de teclado, móvel, movimento reduzido e rede | comprovada (testes das próprias frentes; sem aparelho real nem outros navegadores) |
| Motion e filme | logo animada e pitch por motor próprio na R01; filme da R02/R03 ainda não entregue | R01 comprovada; filme novo não identificado |

## 5. Interações humanas, revisões e correções

Paráfrases das mensagens:
- Usuário fez login no Flow, baixou as primeiras fotos e pediu para não precisar salvar arquivos manualmente.
- Achou a fotografia pouco explorada e pediu muito mais direção fotográfica.
- Adendo: aprovou a estética das fotos (luz cinematográfica), mas pediu ecossistema mais amplo, não apenas segurança industrial.
- Anulou a premissa de "três logos": existe uma marca com variações.
- R01 reprovada como linguagem (filme parecendo slides, grafismo pouco expressivo, pouca variedade nas peças, site convencional).
- R02 reprovada: máscaras da logo repetidas mecanicamente, rigidez, pouca variedade tipográfica, fotografia sufocada, título encoberto, falta de energia digital.
- R03 exige aprovação humana única da direção antes de multiplicar.

Problemas técnicos registrados: Flow dependia de login; download pelo navegador embutido exigia clique humano; fotos em resolução baixa ampliadas no vídeo; Adobe instalado e não testado; sem controle de versão (versões por nome); áudio sem escuta humana.

## 6. Reutilizado da Ímã x criado novo

A R01 proibia usar dados e arquivos da Ímã ou de outro cliente; a R02 manda herdar o método do ambiente Ímã, sem estética nem dados.

| Método | Origem | Confiança |
|---|---|---|
| Skills de usuário (`frontend-design`, `hyperframes`; consultas a `media-use`) no ambiente Ímã | reutilizado | comprovada como carregamento; efeito nas peças não identificado |
| Construir motion e grafismo a partir das formas da marca, não de imagens com transição | provavelmente herdado (há essa regra na memória do projeto Ímã) | hipotética |
| Gates de direção antes do volume | alinhado ao modo Ímã | hipotética como herança |
| Motor local PNG/MP4/PDF (Node, Chrome, FFmpeg) | criado na R01 | fortemente indicada |
| Contrato de marca, claims com ID, manifesto de entregas, dono único por arquivo | criado no pacote da R01 | comprovada no projeto; origem anterior ao pacote não identificada |
| Kit SVG editável a partir da logo, captura e testes via protocolo do Chrome | arquivos novos em `WORK_R02\tools` | comprovada a existência; se houve cópia de projeto anterior não foi verificado |
| Auditoria negativa da rodada anterior e antirreferências | novo neste case | comprovada |
| Curadoria de cases externos como método e ambição, sem copiar | novo; pacote guardado dentro do projeto Ímã | comprovada |

## 7. Fatores de sucesso e o que ainda não funcionou

| Observação | Confiança |
|---|---|
| Paralelismo por frentes produziu um pacote completo em poucas horas | comprovada para volume e prazo; **não garantiu aceite criativo** |
| Claims e separação interno/externo reduziram risco de promessa indevida | fortemente indicada |
| Contrato visual rígido pode ter contribuído para a repetição de composições | hipotética |
| QA técnico aprovado (72/72 e teste funcional) não mede direção de arte | comprovada pelo contraste com as reprovações |
| Gate de styleframes na R02 não evitou reprovação depois de multiplicar | fortemente indicada; a R03 reforça o gate com validação humana |

## 8. Reutilizáveis (em teste, nada homologado)

Motor de render local; contrato de marca com claims; manifesto de entregas; teste funcional de site local; ficha de antirreferências; matriz "prova de qualidade por frente"; prompts negativos para fotografia corporativa.

## 9. Limitações e lacunas

- Projeto em andamento: sem resultado final nem resposta do prospect.
- Não abri vídeos, PDFs, imagens ou site; não há avaliação visual minha.
- PDF de estratégia e minuta não lidos; valores não reproduzidos.
- Quem preparou os pacotes de briefing R01, R02 e R03 fora das sessões não foi verificado.
- Licença da trilha usada ou considerada na R02 não verificada; termos de uso das imagens e vídeos do Flow não verificados.
- Revisão de segurança do trabalho, jurídica e NR-1 pendente.
- Transcrição da sessão Ímã analisada só a partir do início da R02.

## 10. Fontes principais

- `R01\CLAUDE.md`, `PROMPT_INICIAL.md`, `CONTROLE\` (STATUS, DECISOES, CONTRATO_MARCA, EVIDENCIAS, MANIFESTO_ENTREGAS, ORQUESTRACAO, PREFLIGHT)
- `R01\.claude\agents`, `R01\FRENTES\*` (README, notas, claims), `R01\SHARED\tools\render.mjs`, `R01\ENTREGAS\PROSPECT\`
- `R02\00_AUDITORIA\LEIA.md`, `01_BRIEF`, `02_NEGOCIO\01_ESCOPO.md`, `03_PRODUCAO`, `04_QA`, `WORK_R02\`, `WORK_R03\00_curadoria\`
- `C:\Users\USUARIO\Downloads\FLEX_ON_Prompt_Retomada_R03.md`
- `C:\Users\USUARIO\.claude\projects\H--Meu-Drive--NEWW--VISTTO-FLEX-ON---Growth-Pitch-Lab\` e `...\H--Meu-Drive--NEWW---M--JOBS-IMA-Proposta-Heitor-R01\0f87b9b6-*.jsonl` (agregados)
