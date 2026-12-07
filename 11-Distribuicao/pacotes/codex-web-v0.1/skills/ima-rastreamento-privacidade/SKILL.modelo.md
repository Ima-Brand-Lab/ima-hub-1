---
name: ima-rastreamento-privacidade
description: Usar ao implementar Google Tag Manager, Analytics, pixels de marketing, consentimento LGPD, pop-up promocional ou painel administrativo de configurações de uma landing page.
---

# Rastreamento, privacidade e painel

## Regras fixas
- O painel aceita **identificadores e opções**, nunca HTML, JavaScript ou "cole seu código aqui".
- Cada identificador é validado no servidor e no cliente por formato fechado:

| Campo | Formato |
|---|---|
| Google Tag Manager | `^GTM-[A-Z0-9]{4,10}$` |
| Google Analytics 4 | `^G-[A-Z0-9]{6,12}$` |
| Google Ads | `^AW-[0-9]{8,12}$` |
| Meta Pixel | `^[0-9]{10,20}$` |
| Outros (TikTok, LinkedIn) | formato fechado definido ao pedir |

O código das etiquetas é escrito pelo projeto; o painel só preenche o identificador.
- **Uma fonte por plataforma.** Se o GTM estiver preenchido, GA4 e pixels diretos ficam bloqueados ou exigem confirmação explícita de que não estão também no contêiner. Mostrar no painel o que está ativo.
- Quem administra o contêiner do GTM consegue injetar scripts no site. Registrar quem tem esse acesso, exigir verificação em duas etapas e manter CSP compatível.
- Consentimento: padrão `denied` para `ad_storage`, `ad_user_data`, `ad_personalization`, `analytics_storage` **antes** de carregar o GTM; atualizar após a escolha; recusar tão fácil quanto aceitar. Modo básico (nada carrega antes do aceite) é o padrão até decisão do responsável pela privacidade.
- Eventos de conversão com nome documentado e identificador único, para não contar duas vezes (inclusive se houver envio pelo servidor).
- Sem dado pessoal em URL, `dataLayer` ou evento.

## Pop-up promocional
Configurável: ligado/desligado, início e fim com fuso `America/Sao_Paulo`, imagem (formatos e peso limitados), título, texto, rótulo e destino do botão (somente `https`, `tel`, `mailto` ou WhatsApp), frequência. Desligar sozinho ao fim da promoção. Acessível: foco preso, Esc, botão fechar visível, não cobrir o consentimento, não bloquear a primeira pintura.

## Painel
Login sem senha caseira (provedor de identidade ou biblioteca consagrada), verificação em duas etapas quando possível, sessão `HttpOnly`+`Secure`+`SameSite`, proteção CSRF, limite de tentativas, registro de quem alterou o quê, botão de reverter para a versão anterior, isolamento por cliente.

## Provar antes de entregar
1. Sem consentimento: nenhum pedido a hosts de medição (`auditar_pagina.mjs` lista os hosts).
2. Com consentimento: cada etiqueta uma única vez; conferir no Tag Assistant e no gerenciador de eventos de cada plataforma.
3. Entrada maliciosa no painel (`<script>`, URL `javascript:`) é recusada pelo servidor.
4. O responsável pelo marketing faz uma configuração sozinho, sem editar código.

Textos legais e base legal são decisão do cliente ou do jurídico: marcar como pendência, não redigir como definitivos.
