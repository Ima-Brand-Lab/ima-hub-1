---
name: ima-metodo-web
description: Skill principal para criar ou evoluir sites e landing pages da IMÃ com nível alto de direção criativa, front-end, motion e conversão, a partir de qualquer referência (briefing, manual, PSD, Figma, imagens). Usar para direção, construção e refinamento. Para revisão e entrega usar ima-qa-web.
---

# Método IMÃ de desenvolvimento web

Transferir padrão de qualidade, não copiar o visual nem a arquitetura de outro projeto.

## 1. Fontes antes de criar
Ler o manual e as referências **como imagem** (abrir e olhar), montar uma prancha com os ativos disponíveis, listar textos, dados e fotos reais. Marcar suposição como suposição. Com referência aprovada (PSD ou outra): ela define identidade, conteúdo e decisões criativas; não é gabarito de pixels.

## 2. Uma ideia
Formular em uma frase a ideia que vem da marca e traduzi-la em comportamento na tela (forma, composição, movimento). Se a ideia serve para qualquer cliente, ainda não é ideia.

## 3. Contrato `docs/SISTEMA-VISUAL.md` antes de multiplicar
Preservar e liberar; tokens de cor e papéis; tipografia e escala; uma forma proprietária reaproveitada; uma curva de movimento; regras e proibições.

## 4. Portão A: direção aprovada por pessoa
Sem referência aprovada: alternativas visuais realmente distintas, com capturas, sem escolher em silêncio. Com referência aprovada: um piloto (topo e uma dobra, celular e desktop) mostrando como a página enriquece sem descaracterizar. Não multiplicar antes do retorno.

## 5. Construir
Ver `references/padroes.md`. Tecnologia pela demanda: HTML, CSS e JavaScript enxutos são um ótimo padrão para landing page. Tailwind, framework ou biblioteca de animação entram quando resolvem um problema real; com Tailwind, os tokens do contrato viram o tema e nada de aparência padrão. O site da IMÃ não usou Tailwind nem framework.

## 6. Ciclo ver → medir → corrigir (obrigatório, a cada dobra)
1. Abrir no navegador e capturar em 360, 390, 768, 1024, 1366, 1440 e tela larga.
2. **Olhar as capturas** e escrever o que está fraco antes de mexer.
3. `node ferramentas/auditar_pagina.mjs` e `node ferramentas/testar_encaixe.mjs`.
4. Corrigir uma coisa por vez; conferir no arquivo; não alterar o que não foi pedido.
5. Defeito encontrado vira teste permanente.
Teste automático aprovado não prova que a página está boa: no site da IMÃ, acentos e um dígito de preço saíram cortados com "0 falhas" nos testes.

## 7. Critério de direção de arte
Antes de mostrar, reprovar se: parece template; todas as dobras têm a mesma composição; rótulo decorativo acima de cada título; cartões iguais em fila por falta de ideia; movimento sem função; celular é só o desktop empilhado; foto genérica no lugar de material real; hierarquia que não leva à conversão. Se existir, ler `references/craft-floor.md`.

## 8. Honestidade
Simulado, conceito, preço pendente e texto não aprovado ficam identificados na tela e nos documentos. Nenhum depoimento, número ou cliente inventado.

## 9. Trabalho
Briefing com limites; uma frente por conjunto de arquivos; decisões com autor e motivo; absorver pedido novo no meio sem reiniciar; crítica humana específica vira "preservar isto, mudar aquilo". Subagentes só para leitura ou revisão independente.
