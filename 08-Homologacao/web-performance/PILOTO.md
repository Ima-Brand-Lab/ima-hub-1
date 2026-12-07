# Piloto de web performance em cópia do site da Ímã (H1 a H3)

Data: 05/12/2026. Autorização: "Sim, autorizo o piloto". **O site original não foi alterado** (242 arquivos de código e conteúdo comparados byte a byte com a cópia de partida: nenhuma diferença). Nada publicado.

## Resultado
| Correção testada na cópia | Antes | Depois | Como foi medido |
|---|---|---|---|
| **C1** fonte substituta com largura ajustada (salto no blog) | CLS 0,160 (EUA) e 0,169 (Itália) | 0 isolada; 0,002 a 0,003 com as três juntas | Chrome, rede e CPU limitadas, 5 execuções |
| **C8** primeira capa do blog sem adiamento e com prioridade | LCP 1,76 a 2,17 s | 1,13 a 1,55 s nos 5 mercados | idem |
| **C6** formulário com limite de espera e reenvio seguro | serviço sem resposta: fica "enviando" sem fim | avisa a falha, libera reenvio com o mesmo identificador; pedido alterado ganha outro | Chrome, serviço que nunca responde (limite reduzido a 2 s no teste; padrão 15 s) |
| **C2** compressão e cache (simulação de hospedagem) | LCP início BR 1,20 s; Web Design EUA 2,70 s | 0,91 s; 2,48 s (e cerca de 40 KB a menos por página) | Lighthouse celular, 3 execuções, 2 rodadas alternadas |

C2 não é mudança no site: é o que a hospedagem precisa fazer. Cache longo só depois de pôr versão no nome dos arquivos.

## Preservação do design e funcionamento (as três correções juntas)
| Verificação | Resultado |
|---|---|
| Comparação visual, 9 páginas em 375, 768, 1280 e 1440 | 36 capturas, nenhuma diferença; original contra original também zero. Com movimento desligado e sem vídeo: **não cobre animação** |
| Links e SEO | 130 páginas e 120 públicas, 0 falhas |
| Testes unitários | 16 e 11 aprovados |
| Fluxo no navegador (painel, blog, preço, CRM) | 29 de 29 |
| Chamadas grandes cortadas | 220 combinações, 0 |
| Varredura no navegador | 130 páginas, formulários 5 de 5; 40 ocorrências, todas de fontes do Google no SaaS Lab, iguais em quantidade no original |

**Falta o aceite visual de uma pessoa** (portões G4 e G9). A diferença de C1 só existe no instante anterior ao carregamento da fonte oficial.

## Skills diante de 16 defeitos semeados (H1)
`web-design-guidelines` 7 · `frontend` 10 · Impeccable (`optimize`, `harden`, `audit`) 13 · união 14. Nenhuma cobre por regra: chamada duplicada e reenvio que duplica contato. Uma execução por skill, página criada por esta sessão. Detalhe: `evidencias/piloto/H1-skills.md`.

Mudança no playbook 11: revisar com `web-design-guidelines` **e** as referências da Impeccable; medir com `frontend` e Lighthouse; duas regras próprias para o que ninguém cobre.

## Lighthouse (laboratório, variante final com compressão e cache)
Desempenho 98 a 100 e acessibilidade 100 nas 7 páginas medidas. SEO 69 porque a prévia é bloqueada para busca de propósito. Boas práticas 96 na página de identidade por defeito do meu servidor de teste (não entregou um arquivo de fonte com vírgula no nome), o que também torna os números dessa página aproximados. **Não é nota do site publicado.**

## Descartado e por quê
- A primeira medição mostrou bloqueio de 2,4 a 9,2 s na página inicial e em Web Design. Em quatro rodadas posteriores ficou em 17 a 25 ms com e sem correção: atribuo a carga da máquina, sem ter registrado a carga naquele momento. Não usar.
- A primeira bateria de testes não registrou nada por erro no meu script, que também escreveu em arquivos de teste da cópia. Foram restaurados do original e tudo foi repetido.
- Duas varreduras no navegador testaram um servidor antigo que ficou ligado. Anuladas e repetidas com limpeza e conferência do processo.
- A varredura original do projeto é instável: caiu no meio em algumas tentativas, também na versão sem alteração, e deixa o servidor ligado quando cai.

## Limites
Laboratório num único computador, servidor local, conteúdo de `content/` (não o banco do painel), fontes oficiais instaladas no Windows (o build de produção não as leva). Sem INP, sem usuários reais, sem Safari, Firefox ou aparelho físico, sem axe. O script `lh-audit.sh` da skill `frontend` não foi testado; usei um roteiro próprio.

## Não testado
Imagens responsivas e AVIF, pôster do vídeo de Web Design, fontes do SaaS Lab no próprio site (exige autorização para baixar), retirada dos arquivos órfãos (conferir antes no banco do painel), medição de usuários reais.

## Instalado e onde está
Lighthouse 13.7.0 (npm, Apache-2.0), sem scripts de instalação, em `D:\HUB_PILOTO_WEBPERF\ferramentas` (cerca de 94 MB). Nada global. A pasta do piloto contém cópia do site: confidencial.
- Correções: `D:\HUB_PILOTO_WEBPERF\correcoes-piloto.patch` (3 arquivos) e `scripts\aplicar.py`.
- Roteiros: `D:\HUB_PILOTO_WEBPERF\scripts\` (medir, cls, visual, comparar, form, testes, servidor).
- Números: `evidencias/piloto/`.

## Observação
Outras frentes alteraram o Hub durante o piloto. O `HANDOFF.md` registra a contenção das três skills como aplicada em 05/12; a auditoria ainda a descreve como pendente. Não conferi essa aplicação. O piloto não executou scripts da Taste Skill.

## Próximo passo (H4, precisa de autorização)
Aplicar C1, C6 e C8 ao site original: ponto de recuperação, aplicar, rodar testes e comparação visual, aceite de uma pessoa. Não resolve os bloqueios de publicação: licença das fontes, formulário real, hospedagem e textos legais.
