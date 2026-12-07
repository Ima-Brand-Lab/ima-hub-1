# Claude Migration Kit — plano de migração e recuperação

**Estado: restauração de arquivos ensaiada em 05/12; migração para outro computador ou conta nunca ensaiada.** Não há promessa de equivalência: modelo, ferramentas, permissões e disponibilidade podem diferir.

## O que precisa ir junto
| Grupo | Onde está hoje | Como levar | Observação |
|---|---|---|---|
| Skills pessoais | `%USERPROFILE%\.claude\skills` | backup ZIP em `10-Arquivo/backups` | cobre também `.codex\skills`, `.claude\clickeria`, `CLAUDE.md`, `settings.json` |
| Skills da conta (sincronizadas) | `%USERPROFILE%\.claude\skills\synced` | cópia local (preservação) e ZIPs; reativar na conta nova | a cópia guarda os arquivos; a ativação é da conta |
| Plugins | conta Claude / diretório; conteúdo sincronizado em `.claude\plugins\synced` | reinstalar pelas versões do baseline; a cópia local serve de referência | carregar plugin a partir da cópia **não foi testado** |
| Recursos nativos (navegadores, controle do computador, sessões) | aplicativo | instalar o aplicativo e a extensão | aprovações não transportam |
| Conectores e MCPs | conta e arquivos `.mcp.json` / `config.toml` | `MCP-REGISTRY.json`; autenticar de novo | nunca copiar credenciais |
| Instruções | `CLAUDE.md` global e de projetos, `INDICE-SKILLS.md` | copiar, revisando caminhos | |
| Memória de projeto | `%USERPROFILE%\.claude\projects\*\memory` | cópia local (preservação) | pode conter dados de cliente; não vai para pasta sincronizada |
| Transcrições | mesma pasta e `.codex\sessions` | cópia local (preservação), com segredos reconhecíveis removidos | são a evidência dos cases; retomar uma conversa numa instalação nova **não foi testado** |
| Agentes | plugins; Places OS tem os seus | `AGENT-REGISTRY.json` | Places OS migra pelo processo dele |
| Ferramentas | Python, Node, Git, FFmpeg, Chrome, Adobe, fontes | versões no baseline | Adobe e fontes dependem de licença e login |
| Conhecimento | Hub, pastas de projeto no Drive | acesso ao Drive | letras de unidade (H:, I:) fazem parte de vários scripts |
| Configurações de segurança | `settings.json` (plugins desligados, ajustes de skills) | copiar e conferir | ids de plugin podem mudar |
| Evals e portões | `EVALS-PLAN.md`, `QUALITY-GATES.md` | vão com o Hub | |

## Procedimento
1. Antes: `python 00-Gestao/tools/baseline.py`, `preservar.py gravar` e `preservar.py verificar`.
2. Destino: instalar aplicativo, Python, Node, FFmpeg, Chrome, Adobe e fontes.
3. Montar o Drive; conferir letras de unidade.
4. `preservar.py restaurar <pasta vazia>` (ou extrair o ZIP numa pasta temporária); copiar para o perfil **sem sobrescrever** o que já existir sem comparar.
5. Reativar plugins e skills da conta; aplicar desligamentos (`superpowers`, `remotion`).
6. Autenticar conectores um a um, pelo próprio usuário.
7. Verificar: `baseline.py --comparar`; `hub.py verificar skills.lock.json`; uma sessão nova listando skills.
8. Reproduzir um caso de referência em cópia (suíte E1 ou E3) e comparar com pessoa.

## Rollback
Guardar o perfil anterior do destino antes de copiar; restaurar a pasta. Ver `ROLLBACK-PLAN.md`.

## Codex
O formato `SKILL.md` é comum, mas ferramentas, ganchos e permissões diferem. Testar skill a skill em `.agents/skills` de um projeto descartável; não apontar o Codex para a pasta de skills do Claude.

## Lacunas do kit
Cópia local sem criptografia e no mesmo computador; fontes e licenças não inventariadas; programas não vão na cópia; migração para outro computador nunca testada.

## Preservação permanente (desde 05/12/2026)
Ferramenta: `00-Gestao/tools/preservar.py`; destino e regras em `preservar_config.json`. Preserva arquivos **e** a inteligência operacional (decisões, cases, playbooks, memórias, históricos, instruções e métodos dos projetos).

### Três camadas
| Camada | Onde | Conteúdo | Estado |
|---|---|---|---|
| 1. Cópia local protegida | `D:\HUB_PRESERVACAO\versoes` (outro disco físico; só o usuário, administradores e o sistema) | tudo o que a ferramenta lê, com segredos reconhecíveis removidos | em uso |
| 2. Versão portátil sanitizada | proposta: `10-Arquivo/portatil/<versão>/` no Hub (pasta New do Drive) | só método próprio: sem históricos, memórias, clientes, material de terceiros ou caminhos do computador | **só simulada** (`preservar.py portatil`) |
| 3. Reconstrução por documentação | Hub: baseline, registros, `MCP-REGISTRY.json`, este plano | o que se reinstala ou se reativa | documentada, não ensaiada |

### O que dá para recuperar
| Item | Na cópia local | Depende de conta ou programa | Comprovação |
|---|---|---|---|
| Skills pessoais, de agentes e do Codex | arquivos | não | 70 de 70 skills pessoais restauradas idênticas ao Golden Baseline; as demais conferidas por hash |
| Skills da conta | arquivos | ativação na conta | só os arquivos |
| Plugins | conteúdo sincronizado | instalação e atualização pelo diretório | carregar da cópia: não testado |
| Instruções (`CLAUDE.md`, `AGENTS.md`, índice de skills, design systems) | arquivos | não | arquivos conferidos por hash |
| Hooks e configurações | arquivos, com valores sensíveis removidos | repor valores e rever caminhos | funcionamento não testado |
| MCPs e conectores | só a definição (extrato sem segredos) | autenticar de novo; conectores são da conta | não testado |
| Agentes | os que existirem em arquivo; os de plugins vêm com o plugin | genéricos do aplicativo | não testado |
| Memórias (Claude e extrato do Codex) | texto | recolocação manual | leitura, não uso |
| Históricos locais | texto | conversas só na nuvem **não entram** | legíveis; retomar conversa: não testado |
| Decisões e metodologias dos projetos | documentos das pastas onde houve sessão (até 4 níveis) | acesso aos Drives | só o que casa com os nomes de documento |
| HyperFrames 0.10.2 e navegador | `runtimes\hyperframes-0.10.2` | Node | restauração não ensaiada |
| Senhas, tokens, cookies, logins | **nunca copiados** | o usuário entra de novo | — |
| Adobe, Python, Node, FFmpeg, fontes | não copiados | reinstalar com licença própria | versões no baseline |
| Material bruto e entregas de clientes; `D:\HOMOLOG_VOZ`; `D:\HUB_PILOTO_WEBPERF`; Places OS | **fora do escopo** | backup próprio de cada um | — |

### Primeira versão válida e ensaio (05/12/2026)
Versão `20261205-033519`: 6.871 arquivos (skills 3.426; plugins 2.606; históricos 363, cerca de 1,9 GB; documentos de projeto 202; Hub 184; instruções 60; memórias 26; configurações 4), 0 falhas. `verificar`: 0 objetos com problema. `ensaiar`: 6.871 de 6.871 restaurados e conferidos por hash em pasta vazia; 3 JSON de configuração legíveis. Isso comprova a devolução dos **arquivos**, não o funcionamento do Claude a partir deles.
Ficaram de fora: 6 arquivos com nome de segredo, 2 históricos que gravaram no Places OS, 1 item do Places OS. Removidos do conteúdo: 93 trechos (64 campos de segredo, 10 endereços com senha, 9 tokens JWT, 8 cookies, 2 valores de configuração).
A versão `20261205-031831` tem defeito (o filtro apagou identificadores e trechos de imagens); está marcada com `ATENCAO.txt` e não deve ser usada.

### Limites da proteção
- A remoção de segredos é por padrões. Senha escrita em frase livre, ou segredo visível em imagem dentro de um histórico, pode passar. A cópia é material sensível e não deve ir para pasta sincronizada.
- Sem criptografia: administrador ou quem tiver o disco em mãos consegue ler.
- Protege contra perda do disco C:, **não** contra furto, incêndio ou defeito do computador inteiro. Para isso falta uma cópia fora dele (disco externo ou pacote criptografado).

### Rotina
| Quando | Comando (a partir da pasta do Hub) |
|---|---|
| antes de mudar instalação global, e ao menos 1 vez por semana de uso | `python 00-Gestao/tools/preservar.py gravar` |
| depois de gravar | `python 00-Gestao/tools/preservar.py verificar` |
| 1 vez por mês ou após mudar as regras | `python 00-Gestao/tools/preservar.py ensaiar` |
| antes de qualquer pacote portátil | `python 00-Gestao/tools/preservar.py portatil` |

Não há agendamento automático: criar um é configuração persistente e depende de autorização. Cada versão é incremental; nada é apagado sozinho. Aprendizado novo de projeto entra por `07-Base-de-Conhecimento/Submissoes/MODELO.md`, para não depender só de histórico de conversa.

## Migração bidirecional Claude ⇄ Codex

### Objetivo

O Migration Kit passa a cobrir os dois ambientes e a recuperar primeiro o patrimônio existente no Claude e nos projetos anteriores. O kit entrega conhecimento, critérios, scripts auditados, registros e adaptadores. Cada plataforma mantém seu formato de skill, agente, MCP, hook, permissão e autenticação.

Places OS permanece separado. Seus agentes, memórias, dados, históricos, entregáveis e homologações não entram na migração bidirecional. O Hub registra apenas a separação e os limites de interoperabilidade.

### Fonte canônica

O Hub é a origem de conhecimento sanitizado. Cada capacidade deve ter um `capability_id` estável, versão, finalidade, fontes, hashes, licença, dependências, sensibilidade, evidências, estado de compatibilidade e adaptadores Claude e Codex. `SKILLS-REGISTRY.json`, `AGENT-REGISTRY.json` e `MCP-REGISTRY.json` permanecem índices. Conteúdo de cliente, segredos, credenciais, cookies, históricos brutos e material de terceiros ficam fora da fonte compartilhada.

O Google Drive continua adequado para o Hub e artefatos grandes. Um GitHub privado pode receber somente uma exportação por lista de permissão com método, adaptadores, scripts próprios, manifests, testes e locks. O retorno ao Hub ocorre por submissão revisada. Não haverá espelhamento automático de pastas.

### Compatibilidade por tipo

| Recurso | Tratamento no kit |
|---|---|
| Skills Markdown | reutilizar conteúdo quando não houver dependência de plataforma; adaptar front matter e descoberta |
| Agentes | converter formato, escopo, permissões e localização Claude para `.codex/agents` quando aplicável |
| MCPs | levar apenas definição sem segredo; reconfigurar e autenticar separadamente |
| Hooks | revisar individualmente; não copiar ativação automaticamente |
| Scripts | parametrizar caminhos, ferramentas, rede, licença e limites de execução |
| Instruções | manter método em fonte comum e entradas pequenas em `CLAUDE.md` e `AGENTS.md` |
| RAG | começar por índice lexical versionado e busca local, sem infraestrutura nova |
| Ferramentas | registrar versão e disponibilidade; separar CLI comum de conectores de conta |

### Recuperação retroativa

#### R0 — inventário

Mapear históricos locais, memórias, cases, decisões, críticas, referências, scripts, testes, métodos e resultados de QA produzidos no Claude e nos projetos. Cada item recebe origem, hash, autor, data, sensibilidade e classificação entre reutilizável, específico de cliente, dependente de ambiente ou dependente de conversa.

#### R1 — canonização

Formalizar Método IMA, crítica que vira regra, portões de direção, QA, render e inspeção, produção Adobe, pesquisa estruturada e continuidade. Taste e Impeccable entram primeiro como critérios, repertório, vetos e `craft-floor`. Scripts, downloads, executáveis e gates ficam em trilha de homologação.

#### R2 — expansão do pacote candidato

Partir de `codex-web-v0.1` e acrescentar manifesto, adaptadores, handoff, locks, roteador, trilhas audiovisual e Adobe, fixtures e validadores. Remotion deve ser separado em criação, captions, render e licença. HyperFrames deve declarar runtime, rede e processo. FFmpeg deve ser CLI parametrizada com QA. Superpowers deve ser tratado como procedimento e adaptação de plugin, com compatibilidade própria.

#### R3 — distribuição por projeto

Gerar um conjunto de capacidades por intenção e etapa. O projeto recebe índice, entrada de consulta, `.skills-hub/hub-lock.json`, `handoff.json` e `RETORNO-AO-HUB.md`. A entrada consulta o roteador local no começo e no fim da sessão, sem depender da consulta manual ao chat do Hub.

#### R4 — retorno e propagação

Claude e Codex submetem aprendizados sanitizados ao Hub. Uma melhoria aprovada altera uma versão canônica e gera adaptadores. Projetos novos podem adotar a versão. Projetos antigos permanecem presos ao lock até solicitar atualização, executar regressão e registrar o resultado.

### Continuidade entre plataformas

O `handoff.json` deve conter projeto, etapa, conjunto de arquivos, decisões, critérios, estado, evidências, hashes, capacidades realmente usadas, plataforma, modelo, pendências e próximo passo. Ele não deve conter transcrições, credenciais, cookies, tokens ou dados de cliente. O mesmo formato serve para Claude → Codex e Codex → Claude.

### Capacidades prioritárias

| Capacidade | Transferência inicial | Homologação posterior |
|---|---|---|
| Método IMA | método, critérios, playbooks, continuidade e QA | retomada a frio e E1/E2 |
| Taste | repertório, vetos, críticas e decisões | piloto web comparativo |
| Impeccable | referências e `craft-floor` | scripts, gates, licença e download |
| Frontend Design | skill e metadados existentes | mesmo briefing nas duas plataformas |
| UI Animation | vocabulário, critérios e skill adaptada | fixture de motion e dependências |
| IMA QA | critérios e defeitos plantados | regressão visual e técnica |
| Adobe | scripts e critérios com adaptadores | arquivo fictício por aplicativo |
| Remotion | skills separadas por função e licença | render, captions e qualidade |
| HyperFrames | manifesto de runtime e scripts | ensaio isolado com rede autorizada |
| FFmpeg | CLI, presets e QA versionados | codecs, áudio, legendas e rollback |
| Superpowers | procedimentos úteis e mapa de compatibilidade | plugin e permissões por plataforma |

### Roteamento e medição

O roteador deve usar intenção, etapa, complexidade, dependências e complementaridade. Ele pode carregar várias capacidades de um mesmo workflow, com conhecimento diferente em planejamento, execução, refinamento e validação. Cada consulta registra timestamp, fingerprint, versão do índice, seleção e complementos.

Os critérios de aceitação distinguem capacidade, compatibilidade e qualidade. O kit só declara equivalência de qualidade após comparações controladas com critérios comuns, defeitos plantados, retrabalho, tempo e consumo.

### Segurança, concorrência e reversão

- exportação por lista de permissão
- classificação e sanitização antes de qualquer cópia
- verificação de segredo, licença, hash, caminho e dependência
- um proprietário de escrita por arquivo canônico
- branches ou staging para submissões concorrentes
- rejeição de sobrescrita silenciosa
- atualização explícita do projeto
- rollback para o lock e a versão anterior
- nenhum login, token ou credencial no kit
- segregação de clientes, memórias e históricos
- Places OS fora do namespace e do fluxo

### Critérios de aceitação do Migration Kit

1. O inventário retroativo cobre o patrimônio reutilizável e informa o que ficou pendente.
2. O Método IMA pode ser retomado no Codex sem conversa anterior.
3. Cada `capability_id` aponta para conteúdo canônico e adaptadores das duas plataformas.
4. A entrada do projeto consulta o índice nos dois ambientes e grava o log local.
5. A atualização canônica gera versão nova, preserva locks antigos e permite rollback.
6. Conflitos entre escritores são detectados sem perda silenciosa.
7. E1, E2 e E5 medem qualidade e consumo por plataforma.
8. Places OS permanece separado em arquivos, dados, agentes, memórias e homologações.

### Ordem de implementação

P0 recupera e canoniza o patrimônio, cria handoff, locks, índice e roteador. P1 amplia `codex-web-v0.1` com adaptadores, audiovisual, Adobe, Taste, Impeccable e QA. P2 executa homologação técnica e comparação de qualidade com autorização. P3 alimenta GitHub privado por allowlist e propaga versões para projetos antigos por atualização explícita.

### Estado da primeira exportação sanitizada

O primeiro lote canônico foi gravado em `11-Distribuicao/pacotes/migration-kit-canonico-v0.1`. São 93 arquivos, com Método IMA, continuidade, QA, Taste, Impeccable, templates de projeto e seis scripts próprios de inspeção. O `CANONICAL-MANIFEST.json` registra hashes da fonte e da exportação, tamanhos, categorias e exclusões.

Uma referência absoluta de projeto e identificadores de sessão que estavam no documento-fonte do Método IMA foram removidos somente da cópia exportada. A fonte original não foi reescrita. A revisão confirmou ausência de dados de clientes, Places OS, credenciais, históricos brutos, assets, executáveis e `node_modules` no lote.

O pacote é uma exportação canônica documental. A instalação no Codex, a ativação de plugins e a equivalência de qualidade continuam pendentes de etapas autorizadas.

### P0 estático concluído

Foram concluídos os cinco entregáveis iniciais sem instalação ou consumo de créditos:

1. dez críticas sanitizadas convertidas em regras e testes genéricos;
2. mapa de scripts de renderização, Adobe, QA e pesquisa, com dependências e licença;
3. manifestos de adaptação Claude e Codex para 17 capacidades reconciliadas;
4. matriz de portabilidade com origem, hash, sensibilidade, destino e homologação;
5. atualização do índice local com os `capability_id`.

Os arquivos estão no mesmo pacote canônico. A próxima etapa continua sendo homologação técnica e comparação de qualidade, mediante autorização própria.

### Correção estática pós-P0

O staging canônico foi corrigido sem instalar ferramentas ou alterar configurações. Os 16 `desktop.ini` foram removidos e adicionados à lista de exclusões. `PORTABILIDADE-MATRIX.csv`, os dois adaptadores e o índice local agora usam os mesmos 17 `capability_id`, com `cap-reference-contract` e `cap-market-intelligence` reconciliados.

O roteador foi movido para `11-Distribuicao/pacotes/migration-kit-canonico-v0.1/router/`. O pacote preserva `router_prototype.py`, `capability-index.json`, `README.md` e `router-usage.jsonl`; o manifesto registra hashes, origem histórica e localização canônica. A inteligência de mercado entra apenas como esquema e procedimento, sem dados de clientes ou Places OS.

A validação estática confirmou 102 entradas de conteúdo no manifesto, presença de todas, hashes correspondentes e nenhum `desktop.ini`. O kit segue documental e somente leitura, sem instalação Codex, publicação ou consumo de créditos.
