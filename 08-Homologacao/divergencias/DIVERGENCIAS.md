# Versões divergentes: comparação e versão oficial proposta (2026-12-05)

Análise somente leitura. **Nada foi alterado.** Métricas em `00-Gestao/data/divergencias.json` (`compare.py`). A comparação é do `SKILL.md`; arquivos auxiliares não foram comparados linha a linha.

## Resultado das 68
| Situação | Qtde | Ação |
|---|---|---|
| Só diferem de cópias em cache de outras ferramentas | 39 | nenhuma; a instalada é a oficial |
| Só metadados (texto igual) | 3 | nenhuma |
| Diferença pequena | 8 | nenhuma (ver tabela) |
| Mesmo nome, skills diferentes (versão do Codex) | 3 | não unificar |
| Diferença real | 15 | decisões abaixo |

## Diferenças reais
| Skills | O que muda | Versão oficial proposta | Ação sugerida |
|---|---|---|---|
| remotion-best-practices, -create, -interactivity, -markup, -render, -studio | pessoal 4.0.547; plugin `remotion` 4.0.528, com menos orientação | **pessoal** | desligar o plugin `remotion` (duplica as skills) |
| web-design-guidelines | global 1.0.0 busca as regras no GitHub (`main`) a cada uso; cópia em AYA / Landing Page é 1.1.0 com regras embutidas, commit fixado, SHA-256 conferido | **1.1.0** | homologar e atualizar a global; o projeto AYA não é tocado |
| auditar-entrega, investigar-psd, direcao-editorial, reels, derivar-photoshop, humanizar-fotos (B3 / Hotsprings) | a pasta de Dezembro acrescenta leitura obrigatória de `OPERACAO/04_QA.md`, arquivo que só existe nela | **as duas, cada uma na sua pasta** | manter; registrar a de Dezembro como derivação |
| pptx | pessoal e conta quase iguais; a diferença grande é de uma cópia antiga do app (17/09) | **conta claude.ai** | nenhuma agora; a pessoal é redundante |
| xlsx | igual caso: a diferente é a cópia antiga do app (17/09) | **conta claude.ai** | nenhuma |

## Diferenças pequenas
| Skills | Oficial |
|---|---|
| remotion-captions, -docs, -upgrade (e metadados: -maps, -multimedia, -saas) | pessoal 4.0.547 |
| built-in-browser, chrome-browser, docx, google-workspace, import-memory | mantidas pelo app/conta; não editar |

## Mesmo nome, coisas diferentes
`pdf`, `skill-creator`, `computer-use`: a variante distinta é a do Codex. Cada ferramenta usa a sua. (Em `skill-creator` há ainda uma cópia antiga do app, de 17/09.)

## Observação sobre o plugin remotion
**2026-12-05: as duas ações (desligar o plugin `remotion` e atualizar `web-design-guidelines` para 1.1.0) foram aplicadas com autorização. As tabelas acima mostram a situação anterior.**

Desligá-lo mantém as skills pessoais, que incluem `remotion-elements` e `remotion-license`. Correção: nenhuma das 12 skills é exclusiva do plugin, mas há arquivos de referência que só ele tem (narração `voiceover.md` e parte da técnica MapTiler). Ver `../remotion/PROPOSTA.md`.
