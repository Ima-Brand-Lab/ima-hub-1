# Auditoria estática de três skills: design-taste-frontend, hyperframes, media-use

Data: 05/12/2026. Somente leitura: nenhum script, gancho, CLI, npx, npm ou teste das skills foi executado; sem uso de rede; nenhum arquivo de credencial, .env ou cookie foi aberto. Nada foi alterado fora deste relatório e de `00-Gestao\data\tres_skills.json`. Conclusões são de leitura de código; nada foi provado em execução.

## 1. Risco principal em componente ativo: gancho da design-taste-frontend

**Gravidade: alta, condicionada a um projeto preparado por terceiro.** Hoje não há gate armado em nenhuma pasta pesquisada.

O que acontece: depois que a skill é usada numa sessão, o gancho roda ao fim de cada resposta. Se houver `.taste-skill/build.json` na pasta (ou até dois níveis abaixo), ele executa `gate.mjs`, que sobe um servidor em 127.0.0.1 e abre a página num Chrome oculto.

Condições para exploração:
1. skill invocada na sessão;
2. pasta de trabalho com um `build.json` vindo de fora (repositório clonado, pacote de cliente ou fornecedor), com menos de 24 h de modificação;
3. a página e a raiz do servidor são definidas pelo projeto: campo `root` (aceita caminho absoluto; a página precisa estar dentro dele) ou muitos `../` nas referências da página.

Impacto: o JavaScript da página lê o que estiver sob a raiz, inclusive arquivos ocultos, e a rede externa não é bloqueada. Se o projeto estiver dentro da pasta do usuário e a raiz for essa pasta, arquivos de login ficam ao alcance. Há ainda gravação de `.jpg` fora da pasta de saída (nome montado com texto da página) e retorno de texto da página para o Claude na mensagem de bloqueio.

Projetos expostos: os que usaram a skill (IMA, 04/12). Nenhum deles tem gate armado; o gancho rodou ali em 170 a 300 ms, sem bloquear.

### Contenção reversível proposta (não aplicada)
1. Copiar `C:\Users\USUARIO\.claude\skills\design-taste-frontend\SKILL.md` para `10-Arquivo` do Hub. SHA-256 atual: `0c7a5852a5217be79cab422c6d58329b776f0c25bd6da8a7a01707ce75be6206`.
2. Remover do cabeçalho as linhas 14 a 19 (de `hooks:` até `timeout: 600`), mantendo o `---` que fecha o cabeçalho.
3. Reiniciar as sessões abertas (o gancho já registrado continua nelas).
4. Conferir: após usar a skill em uma sessão nova, o fim de resposta não deve listar `gate.mjs`.

Como desfazer: copiar o arquivo salvo de volta, conferir o SHA-256 e reiniciar. Uma atualização da skill traz o gancho de volta. `user-invocable-only` não resolve (o gancho continua sendo registrado ao invocar) e desligar todos os ganchos seria amplo demais.

Os critérios criativos continuam inteiros sem o gancho: estão em texto no SKILL.md e em `references/`. O gate continua disponível à mão (passo 6 da skill), com as mesmas fragilidades: usar só em projeto próprio, sem `root` apontando para fora, e de dentro do Claude Code.

## 2. Classificação dos demais riscos

| Ordem | Skill | Gravidade | Risco |
|---|---|---|---|
| 1 | design-taste-frontend | Alta (condicionada) | gancho abre página de projeto com raiz e rede livres |
| 2 | hyperframes e media-use | Alta | executam a versão mais nova do npm a cada comando |
| 3 | hyperframes | Alta | `usage` lê o login do Claude/Codex e usa o token; a skill manda rodar |
| 4 | media-use | Média (latente) | geração paga sem informar preço; sem login hoje |
| 5 | media-use | Média | `pip install` automático |
| 6 | media-use | Média | leitura de credenciais e de chaves em `.env` de projeto |
| 7 | hyperframes | Média | comandos de publicação, nuvem, cobrança e atualização de skills |
| 8 | design-taste-frontend | Média | escrita de .jpg fora da pasta; texto da página devolvido ao Claude |
| 9 | hyperframes e media-use | Baixa hoje | telemetria (desligada na configuração local) |
| 10 | design-taste-frontend | Baixa | `taskkill` sem caminho completo (deve estar mitigado) |

## 3. Pistas anteriores: o que se confirmou

| Pista | Resultado |
|---|---|
| Beacon de telemetria a cada início | Confirmado como instrução (`events --skill=...`). Porém `~/.hyperframes/config.json` tem `telemetryEnabled=false`, e o CLI 0.10.2 respeita isso: com essa configuração o evento não é enviado. A nota anterior só olhou as variáveis. |
| Lançador roda a versão mais nova | Confirmado (`hyperframes@>=0.9.34`). |
| Leitura de `~/.hyperframes/credentials` | Confirmada no código. O arquivo não existe hoje neste PC. |
| Gancho Stop busca `gate.mjs` em vários lugares, 600 s | Confirmado. |
| O gancho pode executar um `gate.mjs` de dentro do projeto | **Não se sustenta nas condições normais.** No Claude Code 2.1.335, ganchos de skill recebem `CLAUDE_PLUGIN_ROOT` = pasta da skill; `CLAUDE_SKILL_DIR` não é definida como variável do gancho (a substituição de texto não alcança a forma `${CLAUDE_SKILL_DIR:+...}`). Assim a cópia global é encontrada antes das do projeto. A cópia do projeto só rodaria se `scripts/gate.mjs` global sumisse, ou se a própria skill carregada for a do projeto. Conclusão por leitura do binário, sem teste em execução. |

## 4. design-taste-frontend

- Origem: `leonxlnx/taste-skill`, commit `f6b76575f949707b4e3c37cd86cb44b0b98643e8`, baixado em 17/11/2026. Licença MIT (API do GitHub na instalação; a pasta não traz o arquivo). Versão 2.5.1. 1631 arquivos.
- Cadeia do gancho: comando no SKILL.md → `gate.mjs` → `consistency.mjs` e `assets/layout/check.mjs` (que injeta `layout-check.js`) → `copy-lint.mjs` → um vigia em linha (`node -e`) → Chrome/Edge → `taskkill`. Não há importação de pacotes externos nem `eval` de código do projeto no Node. O JavaScript da página roda apenas no navegador.
- Gravações: `.taste-skill/` (build.json, build.done.json, gate.json, gate-blocks.json, unarmed.json, relatórios, recortes, rendered.html); `gate-hook-missing.txt` se o gate sumir.
- Exclusões: perfis temporários do Chrome criados por ele; `build.json` ao encerrar o build; recortes `NNN-*.jpg` antigos na pasta de saída; `rendered.html` anterior.
- Processos encerrados: apenas os que ele iniciou, por PID, com a árvore filha. Chrome sem `--no-sandbox`.
- Rede: servidor em 127.0.0.1 (portas 5200-5299 e 5770-5779); depuração do Chrome em porta local aleatória; a página pode acessar a internet; o Node busca URLs ligadas à página. Sem telemetria encontrada na cadeia. `--quick` (usado pelo gancho) ainda clica no botão de menu móvel; sem `--quick` também preenche e envia formulários locais com a resposta interceptada, o que importa em servidor de desenvolvimento.
- Credenciais lidas: nenhuma por projeto. Variáveis: CHROME_PATH, LOCALAPPDATA, PROGRAMFILES, HOME, USERPROFILE, TASTE_SKILL_TMP, CC_*.
- Fora do gancho (acionados pelas instruções): `photos.mjs` (Wikimedia, picsum), `icons.mjs` (jsdelivr), links de Google Fonts. Não auditados por inteiro.
- Travas que existem: só URL local, orçamento de 9,5 min, limite de bloqueios, outra sessão não fica presa, build parado há 24 h libera.

### Método e critérios de qualidade visual
Briefing define o tipo de negócio; sorteio de paleta, tipografia, hero e momentos com histórico (para as páginas não saírem iguais); texto escrito antes; uma ideia e uma seção por tela; bordas esquerda e direita iguais; sem legenda sob imagem; fotos reais; microinterações discretas; efeitos só para tecnologia. Conferência: contraste (texto 7:1, legendas 4,5:1), corpo mínimo 16 px, seções de 1 ou 2 telas, área vazia (aviso acima de 35%, falha acima de 50%), alvos de toque de 44 px, no máximo 4 contextos WebGL, imagem vazia, sobreposição, texto cortado; lint de texto contra clichês de IA (em inglês); gate com 3 rodadas e no máximo 5 dispensas justificadas. Limites: calibrado para sites de empresa em inglês e alemão, e sorteia direção visual, o que pode atropelar manual de marca.

### Comparação
| Item | O que é | Executa código sozinho | Equivalência |
|---|---|---|---|
| "Taste Skill" dos materiais da IMA | O registro `WEB\WORK\SKILLS_USO.md` aponta para esta mesma pasta, "tasteskill 2.5.1"; `BRANDING\WORK\SKILLS_USO.md` diz 2.5. Os documentos iniciais citam o repositório Leonxlnx/taste-skill | Na IMA registraram gate, sorteios e scripts não executados; o gancho, porém, disparou (saindo sem build) | É a mesma skill, usada só como critério |
| html-ppt-taste-editorial, web-prototype-taste-brutalist | Derivados resumidos do repositório taste-skill, para deck e protótipo | Não achado (2 arquivos cada) | Parentes, não equivalentes |
| high-end-visual-design, minimalist-ui, industrial-brutalist-ui | Provavelmente do repositório taste-skill-classics (commit 5e08c9383d, MIT); origem não reconferida arquivo a arquivo | 2 arquivos cada | Estilos, sem verificador |
| impeccable 4.9.2 | Direção de arte e comandos de crítica e polimento; Apache 2.0 | Sem gancho no cabeçalho; tem lançador próprio e gancho opcional por projeto (não auditados) | Sobrepõe em crítica e acabamento; modos mais amplos (app, painel, docs) |
| frontend-design | Orientação textual da Anthropic (SKILL.md e licença) | Não | Mesma intenção anti-genérico, sem verificação automática |
| unslop (quarentena) | Passo a passo de limpeza visual; CC BY 4.0; 2 scripts opcionais, sem ganchos (resumo de auditoria e SKILL.md lido no zip) | Não | Complementa em redesenho; não substitui |
| ui-ux-pro-max (quarentena) | Base pesquisável de estilos e UX em CSV e Python; MIT mista; plugin com geradores que carregam `.env` | Sem ganchos; pacote `stack/` perigoso conforme resumo | Consulta, não verificador. Já existe versão instalada |

## 5. hyperframes e media-use

- Origem: `heygen-com/hyperframes`, commit `133965e4f52ea8e6a161562f9905177b96227f4c`, 17/11/2026. Apache-2.0. Sem versão na skill. CLI no cache: 0.9.64 e 0.10.2.
- Código externo: pacote npm (versão aberta), registro de ~450 blocos instalados como código no projeto, `skills update`, `pip install`, modelos locais (Whisper, Kokoro, MusicGen), CDN (`bake-basemap.mjs`).
- Telemetria: PostHog. Evento do beacon: nome da skill mais dados de máquina e ambiente (SO, versão, CPU, memória, Docker/CI/WSL/terminal, tipo de agente, TERM_PROGRAM, grupos de teste, id anônimo); com login, usuário HeyGen e, na identificação, e-mail. Os scripts de media-use mandam tipo de mídia, origem e provedor, sem texto, nomes ou caminhos. `$ip` vai como nulo (o servidor ainda vê a conexão). Desligamentos respeitados: CLI aceita `HYPERFRAMES_NO_TELEMETRY` e `DO_NOT_TRACK` (1, true, yes, on), modo dev e `telemetryEnabled=false`; scripts de media-use aceitam as variáveis com valor 1, `CI`, `NODE_ENV=development` e `telemetryEnabled=false`.
- Atualização: a instalação silenciosa do CLI fica desativada quando o uso é por agente (0.10.2); checagens de versão e de skills rodam em segundo plano. `init` sem `--skip-skills` pode instalar skills que faltam.
- Credenciais: ver riscos. `usage` na 0.10.2 envia o token somente ao provedor correspondente; também existe na 0.9.64 (arquivo não lido). Os arquivos de login do Claude e do Codex existem neste PC; só a existência foi conferida.
- Pagos: HeyGen (créditos ou chave), ElevenLabs, Gemini/Lyria, renderização em nuvem.
- Histórico: nas transcrições, beacon e `auth status` rodaram no BeLi (20/11) sem variável de desligamento no comando; não dá para saber se `telemetryEnabled` já estava falso naquela data.

### Como fixar versão (não aplicado)
O media-use usa o mesmo lançador (`hyperframes\scripts\plugin-cli.mjs`), então uma troca cobre as duas skills.

- Opção mínima: trocar no `plugin-cli.mjs` a linha do `STANDALONE_CLI` por `"hyperframes@0.10.2"` (SHA-256 atual do arquivo: `2f93e37115183b3c4d13f84f7207a44c17411b2107a7515e0c59076d7da5a3bc`). Desfazer: restaurar a cópia. Limite: dependências do pacote continuam resolvidas pelo npm.
- Opção oficial: instalar como plugin, cujo manifesto fixa a versão e bloqueia `skills update`. Exige instalação autorizada.
- 0.10.2 foi escolhida por já estar no cache; não foi auditada por inteiro nem testada aqui.

### Controles propostos que preservam o uso normal (não aplicados)
1. Versão fixada.
2. No bloco `env` de `~/.claude/settings.json`: `HYPERFRAMES_NO_TELEMETRY=1`, `DO_NOT_TRACK=1`, `HYPERFRAMES_SKIP_SKILLS=1`, `HYPERFRAMES_NO_AUTO_INSTALL=1`. Desfazer: remover.
3. Regra de uso: não rodar `usage` nem o beacon; `init` sempre com `--skip-skills`.
4. Autorização explícita para geração paga, login, `share`, `publish`, nuvem, `billing` e `pip install`.
5. `.hyperframes\credit-limit.json` com `{"credits": 0}` por projeto até haver orçamento aprovado.
Renderização local, preview, check, catálogo e mídia gratuita continuam funcionando em princípio; testar com projeto fictício.

## 6. Projetos com evidência de uso (nomes e datas)

| Projeto | Skill | Data |
|---|---|---|
| IMA_Proposta_Heitor_R01 (raiz, _PRODUCAO\assets, pilotos BRANDING e WEB) | design-taste-frontend | 04/12 |
| IMA_Proposta_Heitor_R01 | hyperframes | 04 e 05/12 |
| CI\BeLi Utilidades - Piloto 3D | hyperframes (com hyperframes.json) | 20/11 |
| AUREA VISTTA JK RESIDENCE, Reels (drive compartilhado) | hyperframes (7 pastas com hyperframes.json) | 30/11 |
| RAIZ_DA_QUESTAO_EP05_EP06 | media-use | 19/11 |
| Sessão de instalação em pasta de rascunho | testes hyperframes e gate --help | 17/11 |

Gate ativo: nenhum `.taste-skill` encontrado. Buscas feitas: pasta IMA_Proposta_Heitor_R01 inteira (sem node_modules); `@NEWW` até 6 níveis (concluída) e, com Documentos, Área de Trabalho, Downloads, `lp` e `OpenBot`, até 9 níveis; pastas dos projetos da tabela e rascunhos do Claude até 8 níveis. A busca de 9 níveis tinha tempo limite e o término não foi confirmado separadamente. Outros discos e pastas não foram varridos.

## 7. Cobertura e o que falta verificar

Lidos por inteiro: ver `00-Gestao\data\tres_skills.json`. `gate.mjs`, `copy-lint.mjs`, `check.mjs` e `layout-check.js` foram lidos integralmente; `consistency.mjs` (11.485 linhas) foi lido por um subagente de apoio, com ressalva de que a primeira metade foi resumida a partir de notas, e os trechos críticos foram reconferidos.

Não verificado:
- nenhum comportamento em execução (exploração da raiz, escrita de .jpg, ambiente real do gancho, taskkill);
- demais scripts e todo o JavaScript de `assets/` da design-taste-frontend;
- o pacote npm hyperframes além dos trechos citados, e versões futuras;
- boa parte dos scripts de media-use;
- se as cópias instaladas são idênticas aos commits de origem;
- conteúdo de `.env` de projetos (não lido de propósito).

Observação de privacidade: das transcrições foram extraídos só nomes de skill, comandos, pastas e datas. De `~/.hyperframes/config.json` foram vistos os nomes dos campos e dois valores lógicos; dos arquivos de login, apenas a existência.

## 8. Atualização: contenção aplicada em 05/12/2026
Aplicada com autorização do usuário. Conferido: cópias iguais aos originais; no `SKILL.md` saiu só o bloco `hooks`; no lançador mudou só a linha da versão (sintaxe verificada com `node --check`); no `settings.json` só a chave `env`. Não conferido: comportamento em sessão nova. Execução da 0.10.2 testada depois (ver `../hyperframes/HOMOLOGACAO.md`).
