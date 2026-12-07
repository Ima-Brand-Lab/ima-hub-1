---
name: ima-qa-web
description: Usar para revisar, homologar ou entregar uma página ou site da IMÃ - inspeção no navegador, responsividade, acessibilidade, performance, SEO/GEO/AEO, segurança e evidências. Não usar para criar a direção visual.
---

# QA web IMÃ

Dois vereditos separados. QA técnico aprovado **não** é aceite criativo.

## 1. Preparar
Servir o build de produção localmente. Registrar commit ou data do build testado.

## 2. Auditoria automática
```
node ferramentas/auditar_pagina.mjs --pagina <url> --saida evidencias/<data>/auditoria
```
Rodar também `node ferramentas/testar_encaixe.mjs --pagina <url> --saida evidencias/<data>/encaixe` (letra ou acento cortado; elemento fixo cobrindo conteúdo).
A acessibilidade automática depende de `axe-core` no projeto ou em `HUB_NODE_MODULES`; o runtime do Codex não o traz, e o relatório avisa quando não rodou.
Reprova: rolagem horizontal, erro de console ou de carga, imagem sem `alt`, falha grave de acessibilidade, layout entregue como imagem única, etiqueta duplicada. Avisos exigem decisão registrada.

## 3. Inspeção no navegador (obrigatória)
Usar o navegador do Codex e olhar as capturas, não só os números.
- Larguras 360, 390, 768, 1024, 1440 e uma tela larga. Celular real antes de publicar.
- Percorrer a página inteira: estados de hover, foco, ativo, erro, vazio e carregando.
- Teclado: ordem de foco, foco visível, fechar pop-up com Esc, devolver o foco.
- `prefers-reduced-motion`: nada essencial depende de animação.
- Textos: cortes, linhas órfãs em títulos, acentuação, dados comerciais conferidos com a fonte.
- Movimento: gravar ou capturar quadros; conferir salto de layout e travamento.

## 4. Comparação com referência (auxiliar, quando houver)
```
node ferramentas/comparar_visual.mjs --pagina <url> --referencia <ref.png> --saida evidencias/<data>/visual
```
Serve para achar divergência **não intencional** de identidade, conteúdo e hierarquia. Diferenças criativas decididas (responsivo, movimento, refinamento) são registradas em `docs/DECISOES.md`, não "corrigidas".

## 5. Performance
Lighthouse (celular), 3 execuções, perfil fixo, uma correção por vez, comparação visual depois. Rotular **laboratório**; sem dado de campo, não afirmar desempenho real. Metas iniciais, ajustáveis no briefing: LCP ≤ 2,5 s, CLS ≤ 0,1, bloqueio total ≤ 200 ms.
Conferir: imagens dimensionadas e em AVIF/WebP, imagem principal sem `lazy`, fontes locais com `font-display`, JavaScript só o necessário, vídeo sob demanda.

## 6. SEO, GEO e AEO
`lang`, título, descrição, canonical, Open Graph, um `h1`, hierarquia de títulos, `sitemap.xml`, `robots.txt`, dados estruturados **só com dados confirmados**. GEO/AEO: respostas diretas a perguntas reais do comprador em texto visível, entidade (empresa, endereço, produto) descrita de forma consistente, FAQ apenas com conteúdo aprovado. Não prometer posição em buscador nem citação por IA.

## 7. Segurança
Sem segredo no cliente ou no repositório; cabeçalhos (CSP, HSTS, `nosniff`, `Referrer-Policy`); formulário validado no servidor com proteção contra abuso; dependências fixadas e auditadas; painel conforme a skill `ima-rastreamento-privacidade`.

## 8. Registro
`docs/EVIDENCIAS.md`: matriz item a item com **implementado / parcial / simulado / não feito**, comando, arquivo de evidência e quem decidiu. Cada correção declarada é conferida no arquivo. Aceite criativo e publicação só com aprovação humana escrita.

## Revisão independente
Quando pedido, delegar a `revisor-visual` (`.codex/agents/`). Não substitui a pessoa.
