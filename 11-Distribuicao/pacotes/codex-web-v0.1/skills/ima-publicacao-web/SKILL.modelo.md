---
name: ima-publicacao-web
description: Usar ao preparar ou executar publicação de um site - hospedagem, domínio, DNS, SSL, variáveis de ambiente, backup, rollback e monitoramento. Publicar exige aprovação humana escrita.
---

# Publicação, backup e rollback

**Nada é publicado, nenhum DNS é alterado e nenhum serviço pago é contratado sem pedido explícito do usuário.** Senhas e chaves são digitadas pela pessoa responsável, nunca pelo agente, e não entram no repositório nem em registros.

## Antes
- Aprovação criativa e comercial registradas; textos legais e canal de contato reais; fontes licenciadas para web.
- Formulário e pop-up testados de verdade (nada simulado no ar).
- Titularidade de domínio, hospedagem, GTM, GA4 e contas de anúncio em nome do cliente; acessos registrados sem segredos.

## DNS e SSL
Anotar a zona atual completa **antes** de mudar (inclusive MX, SPF, DKIM, DMARC: não derrubar o e-mail). Reduzir TTL com antecedência. Conferir certificado, redirecionamento único para o domínio canônico e HSTS só depois de tudo em HTTPS.

## Publicar
Pré-visualização protegida e com `noindex` → aceite → produção a partir de um commit marcado (`git tag`) → conferir no ar com `auditar_pagina.mjs` e celular real → só então liberar indexação.

## Voltar atrás
Documentar e **ensaiar** o retorno à versão anterior do site, da configuração do painel e do DNS. Backup da configuração em arquivo exportável; testar a restauração.

## Depois
Monitor de disponibilidade e de validade do certificado, quem recebe o alerta, e data para desligar o pop-up e revisar a promoção.

Registrar tudo em `docs/PUBLICACAO.md`.
