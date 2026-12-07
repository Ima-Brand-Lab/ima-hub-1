# Padrões de construção observados no site da IMÃ

São técnicas a aplicar com a identidade do projeto atual. Valores são ponto de partida.

## Sistema
- Poucos tokens; ritmos fluidos para margem, medida de texto e espaço entre dobras.
- Escala com saltos grandes entre título e texto; títulos grandes com entrelinha apertada, `text-wrap: balance` (títulos) e `pretty` (texto).
- Topo limitado por largura **e** altura: `font-size: clamp(min, min(vw, vh), max)`; `100svh` com mínimo e máximo.
- Grade de 12 colunas assimétrica, com deslocamentos verticais e proporção própria por peça; no celular, recompor.
- Uma forma proprietária como token em botão, moldura, destaque e transição.
- Cor de foco definida por superfície.
- Fonte substituta ajustada com `size-adjust` e métricas, para não haver salto na troca.

## Movimento
- Nasce da ideia da marca; um momento autoral por página.
- Uma curva comum (na IMÃ, `cubic-bezier(.16,1,.3,1)`); entrada de 0,7 a 1,1 s; interação curta.
- Entrada por linhas com folga para acentos (recorte apertado corta "Á", "Ç", cedilha).
- Resposta a ponteiro **e** a foco do teclado; ligação com a rolagem por variável CSS.
- Transição entre estados ou páginas quando houver suporte (View Transitions), com a página funcionando sem ela.
- Pausa global para movimento contínuo; `prefers-reduced-motion` entrega a mesma informação parada; laços só quando visível e com a aba ativa.

## Acessibilidade
Menu com `inert`, foco preso e Esc; abas com setas, Home e End; formulário com `aria-invalid` e foco no primeiro erro; conteúdo visível sem JavaScript; alvos de 44 px como meta de projeto; "browser surfaces" cuidadas (`::selection`, foco, `tabular-nums`, `touch-action`).

## Performance
Imagem ou gravação primeiro, conteúdo pesado só sob pedido; vídeo com `preload="none"` e poster; pré-carregar a fonte principal e a imagem do topo; fontes locais e licenciadas, presentes no build.

## SEO, GEO e AEO
Dados estruturados em grafo e só com dado aprovado; `noindex` enquanto não houver autorização de publicar; `hreflang` apenas entre versões publicáveis; `FAQPage` e `llms.txt` só com motivo documentado.

## Segurança em formulário e painel
Consentimento, limite de envios, campo-isca e tempo mínimo; CSRF; cookie `HttpOnly`/`SameSite`; CSP no painel; envio real desligado até a autorização.
