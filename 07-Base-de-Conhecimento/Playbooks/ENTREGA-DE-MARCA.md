# Padrão de entrega de marca (identidade visual)

Fonte canônica para qualquer agente (Claude, Codex ou outro) que receba um pedido de **criar, ampliar ou entregar uma marca**. Foi escrito a partir da análise, em 06/12/2026, de cinco entregas reais aprovadas pelo Renzo e de um teste que ficou abaixo do padrão.

**Estado:** padrão extraído de entregas reais. Não foi comparado de forma controlada com outro método. Uso interno; só ponteiros e metadados, sem arquivos de cliente.

## 0. Escopo da entrega: "entrega padrão" = entrega completa
**Regra:** quando o Renzo disser "entrega padrão", ou não disser nada sobre o escopo, a entrega é a **COMPLETA**: todos os módulos abaixo. O agente pode (e deve, se houver dúvida real) fazer **uma única pergunta** no início, listando os módulos com tudo marcado, por exemplo: "Entrega completa (marca, brandbook, aplicações, motion, Adobe nativos, site e tokens), ou quer tirar algo?". Se o Renzo não responder, segue a completa. Se ele tirar ou trocar módulos, vale o que ele disse, e o que ficou de fora é declarado no README.

### Módulos
| # | Módulo | O que é | Seção |
|---|---|---|---|
| M1 | Kit de logo | versões, cores, SVG/PDF/PNG, ícones | 4.2 |
| M2 | Brandbook | PDF + InDesign, 18 a 50 páginas | 4.3 |
| M3 | Aplicações | 8 a 15 peças em mockup | 4.4 |
| M4 | Motion | 16:9 (~30 s) e 9:16 (~15 s) | 4.5 |
| M5 | Arquivos Adobe nativos | AI, PSD, INDD reabertos | 4.6 |
| M6 | Site ou landing | sistema de site feito a partir da marca (Método IMA web, `11-Distribuicao/pacotes/migration-kit-canonico-v0.1/method/ima/`; performance: playbook 11) | 4.7 |
| M7 | Tokens web | `tokens.json` e `tokens.css` | 4.7 |
| M8 | Documentação e QA | README, STATUS, DECISIONS, SKILLS_USO, QA, licenças, SHA-256. **Sempre entra** | 4.8 e 6 |

### Presets
| Preset | Módulos | Quando |
|---|---|---|
| **COMPLETA (padrão)** | M1 a M8 | Sem instrução, ou "entrega padrão" |
| **SÓ MARCA** | M1, M2, M5 (logo), M8 | "Dessa vez só a marca, sem motion e sem site" |
| **MARCA PRONTA → BRANDBOOK + SITE** | M2, M6, M7, M8 (parte do vetor oficial; tipo B ou C) | "A marca já está pronta; destrinche o brandbook e faça a landing" |
| **PERSONALIZADA** | os que o Renzo listar + M8 | qualquer outra combinação |

Os presets SÓ MARCA e MARCA PRONTA são interpretações dos exemplos dados pelo Renzo. Se o conteúdo não for o que ele quer, ele ajusta e o agente atualiza esta tabela.

### O que o agente registra antes de produzir
Copiar `MODELO-INICIO-DE-DEMANDA.md` para o projeto como `00_INICIO.md` e preencher: escopo escolhido (e quem o definiu), skill principal e complementares, agentes, referências, RAG sim/não, MCPs, CLIs e programas, modelo, se há geração paga e quem autorizou. Ao final, atualizar com o que foi realmente usado (`SKILLS_USO.md`). Sem senha, chave ou token.

## 1. Por que este documento existe
Um teste pediu a marca **ruTHOR** e o agente entregou: um manual em Markdown (5 KB), um logo SVG de 0,9 KB, uma animação HTML de 2,8 KB e um arquivo de status. Isso é uma **direção conceitual**, não uma entrega de marca. O padrão do Renzo, visto nas marcas abaixo, é um pacote com brandbook diagramado, kit de logo completo, aplicações, motion, arquivos Adobe nativos, tokens, QA e documentação de reprodução. O que faltou foi uma referência escrita desse padrão. Este documento é essa referência.

Regra de ouro: **um arquivo `.md` não é manual de marca, um SVG não é kit de logo, e uma página HTML não é filme de marca.** Se o pacote não tem o conteúdo da seção 4, ele ainda é uma proposta e deve ser chamado assim.

## 2. Entregas de referência (onde estão e o que mostram)
Caminhos são do computador do Renzo (somente leitura). Nada disso é copiado para o Hub.

| Marca | O que é | Pasta | O que ensina |
|---|---|---|---|
| **Toca do Leão** (A Fresta) | Ampliação de marca existente, sem redesenhar o símbolo | `H:\Meu Drive\@NEWW\CI\@FREELAS\@TOCA DO LEÃO\BRANDING_LAB` | Pacote **máximo**: brandbook de 50 p., case de 21 p., 15 aplicações, 6 estudos de motion + filme de 40 s, 14 versões da marca, 15 grafismos, 3 AI + 3 PSD, documentação, código. Preservar o vetor oficial |
| **Ímã Brand Lab** (marca da IMA) | Entrega ao cliente de marca existente | `H:\Meu Drive\@NEWW\CI\Places [Home office]\@PLURI\Marca Ima\ENTREGA_CLIENTE` | Pacote **de uso do cliente**: manual de 27 p., logos em SVG/PDF/PNG, avatar, templates Instagram editáveis, apresentação modelo, elementos gráficos, papel timbrado, fontes, README "quando usar cada arquivo" |
| **Sayfold** (rotas A Signal e B Chromatic) | Marca fictícia criada do zero, concept work | `H:\Meu Drive\@NEWW\@ÍMÃ JOBS\IMA_Proposta_Heitor_R01\IMA_Pilotos_Criativos_V01\BRANDING\WORK` (`FASE_B`) | Pacote **Brand Lab completo**: Gate A (3 territórios) e Gate B (1 marca), brandbook de 20 p., AI/PSD/INDD, motion 16:9 e 9:16, web tokens |
| **Crossread** (anéis que se cruzam, verde) | Marca fictícia, IA de pesquisa | `...\BRANDING\WORK\RODADA_02\02_crossread` | Mesmo pacote Brand Lab; brandbook de 18 p.; ideia visual gerada pela sobreposição dos anéis |
| **Knurl** | Marca fictícia, caixa de som de mesa | `...\BRANDING\WORK\RODADA_02\03_knurl` | Mesmo pacote; o símbolo é um recartilhado em projeção cilíndrica que gira |
| **Flex ON** | Marca expandida para pitch B2B | `H:\Meu Drive\@NEWW\@VISTTO\FLEX ON - Growth Pitch Lab R02` (`WORK_R02`, `WORK_R03`) | Contrato de marca com tokens e proibições, uma marca com variações (não "três logos"), kit SVG editável, peças digitais em lote |

Também existe a marca fictícia **Paraph**, descartada pelo Renzo na Rodada 02 (arquivos preservados). Ela mostra o procedimento: o que o usuário descarta fica preservado, sem gastar mais tempo.

Documentos de método dessas entregas, para ler antes de produzir:
- `...\IMA_Pilotos_Criativos_V01\BRANDING\BRIEFING.md` e `QA_CHECKLIST.md`
- `...\BRANDING\WORK\README_ENTREGA.md`, `DECISIONS.md`, `SKILLS_USO.md`, `QA.md`
- `...\BRANDING\WORK\RODADA_02\README.md` e `QA.md`
- Toca do Leão: `09_DOCUMENTACAO\01_direcao_e_sistema.md`, `02_fontes_e_licencas.md`, `04_documentacao_tecnica.md`
- Ímã: `ENTREGA_CLIENTE\README_ENTREGA.md` e `08_FONTES\README_FONTES.md`

## 3. Três tipos de entrega: escolha antes de começar
| Tipo | Quando | Referência |
|---|---|---|
| **A. Exploração com gates** (marca nova ou concept) | Não há marca; precisa mostrar caminhos | Sayfold, Crossread, Knurl |
| **B. Ampliação de marca existente** | O cliente já tem símbolo e nome | Toca do Leão, Flex ON |
| **C. Pacote de uso do cliente** | A marca está pronta e precisa ser aplicada por terceiros | Ímã Brand Lab |

Se o pedido não deixa claro, **pergunte qual** (uma pergunta só). O tipo muda o escopo, as aprovações e o que pode ou não ser alterado.

## 4. Conteúdo mínimo do pacote (o "padrão Brand Lab")
Tudo abaixo é verificável por arquivo. Se um item não puder ser feito, **declare no README_ENTREGA e entregue alternativa editável**; nunca substitua em silêncio.

### 4.1 Pastas
```
NOME-DA-MARCA/
  LEIA-ME.md                    o que abrir primeiro, por pasta
  00_MATERIAIS_ORIGINAIS/       recebidos do cliente, intocados
  01_REFERENCIAS/               fotos e referências com origem e licença
  03_IDENTIDADE/                marca/ e grafismos/  (svg, pdf, png)
  04_APLICACOES/                8 a 15 peças (png ou jpg 2400 px + svg)
  05_MOTION/                    16:9 (~30 s), 9:16 (~15 s), quadros-chave
  06_BRANDBOOK/                 .indd + .pdf (+ pdf em curvas) + links/
  07_ADOBE_NATIVOS/             .ai e .psd reabertos de verdade
  08_CASE/                      apresentação do case (quando pedido)
  09_DOCUMENTACAO/              direção, fontes e licenças, origem de imagens/áudio, reprodução
  WEB/ tokens.json, tokens.css (+ componente demonstrativo)
  source/                       código que gera tudo
```
O tipo C (Ímã) usa a organização por uso do cliente: `01_MANUAL`, `02_LOGOS`, `03_AVATAR`, `04_INSTAGRAM`, `05_APRESENTACAO`, `06_ELEMENTOS_GRAFICOS`, `07_PREVIEWS`, `08_FONTES`, `09_PAPEL_TIMBRADO`, mais um `README_ENTREGA` com a tabela "situação → formato".

### 4.2 Kit de logo
- Versões: símbolo, horizontal, vertical (ou empilhada), wordmark e **reduzida** (tamanho mínimo).
- Cores: para fundo claro, para fundo escuro, **preto**, **branco**. Marca existente com fundo próprio: as combinações reais do cliente.
- Formatos: **SVG, PDF vetorial e PNG** (3000 px, fundo transparente), mais ícones (SVG, favicon).
- Resultado típico: 16 a 18 arquivos por formato.
- Texto em **curvas**; nenhum arquivo de fonte no pacote.

### 4.3 Brandbook (PDF + InDesign)
**Antes de diagramar:** ler `BRANDBOOK-ESTRUTURA-DE-REFERENCIA.md` (página por página) e **abrir no computador pelo menos dois PDFs de referência** listados lá, do mesmo tipo de entrega, para igualar o nível de acabamento.
- 18 a 20 páginas (marca nova, 1920×1080) ou 27 a 50 páginas (marca existente ou ampliação). Quando a marca é existente e o Renzo não pediu menos, o alvo é o de Toca do Leão.
- Conteúdo: essência e conceito, construção do símbolo, área de proteção, tamanho mínimo, versões, usos incorretos, paleta (HEX, RGB, CMYK quando aplicável) e proporção de uso, tipografia com escala, grafismos, fotografia/imagem, voz, aplicações, movimento, arquivos.
- `.indd` **reaberto**: arte vinculada em PDF, texto corrido vivo, 0 estouro de texto, 0 fonte ausente, 0 vínculo quebrado. O PDF exportado do InDesign é inspecionado página a página.

### 4.4 Aplicações
8 a 15 peças em **mockup autoral** (vetor ou foto licenciada). Mínimo cobrindo: site/hero, interface ou dashboard, mobile, comunicação externa (outdoor ou cartaz), social, papelaria e uma peça física (merch, embalagem, sinalização). Marca existente: lambes, placas, zine, credenciais, adesivos, serigrafia, capas, estudo monocromático, tipografia em grande escala (Toca do Leão).

### 4.5 Motion
- **Apresentação 16:9** de 28 a 30 s e **corte 9:16** de 15 s, MP4 H.264, 30 fps, com quadros-chave em JPG.
- Regra do Renzo: **construção a partir das formas da marca**, elemento por elemento, com saída por desmontagem. Nunca imagem pronta com transição.
- Um objeto condutor passa de uma peça para outra (ex.: a faixa Flare na Sayfold A, o módulo Jade na B).
- Legível sem som. Sem áudio licenciado, entregar sem áudio e declarar. Shotlist para captação do monitor quando o motion servir a anúncio.
- Preservar a versão anterior (v1) ao refazer (v2).

### 4.6 Arquivos Adobe nativos
- Illustrator: logo com várias pranchetas (16 nos casos de referência) e aplicações (9), **0 raster, 0 vínculos**, texto em curvas.
- Photoshop: mockups em camadas com objetos inteligentes vetoriais.
- InDesign: brandbook (4.3).
- Só dizer "nativo" depois de **reabrir o arquivo** e registrar o resultado. Se a máquina ou a fonte não permitir, declarar o limite (ex.: Work Sans precisa estar ativa no Adobe Fonts para abrir o INDD da Sayfold B).
- Os scripts de automação do Adobe abortam se houver documento aberto: peça ao Renzo para salvar e fechar antes.

### 4.7 Web
`tokens.json` e `tokens.css` (cor, tipografia, espaçamento) e, quando pedido, um componente HTML demonstrativo. Não testado em site de produção, e isso é declarado.

### 4.8 Documentação
- `README_ENTREGA.md`: resumo, tabela de arquivos com links, prévias, recomendação, ferramentas que funcionaram, bloqueios/decisões/custos, próximos passos, **como reproduzir** (comandos em `source/`).
- `STATUS.md`, `DECISIONS.md` (data, decisão, autor, evidência, aprovação), `SKILLS_USO.md` (o que foi **realmente** usado, com evidência), `QA.md` (PASS / FAIL / NOT TESTED com evidência e limite).
- `09_DOCUMENTACAO/02_fontes_e_licencas.md`: cada família com origem, licença e se vai ou não no pacote.
- Manifesto SHA-256 de todos os arquivos finais.

## 5. Processo (como chegar lá)
1. **Briefing em arquivos** com limites: o que não publicar, não gastar, não tocar. Hipóteses marcadas como hipótese.
2. **Escopo** (seção 0: padrão = completa, uma pergunta se houver dúvida) e **tipo de entrega** (seção 3) definidos. `00_INICIO.md` preenchido (skills, agentes, referências, RAG, MCP, CLI).
3. **Marca existente:** copiar o vetor dos arquivos oficiais, nunca redesenhar. Registrar vetos do cliente antes de derivar. Marca nova: escolher um produto/segmento claro e **um** nome provisório; verificar conflitos óbvios sem declarar disponibilidade legal.
4. **Gate A** (tipo A): três territórios materializados em vetor real, duas aplicações por território, um princípio de motion por território, comparativo visual e **recomendação**. Cumprir o **nível mínimo da seção 11** (presença de arquivo não basta). **Parar e esperar aprovação.**
5. **Gate B**: uma marca (ou as aprovadas), pacote completo da seção 4. Parar de novo.
6. **Retorno do Renzo vira regra**: "preservar isto, mudar aquilo" entra em `DECISIONS.md`, a rodada anterior é preservada, só o pedido é refeito.
7. **Aprovação registrada** com a mensagem do Renzo em `DECISIONS.md`. Aprovação de direção não autoriza publicação, anúncio, deploy nem gasto.
8. **QA** (seção 6), depois README_ENTREGA e manifesto.

Produção por código (Python com fontTools para geometria e texto em curvas, Chrome headless, FFmpeg, Illustrator/Photoshop/InDesign por automação local), um render por vez, com inspeção visual de cada quadro e página.

## 6. Critérios de QA antes de dizer "entregue"
- Símbolo e wordmark **efetivamente desenhados em vetor** (nada de bitmap disfarçado de vetor, nada de logo genérica de startup).
- Legível em redução e em monocromia; construção sem acidentes; contraste da paleta conferido.
- SVG lidos como XML sem erro; PNG, PDF e AI consistentes entre si.
- AI, PSD e INDD reabertos, com números registrados.
- Vídeos: resolução, fps, duração, quadros conferidos, no máximo 1 inversão forte de luminância por janela de 30 quadros, sem clarão de tela cheia.
- Defeitos típicos já encontrados e a procurar: título encostando no símbolo, nome da marca sobre a chamada, gancho invisível, assinatura na faixa insegura, texto estourado.
- Aprovação criativa é **separada** do QA técnico (G4 de `QUALITY-GATES.md`).
- Limites declarados: sem prova de impressão, sem fotografia, sem áudio, nome e marca não verificados.

## 7. Licenças, nomes e segurança
- **Nenhum arquivo de fonte** vai no pacote. Documentar cada família, a licença e onde obter. Fonte paga sem licença comprovada fica como pendência do cliente (caso Mouzambik, Maglith, Neue Haas).
- Imagens, música e mockups: autorais ou licenciados, com origem registrada. Não copiar marcas conhecidas.
- Nome provisório: busca preliminar, sem afirmar disponibilidade jurídica ou de domínio.
- Concept work sempre rotulado como tal. Nada publicado, enviado ou pago sem autorização separada.
- Sem senhas, chaves ou dados pessoais em nenhum arquivo da entrega.

## 8. Lacuna do teste ruTHOR (diagnóstico)
| Item do padrão | Entregue no teste | Falta |
|---|---|---|
| Brandbook diagramado (PDF + INDD, 18+ p.) | Markdown de 5 KB | Tudo: PDF, InDesign, páginas de construção, usos incorretos, aplicações |
| Kit de logo (16+ versões × SVG/PDF/PNG, ícones) | 1 SVG | Versões horizontal, vertical, reduzida, mono, fundo claro/escuro, PDF, PNG, favicon |
| Aplicações (8 a 15) | Nenhuma | Todas |
| Motion 16:9 e 9:16 (construção pelas formas) | 1 HTML de 2,8 KB | MP4 renderizados, quadros, versão vertical |
| Adobe nativos reabertos | Nenhum | AI, PSD, INDD |
| Gates A e B com recomendação | Direção única, sem comparativo | Três territórios, comparativo, aprovação |
| Tokens web | Cores citadas no texto | `tokens.json` e `tokens.css` |
| QA com evidência numérica | Lista genérica | PASS/FAIL com números e limites |
| Fontes e licenças documentadas | Nomes citados | Arquivo de licenças e origem |
| Reprodução | Nenhuma | `source/` com comandos |

Os arquivos do teste foram movidos para fora do Hub e estão preservados em `<DEMANDAS>\2026-12-06_ruTHOR_marca-v1-antiexemplo` (primeira tentativa, abaixo do padrão) e `...\2026-12-06_ruTHOR_marca-v2-gate-a` (segunda, já no padrão, parada no Gate A). Para refazer, siga este documento a partir do passo 4 da seção 5.

## 9. Como pedir (modelo de comando)
> Crie a marca **<nome>** (<segmento>). Tipo **<A/B/C>**. Siga `07-Base-de-Conhecimento/Playbooks/ENTREGA-DE-MARCA.md`. Pare no Gate A com 3 territórios e recomendação. Entrega final no padrão Brand Lab completo (brandbook PDF+INDD, kit de logo, aplicações, motion 16:9 e 9:16, AI/PSD, tokens, QA).

Sem dizer o escopo, o agente entrega a completa. Para reduzir: "só marca", "sem motion e sem site", "marca pronta, faça brandbook e landing".

Checklist de conferência da entrega: `ENTREGA-DE-MARCA-CHECKLIST.md`. Registro de início: `MODELO-INICIO-DE-DEMANDA.md`.

## 10. Onde salvar e como promover ao Hub (finalização)
**Regra:** tudo o que for criado numa demanda fica **fora do Hub**, em `<DEMANDAS>`, uma pasta por demanda: `<AAAA-MM-DD>_<cliente-ou-marca>_<demanda>` (ex.: `2026-12-06_ruTHOR_marca`). O `00_INICIO.md` e todos os arquivos da entrega ficam lá. **Nunca** gravar entrega dentro do Hub, inclusive em `11-Distribuicao/entregas`. O Hub é biblioteca, não depósito de trabalho.

**Ao finalizar a demanda, o agente:**
1. Confirma o caminho final em `@JOBS` e lista no README_ENTREGA.
2. Confirma que **não gravou nada no Hub** (o `git status` do Hub não pode ter arquivo novo da demanda).
3. Faz **uma pergunta** ao Renzo: "Algo deste trabalho merece virar referência no Hub?". Não promove sozinho.

**Promoção ao Hub (só com validação do Renzo):** quando o Renzo disser que algo ficou muito bom ou que foi descoberta nova, o agente prepara uma submissão em `07-Base-de-Conhecimento/Submissoes/` (modelo `MODELO.md`), com: o que deu certo, por quê, ferramentas usadas e **ponteiro** para a pasta em `@JOBS`. Sem copiar arquivos de cliente. O Renzo valida; só então vira playbook, referência ou ajuste de padrão. Pontos, não cópias.

**Resumo:** salvar sempre em `@JOBS`; trazer ao Hub só o aprendizado validado, como ponteiro.

## 11. Nível mínimo do Gate A (por território)
Medido nas entregas aprovadas (Sayfold, Crossread, Knurl). "Ter um SVG" não basta: cada item abaixo precisa existir **e ser olhado depois de renderizado**.

| Item | Mínimo por território |
|---|---|
| Logo | 12 versões em SVG: símbolo, horizontal, vertical e wordmark, cada um para fundo claro, fundo escuro, preto e branco; mais a versão reduzida. Texto **em curvas** (nunca fonte viva) |
| Símbolo | Legível em 5 tamanhos (de 16 px a 96 px) e em uma cor. Se o conceito diz que forma uma letra ou figura, a leitura precisa ser **óbvia no desenho**, não só na descrição |
| Sistema | Paleta (HEX, função, contraste medido), tipografia (família, papel, licença) e 2 a 3 princípios do sistema gráfico |
| Aplicações | 2 mockups **compostos** (interface, campanha, peça física), com a marca e o sistema em uso; ícone solto ou retângulo com símbolo não conta |
| Motion | Um teste **renderizado** em MP4 e 5 quadros de storyboard por território. Descrição em texto não conta |
| Adobe | `.ai` do logo reaberto de verdade, uma prancheta por versão (quando o Illustrator estiver disponível; se não, declarar o limite) |
| Comparativo | PDF ou HTML em composição de estúdio: os 3 territórios lado a lado com as mesmas versões, notas por critério (originalidade, coerência, versatilidade, motion, esforço) e **recomendação justificada** |
| Conferência | Renderizar (Chrome headless ou equivalente), gerar PNG de cada prancha e **abrir e olhar**. Registrar os defeitos achados e corrigidos em QA |
| Registro | `00_INICIO.md`, `DECISIONS.md`, `SKILLS_USO.md`, `QA.md` com PASS, FAIL ou NOT TESTED e evidência |

**Teste honesto antes de parar no gate:** se alguém abrir só o comparativo, entende o conceito de cada território, vê a marca aplicada e percebe como ela se move? Se não, o Gate A não está pronto.

Referências para igualar o nível: os PDFs listados em `BRANDBOOK-ESTRUTURA-DE-REFERENCIA.md` e as pastas de entrega das marcas citadas na seção 2.
