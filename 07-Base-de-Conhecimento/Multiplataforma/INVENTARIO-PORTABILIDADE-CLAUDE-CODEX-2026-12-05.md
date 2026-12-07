# Inventário retroativo de portabilidade Claude ⇄ Codex

Data: 05/12/2026

## Estado

Este inventário é a primeira entrega da recuperação retroativa. Ele foi produzido por leitura de registros, documentos, manifestos e listagens locais. Nenhum arquivo foi instalado no Codex, nenhum plugin foi ativado, nenhum serviço foi autenticado e nenhum teste de modelo foi executado.

O inventário registra conhecimento e capacidade potencialmente reutilizáveis. Ele não afirma equivalência de qualidade entre Claude e Codex.

## Fontes consultadas

- `SKILLS-REGISTRY.json`, `AGENT-REGISTRY.json`, `MCP-REGISTRY.json` e `TECHNOLOGY-REGISTRY.json`
- `07-Base-de-Conhecimento/Multiplataforma/METODO-IMA-WEB.md`
- `07-Base-de-Conhecimento/Multiplataforma/CONTINUIDADE.md`
- `07-Base-de-Conhecimento/Playbooks/PLAYBOOKS-CANDIDATOS.md`
- `11-Distribuicao/PROTOCOLO.md`
- pacote `11-Distribuicao/pacotes/codex-web-v0.1`
- inventário instalado e classificação multiplataforma
- manifestos das skills globais Claude, sem copiar seus conteúdos

Históricos brutos, memórias de projetos, credenciais, cookies, arquivos de cliente, Places OS e materiais de terceiros não foram incorporados ao inventário de portabilidade.

## Retrato do acervo

| Origem | Evidência local | Estado de portabilidade |
|---|---|---|
| Claude global | 70 skills pessoais catalogadas; famílias de web, motion, vídeo, documentos e design | conteúdo disponível para análise, execução depende de escopo e adaptador |
| Claude plugins | 24 plugins e 289 skills no inventário instalado | instalação e autenticação próprias, com revisão por licença e permissões |
| Hub | 2.284 registros de skills, 56 agentes, 72 MCPs, 68 tecnologias e 4 cases | fonte de índice e governança |
| Pacote Codex | 48 arquivos, 73.773 bytes; seis skills IMA, ferramentas e modelos | candidato isolado, ainda sem entrega de modelo homologada |
| Conhecimento de projetos | contratos visuais, scripts, QA, casos, decisões e handoffs | recuperar por referência e submissão sanitizada |

## Capacidades recuperáveis

Os estados usam três dimensões independentes. Conteúdo indica se o método e as instruções podem ser preservados. Execução indica se a plataforma consegue carregar e rodar a capacidade. Qualidade indica se há evidência de resultado comparável.

| ID | Capacidade | Conteúdo | Execução no Codex | Qualidade | Próxima ação |
|---|---|---|---|---|---|
| `cap-ima-method` | Método IMA web, briefing, ideia, contrato visual, piloto, ciclo ver–medir–corrigir | recuperável no Hub e no pacote | pacote candidato; adaptador de entrada de projeto | qualidade Codex ainda não comparada | consolidar método, critérios e defeitos em fonte canônica |
| `cap-ima-continuity` | estado, decisões, pendências, evidências e handoff | formalizado em `CONTINUIDADE.md` e `ima-continuidade` | diretamente aproveitável por arquivos de projeto | retomada a frio ainda não ensaiada | fixar `handoff.json` e `hub-lock.json` |
| `cap-web-taste` | Taste, vetos, repertório, anti-genérico e finish gate | disponível em 1.631 arquivos e 36,6 MB | requer adaptação por scripts, navegador e gate | Claude teve 3 invocações; não homologado no Codex | extrair princípios e `craft-floor` antes dos scripts |
| `cap-web-impeccable` | auditoria, crítica, polimento e comandos de acabamento | disponível em 63 arquivos e 2,26 MB | requer revisão de scripts e possível download | não avaliado no Codex | transportar referências e critérios, depois homologar comandos |
| `cap-frontend-design` | direção visual distinta e escolhas tipográficas e composicionais | 2 arquivos, 19,8 KB, licença presente | diretamente compatível no conteúdo | funcional preliminar no Claude; Codex pendente | piloto com briefing idêntico |
| `cap-ui-animation` | análise de curvas, gestos, springs, clip paths e motion | 24 arquivos, 185 KB, licença presente | requer FFmpeg, Python e revisão de processos | não avaliado | adaptar chamadas e usar fixture de animação |
| `cap-ima-qa` | revisão criativa, técnica, acessibilidade, corte, encaixe e evidência | skill e ferramentas no pacote Codex | projeto-local, sem instalação global | critérios escritos; qualidade comparativa pendente | defeitos plantados em página fictícia |
| `cap-motion-design` | beat map, ritmo, continuidade visual e tipografia cinética | 3 arquivos, 35 KB | conteúdo aproveitável | homologação funcional preliminar para planejamento | preservar licença e separar planejamento de render |
| `cap-hyperframes` | composição HTML, timeline, render frame a frame e presets | 81 arquivos, 1,17 MB | depende de CLI, Node, rede e runtime | homologação parcial no Claude | criar manifesto de runtime e fixture mínima |
| `cap-remotion` | criação, captions, elementos, render, studio, mapas e licença | 14 skills pessoais; `remotion-best-practices` tem 133 arquivos e 457 KB | partes diretas, partes exigem instalação, rede, chave ou licença | `remotion-best-practices` aguardando decisão | separar criação, captions, render e licença |
| `cap-remotion-hyperframes` | migração de Remotion e outras animações para HyperFrames | 76 arquivos, 168 KB; chamada manual | adaptador de tradução e verificação frame a frame | não homologado no Codex | preservar corpus de teste e registrar níveis de conversão |
| `cap-video-ffmpeg` | cortes, legendas, trilha, exportação e QA de vídeo | `editor-video-claude` tem 9 arquivos, 37 KB; `ffmpeg-qc` está em projeto | CLI compartilhada quando disponível; caminho parametrizado | editor funcional preliminar no Claude; Codex pendente | fixture audiovisual sem mídia de cliente |
| `cap-adobe-production` | scripts, processo nativo, fechamento, pré-voo e correção em arquivo Adobe | conhecimento e scripts extraídos de projetos | adaptador por aplicativo, licença e conectores | sem comparação multiplataforma | mapear scripts próprios e criar arquivo fictício |
| `cap-superpowers-procedures` | brainstorming, planos, debugging, TDD, revisão e verificação | plugin desligado; procedimentos registrados | exige adaptação de plugin e permissões | T0 e invocações históricas; sem equivalência | separar procedimentos úteis do plugin |
| `cap-web-performance` | performance, acessibilidade, SEO e Web Vitals | playbook, scripts e piloto em cópia | ferramentas dependem do projeto e navegador | piloto sem aceite final | preservar scripts e preparar regressão |
| `cap-reference-contract` | referência vista → decisão → evidência e contrato visual | documentos e modelo de projeto | diretamente por Markdown | qualidade depende de aceite humano | promover formato para fonte canônica |
| `cap-market-intelligence` | pesquisa estruturada, fato, recomendação, hipótese e manifesto | esquema `ima.market.v1` e cases | arquivo comum, sem conector obrigatório | casos existentes, portabilidade de qualidade pendente | separar método de dados de clientes |

## Manifestos-fonte com hash

Os hashes abaixo identificam os arquivos de instrução lidos. Eles permitem comparar futuras versões sem copiar o acervo inteiro.

| Arquivo | Tamanho | SHA-256 |
|---|---:|---|
| `Multiplataforma/METODO-IMA-WEB.md` | 3.656 B | `50943518c9874f6c34bcdca5dd810b7f191c54164a7075e51d4adbce27505804` |
| `Multiplataforma/CONTINUIDADE.md` | 1.926 B | `169bbc39b05a9d5ba277b08ae8331d9192f26a1f483fae774d74f94c43960d81` |
| `11-Distribuicao/PROTOCOLO.md` | 1.718 B | `87457cdb2691ed9953a6b1d8d5cc0eead114bab4f800fbc6a9653f2758d1fc72` |
| `codex-web-v0.1/skills/ima-metodo-web/SKILL.modelo.md` | 3.341 B | `f954d0e139ab34d68fc2cd7a23f73d8afb9db3419a281c3cae9cb12f7ac33f38` |
| `codex-web-v0.1/skills/ima-continuidade/SKILL.modelo.md` | 1.293 B | `67ecd63a53d8334e72dca950c4d6e37f0769c756203a8a2277e882f53890536d` |
| `codex-web-v0.1/LEIA-ME.md` | 2.625 B | `684d8ae49284b4d4c7f09ab3e622fb1adc2a678c02cf153366aac05725fa5789` |
| `codex-web-v0.1/SKILLS-E-RESERVA.md` | 4.617 B | `dc13a1fa2d1b65e146b7de845867c9161c724fde8ab8ac369a5e054d427cd916` |
| Claude `design-taste-frontend/SKILL.md` | 29.830 B | `e8325213eedeb2ad0ef0f3aa818a49d8a10f77cb9829ffd099bdb610026f5acd` |
| Claude `impeccable/SKILL.md` | 12.615 B | `92fd4f279b4114ef5ebabbe986a2a54e8262e93e0bbc16554e73f57c7747a95e` |
| Claude `frontend-design/SKILL.md` | 9.461 B | `b8009ae690dfa69edc7f08bb8715f32db8817112cfa4388741dbaf876c237df8` |
| Claude `ui-animation/SKILL.md` | 24.512 B | `a661ffcf1833a508668e87a2eceb9c1893c3b5b189a81c4f532be1fbfd5ac6f0` |
| Claude `hyperframes/SKILL.md` | 7.682 B | `b0f406b01c09d60cf8f50dfd6adf994f45b47f4f709de66f5e52b2d09b9b3153` |
| Claude `remotion-best-practices/SKILL.md` | 4.391 B | `b65ec262485151a7d105dd73e4ecea9e27e058c2d2d97be0f68531fbda75cb29` |
| Claude `remotion-to-hyperframes/SKILL.md` | 5.328 B | `349dccf0fbabf5ecabee929f01f3d5eaa2f0b0fbee3960daefcac23ffe906ee7` |
| Claude `editor-video-claude/SKILL.md` | 5.968 B | `104d4203545a5fd64d80fdd6fd51dc45e473837fbe78d63f898cbc6e2a00a71c` |

## Decisão de recuperação

O primeiro lote recuperável é documental e metodológico. Ele inclui Método IMA, continuidade, critérios de QA, contratos de referência, playbooks, scripts próprios e os manifestos das capacidades prioritárias. Skills volumosas, plugins, MCPs, hooks, downloads e arquivos de cliente ficam em inventário com adaptador e estado de homologação.

Não foi feita cópia para `.codex`, não houve instalação no perfil Claude e nenhum conteúdo bruto de conversa foi incorporado. O próximo estágio poderá gerar uma exportação canônica sanitizada a partir deste inventário, mantendo cada projeto preso à sua versão por lock.

## Próximos passos estáticos

1. Extrair dez críticas reais para regras e testes, sem carregar dados de cliente.
2. Mapear scripts próprios de render, Adobe, QA e pesquisa por dependência e licença.
3. Criar manifests de adaptador Claude e Codex para as capacidades listadas.
4. Formar uma matriz de submissões com origem, hash, sensibilidade e destino.
5. Atualizar o índice local do roteador com os `capability_id` deste inventário.
