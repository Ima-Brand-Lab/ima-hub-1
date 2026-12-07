# Lote 1: as 15 skills em uso

**Estado: em 2026-12-05 as 7 recomendadas foram homologadas (funcional preliminar) e as 4 de plataforma registradas. Ver `../HOMOLOGACOES.json`. Nada instalado nem alterado fora do Hub.**

Base: leitura estática (nas skills grandes, por busca e amostragem) e testes com material fictício. Critérios em `SECURITY-POLICY.md`.

## Recomendo homologar (5)
| Skill | Usos | Escopo | Para quê | Condição / observação |
|---|---|---|---|---|
| [web-design-guidelines](../web-design-guidelines/HOMOLOGACAO.md) | 1 | global | Revisão de interface; atualizada e conferida hoje. | Atualizar as regras só a pedido. |
| [frontend-design](../frontend-design/HOMOLOGACAO.md) | 2 | global | Direção visual de interfaces. | Usar uma direção de arte principal por trabalho (concorre com outras skills de design). |
| [editor-video-claude](../editor-video-claude/HOMOLOGACAO.md) | 2 | global | Montagem de Reels com FFmpeg. | Limite conhecido: descarta o áudio original dos clipes e não transcreve. |
| [image-generation](../image-generation/HOMOLOGACAO.md) | 1 | especializada | Escrita de prompts de imagem. | Gerar imagem continua exigindo pedido explícito (é pago). |
| [places-entregaveis-projeto](../places-entregaveis-projeto/HOMOLOGACAO.md) | 1 | especializada (Places) | Organização de entregáveis. | Manda aplicar sem pedir confirmação: usar só em projetos da Places. |

## Recomendo homologar com condição (2)
| Skill | Usos | Escopo | Para quê | Condição / observação |
|---|---|---|---|---|
| [canvas-design](../canvas-design/HOMOLOGACAO.md) | 3 | especializada | Peças gráficas estáticas. | O texto manda baixar fontes quando precisar: só com autorização. |
| [motion-design](../motion-design/HOMOLOGACAO.md) | 6 | especializada | Planejamento de motion. | Homologar apenas para planejamento e não redistribuir até confirmar a licença. Comandos do host Open Design não verificados. |

## Ainda falta teste (1)
| Skill | Usos | Escopo | Para quê | Condição / observação |
|---|---|---|---|---|
| [remotion-best-practices](../remotion-best-practices/HOMOLOGACAO.md) | 3 | global | Vídeo em código. | Confirmar se a licença do Remotion para empresas se aplica à agência. |

## Só referenciar (a Anthropic controla a versão) (4)
| Skill | Usos | Escopo | Para quê | Condição / observação |
|---|---|---|---|---|
| [pptx](../pptx/HOMOLOGACAO.md) | 1 | global | Apresentações. | A cópia pessoal fica como legado; não apagar. |
| [built-in-browser](../built-in-browser/HOMOLOGACAO.md) | 10 | global | Instruções do navegador interno. | Não copiar nem redistribuir. |
| [chrome-browser](../chrome-browser/HOMOLOGACAO.md) | 3 | global | Instruções do Claude in Chrome. | Não copiar nem redistribuir. |
| [computer-use](../computer-use/HOMOLOGACAO.md) | 1 | global | Instruções de controle do computador. | Não copiar nem redistribuir. |

## Não homologar como está (3)
| Skill | Usos | Escopo | Para quê | Condição / observação |
|---|---|---|---|---|
| [hyperframes](../hyperframes/HOMOLOGACAO.md) | 3 | global | Vídeo a partir de HTML. | Caminho para homologar: desligar a telemetria (HYPERFRAMES_NO_TELEMETRY=1) e fixar a versão (instalação como plugin). |
| [media-use](../media-use/HOMOLOGACAO.md) | 1 | global | Mídia para vídeos. | Mesmo caminho do hyperframes, mais regra explícita para geração paga. |
| [design-taste-frontend](../design-taste-frontend/HOMOLOGACAO.md) | 4 | global | Construção de sites. | Caminho para homologar: identificar origem e licença e decidir se o gancho é aceitável. |

## O que a aprovação faz
Marca como `homologada` apenas os dois primeiros grupos (7 skills), registrando versão e condições no Hub. Não altera nenhuma instalação.

## O que fica para decisão separada
Qualquer ajuste em `hyperframes`, `media-use` ou `design-taste-frontend` muda a configuração global e exige autorização própria. Elas continuam instaladas como estão.
