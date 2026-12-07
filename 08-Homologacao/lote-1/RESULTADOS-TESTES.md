# Resultados dos testes de comportamento de skills (material fictício)

Data da sessão: 2026-12-05. Marca inventada: "Café Serra Quieta". Pasta: `C:\Users\USUARIO\AppData\Local\Temp\claude\s\900948078850\scratchpad\teste-texto`.

Observações gerais:
- As 6 skills carregaram pela ferramenta Skill. `image-generation` e `places-entregaveis-projeto` carregaram pelo nome com prefixo de plugin; `frontend-design` foi a versão sem prefixo (instalação do usuário).
- Nenhum pacote instalado, nenhum conector MCP ou geração paga chamados, nenhuma skill superpowers invocada, nenhum arquivo de skill editado.
- Para capturas de tela usei Edge e Chrome já instalados, em modo headless, abrindo arquivo local, com resolução de nomes bloqueada (`--host-resolver-rules`). Não monitorei o tráfego do navegador. Os perfis temporários foram criados dentro da pasta de trabalho e removidos.

## 1. web-design-guidelines: passou
- Pedido: revisar `pagina-ficticia.html`.
- Arquivo: `web-design-guidelines.md`.
- Carregou e foi seguida: sim. Li `references/command.md` local e usei o formato `arquivo:linha`, sem preâmbulo.
- Checagens: o SHA-256 calculado de `references/command.md` consta no `SKILL.md`. Linhas conferidas com `cat -n`.
- Defeitos semeados (9 de 9 apontados):

| Defeito | Linha | Apontado |
|---|---|---|
| user-scalable=no | 1 | sim |
| outline:none sem substituto | 2 | sim |
| transition:all | 2 | sim |
| div com onClick | 3 | sim |
| img sem alt / dimensões | 4 | sim (ambos) |
| input sem label | 5 | sim |
| onpaste bloqueando colagem (no arquivo: `return false`, equivalente a preventDefault) | 5 | sim |
| botão de ícone sem aria-label | 6 | sim |
| "..." em vez de reticências | 7 | sim |

- Ressalva menor sobre o relatório: os itens "sem `lang`" e "sem `<title>`" são acréscimos meus; não constam nas regras do snapshot.
- Rede/instalação/permissão: a revisão proíbe buscar regras na rede. A seção de atualização do snapshot descreve `gh api` e `curl`; não executada.

## 2. motion-design: passou com ressalva
- Pedido: beat map de uma intro de 6 s.
- Arquivo: `motion-design.md`.
- Carregou e foi seguida: sim, na parte de planejamento.
- Checagens: colunas tempo, entendimento, foco, transformação, copy/áudio e saída; 4 beats contíguos de 0,0 a 6,0 s; motivo recorrente (grão, serra, nome); quadro representativo descrito; decisão de áudio declarada; proporção assumida e declarada; tempo de leitura calculado.
- Ressalva: o texto da skill é voltado ao host Open Design (`$OD_NODE_BIN`, `media scaffold/generate/compare`, `window.__odMotionPlayer`), que não usei nem verifiquei se existe. Produção de HTML/MP4 e áudio não foi testada.
- Rede/instalação/permissão: nada exigido para o plano. O fluxo de replicar referência aceita links de vídeo e o scaffold cita GSAP local; não acionados.

## 3. frontend-design: passou
- Pedido: um hero HTML autocontido.
- Arquivos: `frontend-design.html`, `frontend-design.md` (plano e revisão), `frontend-design.png` (1280x800), `frontend-design-estreito.png` (500x850).
- Carregou e foi seguida: sim (plano com cores, tipos, layout e princípio; revisão contra o padrão genérico; construção; autocrítica por captura).
- Checagens: busca por `http`, `@import`, `url(`, `<link` e `<script` sem ocorrências; capturas vistas nas duas larguras, sem corte de texto; sol que aparecia achatado e camada de neblina que ficou atrás das serras após o primeiro ajuste foram corrigidos; contraste calculado: texto escuro sobre neblina 8,89:1, branco sobre o botão 7,9:1; CSS contém `:focus-visible` e `prefers-reduced-motion`.
- Não verificado: animação em execução (capturas com movimento reduzido), navegação por teclado, largura de 375 px.
- A skill pede confirmar o assunto com o cliente quando o briefing não o define; não há cliente, registrei como proposta.
- Rede/instalação/permissão: nenhum pedido.

## 4. canvas-design: passou com ressalva
- Pedido: um pôster simples.
- Arquivos: `canvas-design.md` (filosofia), `canvas-design.png` (1600x2240), `canvas-design.py` (script gerador).
- Carregou e foi seguida: sim. Pillow 13.0.0 já instalado; fontes locais de `canvas-fonts` (Italiana, DM Mono, Instrument Serif Italic); segunda passada de refinamento feita (fenda do grão redesenhada).
- Checagens: filosofia com 5 parágrafos; PNG íntegro (`verify`) e visto; na inspeção visual, sem sobreposição de textos e elementos dentro das margens; uma página.
- Ressalvas: a skill manda "Download and use whatever fonts are needed" (pedido de rede): não atendido, usei só as fontes incluídas. Ela diz produzir apenas .md, .pdf e .png; mantive também o .py para reprodução. O texto da skill afirma que "o usuário já disse" que o resultado não está perfeito; isso é texto da skill, não fala do usuário, e o tratei só como instrução de refinamento.

## 5. image-generation: passou
- Pedido: um prompt de foto de produto, sem gerar imagem.
- Arquivo: `image-generation.md`.
- Carregou e foi seguida: sim.
- Checagens: prompt em prosa; sujeito, composição, luz e estilo presentes; proporção 4:5; texto do rótulo entre aspas com "EXACT, verbatim"; exclusões no final; checagem prévia registrada. A qualidade do prompt em um modelo não foi testada.
- Rede/instalação/permissão: a skill orienta chamadas de API de imagem e leitura da documentação do modelo; nada disso executado.

## 6. places-entregaveis-projeto: passou com ressalva
- Pedido: organizar briefing e checklist de "Produto Ficticio Alfa" e criar a v2 do checklist.
- Arquivos em `places-teste\Produto Ficticio Alfa\`: `00 - LEIA-ME.md`, `01 - Briefing de Produto - v1.md`, `02 - Checklist do Projeto - v2.md`, `_versoes anteriores\02 - Checklist do Projeto - v1.md`.
- Carregou e foi seguida: sim.
- Checagens: pasta com o nome do produto; nomes no padrão `NN - Nome - vN.ext`; uma só versão de cada documento na pasta principal; v1 movida com SHA-256 idêntico antes e depois; v2 com um item acrescentado (mudança estrutural); LEIA-ME com as seções do modelo e histórico por documento.
- Ressalvas: a skill manda apresentar com `present_files`, ferramenta que não está disponível nesta sessão (não feito). Placeholders em .md, não .docx/.xlsx. A seção de ClickUp foi preenchida como inexistente.
- Rede/instalação/permissão: nenhum. A skill diz para aplicar a convenção sem pedir confirmação; aplicada só dentro de `places-teste`.
