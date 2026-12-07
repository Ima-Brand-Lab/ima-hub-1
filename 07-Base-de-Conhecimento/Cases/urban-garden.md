# Case 02 · Urban Garden (campanha imobiliária e direção de arte)

Investigação consultiva, somente leitura, feita em 05/12/2026. Registro estruturado: `00-Gestao/data/cases/urban-garden.json`.
Dados comerciais, jurídicos e pessoais não são reproduzidos aqui; ficam nos caminhos citados.

Raiz do projeto (abaixo chamada `UG`): `I:\Drives compartilhados\01.2026\CRIAÇÃO\ÉTICA INCORPORADORA\URBAN GARDEN\`
Laboratório (`LAB`): `UG\URBAN_GARDEN_LAB_CRIATIVO\`

## 1. O que é

Campanha de sustentação de um empreendimento pronto, com três frentes (famílias, compacto "Smart Apart" e investidores), mais vendas/corretores e relacionamento. Peças digitais, impressos, mídia exterior, deck, sinalização e PDF de apresentação ao cliente.

**Situação:** a última entrega encontrada é a E19 (03/12), com 209 arquivos vigentes e PDF de 72 páginas. **Não há aprovação do cliente nem do diretor de criação registrada**, e nada está liberado para veicular (dados comerciais, jurídico, CMYK e QR pendentes).

## 2. Como o trabalho aconteceu

| Fase | Quando | O que houve | Confiança |
|---|---|---|---|
| Primeiros estudos | 20 a 23/11 | Variações em Photoshop e InDesign, provas rejeitadas, reconstrução de uma referência com foto real | comprovada |
| Laboratório em etapas | 24/11 | Mapeamento, curadoria, assets, sistema e peça matriz, com aprovação humana em cada passo | comprovada (documentos; as conversas da máquina antiga não foram lidas) |
| Pilotos e rodadas R5/R6 | 24 e 25/11 | Pilotos, extras, 20 peças novas e sistema de diversidade | comprovada (documentos) |
| Produção integral | 25 a 27/11 | Troca de computador, três frentes, rodadas R8 a R11 | comprovada (transcrição e documentos) |
| Consolidação | 01 a 03/12 | Entregas E15, E16, E17, auditoria, E18 e E19 | comprovada |

Sessão principal: uma conversa longa do Claude Code (25/11 a 03/12), com cerca de 34 mensagens humanas, modelo `claude-opus-5-5`, 2 subagentes genéricos e **nenhuma skill invocada**. Nas sessões auxiliares anteriores houve uma invocação de `canvas-design` (isso não prova que ela causou qualidade; a produção daquela fase foi em parte rejeitada).

## 3. Método de direção de arte

### Identidade visual
- Ideia: "revelar". A fotografia organiza a peça; a marca entra como linguagem (cor, ângulo, tipografia e difusão).
- Logo oficial nunca redesenhado, nunca sobre o gancho visual; no rodapé, maior e alinhado pela linha de base à informação ao lado.
- Uma única inclinação, medida no vetor do logo (perna do "A", 65°). Outros ângulos presentes no logo e na fonte foram recusados para não misturar geometrias.
- Paleta oficial vinda de arquivo do cliente. Painel roxo chapado foi recusado.

### Tipografia
- Fonte expressiva (Polymath Display, itálico leve mais bold na palavra-chave) e funcional (Aileron).
- Assinatura de tipologia só tipográfica: sem pictograma, card ou selo. Título sem ponto final, conforme o caderno de redação.
- Alternativa rejeitada nos primeiros estudos: provas até a V04 do manual, a favor de lettering exclusivamente tipográfico.

### Elementos gráficos e componentes
- Repertório com status por item: aprovado, reservado ou descartado (barras duplas, selo em paralelogramo, campo cromático, órbita, folhagem, ápice).
- Cinco regras de uso: nada atravessa o centro da foto por automatismo, folha não é adesivo, barra tem função editorial, transição preserva arquitetura, nem todo componente entra em toda peça.
- Componentes em código: cadeia de bibliotecas JSX do Illustrator (paleta, texto, logo, selos, fundos, exportação).

### Tratamento de foto e fidelidade ao real
- "Realismo urbano editorial": contraste moderado, intervenção local, sem HDR e sem trocar o conteúdo da foto.
- Tratamento não generativo com scripts Python. Uma versão gerada por IA foi recusada na peça principal porque mudava a luz da fachada.
- Fotos reais, renders, humanizações por IA e expansões de foto real recebem rótulo próprio no rodapé. Exceções decididas pelo usuário: retirada da expressão "Imagens reais" (jurídico pendente) e, na E19, retirada das notas nos displays, inclusive em formatos que usam humanização por IA. **Isso é risco a validar antes de veicular.**
- Interiores inventados por IA foram trocados por fotos reais no produto compacto, por fidelidade de tipologia.
- O usuário corrigiu um erro de fato sobre a localização de uma área comum dentro do prédio: conferência humana de produto é indispensável.
- Difusão foto para textura: rampa longa, sem começo abrupto, sem retângulo, sem esconder topo da torre, pessoas ou mobiliário. Ferramenta própria (`difusao.py` / `difusao7.py`).

### Composição e consistência entre formatos
- Nove famílias de composição (foto integral, difusão editorial, recorte monolítico, humanização, informativo, geometria, galeria, minimalismo, outdoor). A família nasce do argumento da peça.
- Display não é redimensionamento: cada proporção tem composição própria. Stories respeitam área segura. Outdoor tem leitura rápida e não pode parecer folheto.

### Adaptação de peças aprovadas
- Peça matriz escolhida pelo usuário, combinando título de uma versão e rodapé de outra. Ela orienta os desdobramentos por consulta visual, não por cópia.
- Mudança de texto em arte aprovada feita por "patch" no nativo, com conferência de pixels fora da caixa alterada.
- Peças não citadas no pedido permanecem idênticas, verificadas por sha256.

### Arquivos editáveis
Illustrator nativo gerado por script, texto vivo e fotos vinculadas; exportação PNG pelo mesmo script. Versões anteriores preservadas em pasta por entrega. Impressos ainda em RGB.

## 4. Critérios de revisão

1. Impeditivos reprovam com qualquer nota: anatomia errada, dado incorreto, ilegibilidade, erro comercial.
2. Conferência visual pelo Claude em prancha e, para imagem de IA, ampliada no próprio asset.
3. ChatGPT desktop como segunda direção de arte (nota e liberar/corrigir), com a resposta salva em texto bruto. Notas registradas: E15 7,1; E16 8,6; E17 9,3; E18 9,3. A E19 não passou por ele.
4. Um auditor independente na R8 deu 8,5 e achou, entre outros, contraste insuficiente e uma correção declarada como feita que não estava.
5. Pessoas decidem: usuário e diretor de criação prevalecem sobre a nota.

## 5. Alternativas rejeitadas e motivos

| Rejeitado | Motivo (paráfrase) |
|---|---|
| Torre recortada e janela inclinada em quase tudo | virou fórmula; o grafismo passou a mandar na foto |
| Número de endereço gigante e numerais decorativos | protagonismo errado |
| Gradiente roxo/azul ocupando a imagem em todas as peças | estética repetida e foto escondida |
| Outdoor com cara de folheto | leitura inadequada ao meio |
| Foto repetida no mesmo carrossel; mesma cena com nomes de arquivo diferentes | perde apelo comercial |
| Humanização de primeira versão | pouco situacional; a aprovada muda o ângulo e entra na cena preservando o ambiente |
| Imagem de piscina com anatomia errada ou casal "afundado" | erro visível; houve troca de ferramenta ou nova geração |
| Selo promocional recortado de PNG | acabamento ruim; deve sair do arquivo aberto |
| Foto de unidade vazia com parede dominante | não vende o produto |
| Nome provisório da submarca escrito errado | corrigido pelo usuário |
| Argumento de apoio usado como título solto | revisão semântica a partir de retorno do cliente relatado pelo usuário |
| PDF em baixa resolução e com erros de pontuação | impede enviar para aprovação |
| Máscaras complexas em um card de diferenciais | pedido de mosaico simples |

## 6. Interações humanas, problemas e correções

- Briefings longos em texto colado (retomada, E16, E17, auditoria, plano pós-auditoria, rodada final) intercalados com feedback curto e oral.
- Irritação registrada com espera ociosa durante renders, com pedidos de permissão e com itens pedidos e não executados na última rodada.
- Falhas operacionais: acentos corrompidos sem BOM, chamada COM repetida, diálogo de links travando, erro de precedência no PowerShell que apagou texto, limite de canvas, PDF bloqueado por estar aberto.
- Colisão entre agentes: uma sessão sobrescreveu a biblioteca criada por outra ferramenta (FreeBuff) na mesma pasta; o original não foi recuperado.
- Correção de asset na origem: localizar todos os usos, arquivar a versão com o motivo e rerenderizar.

## 7. Em que este método difere do da Ímã

A Ímã é um laboratório de produto digital e branding. A comparação abaixo usa apenas as notas de memória do projeto Ímã, não uma auditoria dele (confiança: hipotética a fortemente indicada).

| Aspecto | Urban Garden | Laboratório Ímã |
|---|---|---|
| Objeto | imóvel real, pronto, com arquitetura que não pode ser inventada | marcas conceituais e produtos digitais |
| Marca | logo do cliente intocável; geometria derivada dele | marcas criadas no próprio laboratório |
| Imagem | fidelidade ao real e identificação legal | imagem conceitual como parte da criação |
| Fonte de escopo | checklist e caderno de redação do cliente | gates e rodadas do laboratório |
| Entrega | Illustrator nativo, impressos, mídia exterior, displays | web, motion, brandbooks |

**Não generalizar** para branding: ângulo único, paleta, fontes, "monólito reservado", rótulos de imagem imobiliária, regras de fachada e piscina. **Pode ser testado fora:** matriz aprovada antes de escalar, famílias de composição, impeditivos antes da nota, correção na origem, manifesto com sha256.

## 8. Fatores de sucesso (com cautela)

| Fator | Confiança |
|---|---|
| Peça matriz aprovada por pessoa antes do volume | fortemente indicada |
| Feedback humano peça a peça com "preservar" e "mudar" | fortemente indicada |
| Nativos gerados por script, permitindo correção localizada e conferível | fortemente indicada |
| Preservação por rodada e sha256 contra regressão | comprovada como prática; efeito na qualidade fortemente indicado |
| Segunda direção de arte por outro modelo | hipotética como causa; usada com evidência, mas não detectou um erro anatômico grave |
| Skills instaladas | não identificada |

## 9. Limitações de reprodução e lacunas

- Conversas da máquina antiga (rodadas 1 a 11 iniciais) não acessíveis; história vem de handoffs.
- Conversas do ChatGPT e do Flow só pelo que foi salvo. Sessões do Codex e do FreeBuff não analisadas.
- Não abri nativos, PDFs nem imagens: não há julgamento visual independente nesta investigação.
- Documentos das rodadas R8 a R14 lidos por amostragem; a pasta `UG` tem outras frentes (adesivo, evento de entrega, produção GTA) não investigadas.
- Nenhum registro de aprovação do cliente; resultado de mercado não existe.
- Dependências: Illustrator com COM, fontes do Adobe sincronizadas, caminhos absolutos na unidade I:, ChatGPT e Flow logados (o Flow chegou a bloquear automação).

## 10. Fontes principais

- `LAB\CLAUDE.md`
- `LAB\00_DOCUMENTACAO\03_REGISTRO_DECISOES.md`
- `LAB\00_HANDOFF_CONTINUIDADE\02_DIRECAO_DE_ARTE.md`, `03_FEEDBACK_E_HISTORICO_DE_APROVACOES.md`, `07_VALIDACOES_CHATGPT.md`
- `LAB\EXTRACAO_CLAUDE_URBAN_GARDEN\` (arquivos 01 a 05 e 09)
- `LAB\13_RODADA_CONCEITO_R8_2026-11-26\07_RELATORIOS\QA_AUDITORIA_R8.md`
- `LAB\15_` a `LAB\20_` (LEIA-ME, relatórios e `CONTROLE_QA`)
- `LAB\05_EXPERIMENTACAO\R10\_AVISO_CLAUDE_conflito_R10.md`
- `C:\Users\USUARIO\.claude\projects\I--Drives-compartilhados-01-2026-CRIA--O--TICA-INCORPORADORA-URBAN-GARDEN-*` (agregados e paráfrases)
