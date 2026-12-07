# Proposta: desligar o plugin `remotion` (4.0.528)

**Estado: APLICADA em 2026-12-05 com autorização. Teste em sessão nova: APROVADO (sessão aberta 01:37: nenhuma `remotion:`, 14 `remotion-*`). Sessões abertas antes da mudança continuam com o plugin.** Cópia anterior: `settings.antes-20261205-013238.json`.

## Mudança exata
Em `%USERPROFILE%\.claude\settings.json`, dentro de `enabledPlugins`, acrescentar:
```json
"remotion@inline": false,
"remotion@synced": false
```
Arquivo completo resultante: `settings.proposto.json`.

## Efeito esperado
Deixam de carregar as 12 skills `remotion:*`. Continuam as skills pessoais `remotion-*` (4.0.547). Nada é desinstalado. Só este PC; sessões abertas não mudam.

## O que se perde (correção da análise anterior)
Nenhuma *skill* é exclusiva do plugin, mas há **arquivos de referência** que não existem nas pessoais (por nome nem por conteúdo): `country-meta.json`, `map-explainer-architecture.md`, `map-geo-prep.md`, `prep-geo.mjs`, `tokens.ts`, `voiceover.md`, `yarlung-flow.json`.
Na prática: o guia de narração com voz gerada (ElevenLabs, serviço pago) e parte da técnica de mapas explicativos MapTiler.
Cópia preservada em `so-no-plugin-remotion-4.0.528.zip` (27 arquivos, com `.sha256`). Para usar, extrair fora do Hub ou religar o plugin.

## Teste
Sessão nova: não deve haver skills `remotion:`; as `remotion-*` sem dois-pontos devem aparecer.

## Reverter
Remover as duas chaves, ou restaurar a cópia que `aplicar` fizer antes da mudança.
