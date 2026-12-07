# Places OS: análise consultiva

Data: 05/12/2026. Fonte lida: `H:\Meu Drive\@NEWW\@AGÊNCIA DO RENZO\PLACES_OS` (somente leitura). Dados estruturados: `00-Gestao\data\places_os.json`.

O Hub apenas fornece conhecimento e recomendações. Ele não tem autoridade sobre a implementação do Places OS.

## 0. Limites desta análise

- Nada foi executado: nenhum teste, script, serviço ou adaptador do Places OS. Nada foi alterado lá.
- Não entrei em `D:\PLACES_HOMOLOG` nem no perfil `places_homolog`. Não li o banco do runtime (fica fora da pasta fonte), arquivos de chave, `.env`, o backup de configuração nem os gabaritos da Atena. O `CONFIG.local.json` foi lido com valores sensíveis mascarados.
- Resultados de teste e de homologação são os **relatados pelo próprio projeto**. Conferi código e documentos, não reproduzi.
- A leitura foi dirigida (módulos centrais e relatórios das fases 5.5 a 6.2), não integral.
- Confiança: comprovada (vista no código ou em evidência registrada), fortemente-indicada, hipotetica, nao-identificada.

## 1. Situação em poucas palavras

O Places OS deixou de ser só especificação: existe um núcleo local funcionando (Python e SQLite), agentes Claude chamados um a um pela linha de comando, uma ponte para Photoshop, Illustrator e InDesign em um usuário Windows separado e um circuito de auditoria manual com o ChatGPT.

**Está desligado para produção:** `production_enabled=false`, `adobe_isolation.agents_enabled=false`, acesso remoto desligado, Mercúrio desligado.

**A parte técnica está bem mais madura que a criativa.** Nenhuma competência criativa está homologada profissionalmente (o próprio projeto declara isso em `reports/FASE6_ONDAS_3_E_4.md` e `FASE6_FECHAMENTO.md`). A prova com material real (fase 5.6B) teve 11 invocações, 109,5 min e nenhuma entrega aprovada na linha de base registrada em `reports/FASE5_7A.md`; houve ajustes depois, também sem aprovação registrada.

## 2. Mapa do sistema

### 2.1 Agentes, funções e estado

| Agente | Função | Como roda | Estado |
|---|---|---|---|
| Atlas | Coordenação, pré-produção, ordens | Claude (Sonnet, esforço baixo) | Invocado de verdade; não produz, não despacha, não aprova |
| Apolo | Direção de arte, identidade | Claude (Opus, baixo) | Invocado em piloto fictício; piloto suspenso |
| Íris | Design e produção gráfica | Claude (Opus, baixo) | Invocado em piloto fictício e em prova com arquivos nativos reais (cópias) |
| Hermes | Pacote e recepção da auditoria | Só código, sem IA | Implementado |
| Atena | Auditoria independente | ChatGPT comum, transporte manual | Usada nos pilotos (contrato 1.0); contrato 2.0 só testado com dados fictícios |
| Orfeu | Audiovisual | previsto em Claude | Só especificação; não ativado |
| Dédalo | Web e automação | previsto em Claude | Só especificação; não ativado |
| Clio | Redação sob demanda | previsto em Claude | Standby; não ativado |

Evidências: `06_IMPLEMENTACAO/MAPA_PERFIS.json`, `03_MODELS/POLITICA_MODELOS.json`, `places_os/roteamento.py` (ativos: Atlas, Apolo, Íris, Hermes), `reports/COMPETENCIAS.json` (versão 5.4, anterior à prova 5.6B).

Automações que não são agentes: Mercúrio (leitura do ClickUp, só simulação) e adaptador OpenBot (desligado).

**Subagentes:** não encontrei. Cada agente é uma sessão `claude -p` isolada, com `Read`, `Glob`, `Grep` e ferramentas próprias via MCP. Teto de 2 sessões, contando o Atlas. Um relatório privado menciona "intervenção ao vivo via SendMessage", enquanto a documentação diz que não há injeção verificada em sessão ativa: vale o Places esclarecer essa diferença (hipotetica).

### 2.2 Supervisão e responsabilidades

1. **Operador (humano):** autoriza ordens, orçamento, envio à Atena, aprovação humana, aprendizados.
2. **Núcleo (código):** estados, dependências, travas, orçamento, portões (`places_os/engine.py`).
3. **Atena (externa):** parecer; não corrige nem aprova no lugar do humano.
4. **Implementador (sessão de desenvolvimento):** monta e confere. A fase 5.7A registra falhas dele e propõe que sua participação na produção conte como falha do sistema.

### 2.3 Ferramentas, MCPs, execução

| MCP | Quem usa | O que permite |
|---|---|---|
| `places` (`places_mcp.py`) | Atlas; futuro acesso remoto | Consultar, priorizar, criar ordens; sem shell, sem despacho, sem aprovação |
| `casa` (`casa_mcp.py`) | especialista, por ordem | Buscar conhecimento, ler skill, checkpoint, DESIGN.md, intervenções, registrar ocorrência |
| `adobe` (`tools/adobe/adobe_mcp_server.py`) | Apolo e Íris | Estado, inspeção nativa, operações prontas, script livre, trazer evidência. Desligado |
| servidores dos pilotos (`tools/pilot`, `tools/apolo`) | pilotos | Ferramentas confinadas ao material fictício |

Execução (`places_os/claude_code.py`): assinatura conferida antes de cada chamada, ambiente com lista branca de variáveis, prompt por arquivo com hash, `--setting-sources project`, `--strict-mcp-config`, sem comandos de barra, `--permission-mode dontAsk`, uma tentativa sem repetição automática, registro individual de cada invocação.

### 2.4 Adobe e isolamento

- Ponte por caixa de arquivos entre a sessão do operador e o usuário dedicado; o worker valida de novo e decide o modo (`isolado` ou `teste_nao_isolado`).
- Fase 5.5: isolamento aprovado e teste nativo com derivação nos três aplicativos. Fase 5.7B: InDesign 24/24 e Photoshop 16/16 em material fictício. Fase 6.1: operações 40/40 e isolamento revalidado (25/25, 03/12).
- Operações prontas: pré-voo, religação, exportação (impressão, digital, IDML, prévia) e pacote no InDesign; extração de PSD.
- Não coberto: Illustrator por agente, preset de impressão nomeado, religação por mapa, arquivos grandes, quatro lados da sangria, cor e perfil no PDF.
- Premiere, After Effects e Media Encoder estão instalados e não são expostos.
- Dependências operacionais: o relatório de isolamento vale 7 dias (`REPORT_MAX_AGE_S`); depois de reiniciar o Windows é preciso entrar no usuário dedicado. Em 02/12 o worker não voltou sozinho e a causa não foi investigada.

### 2.5 Skills

- 19 skills fundadoras; no registro continuam `specified_not_tested`. Homologação local só com material fictício: Photoshop, Illustrator, InDesign e FFmpeg (básica).
- 19 fundadoras ainda entram pela seleção normal mesmo sem homologação (limite declarado na fase 6.1).
- Experimentais próprias (`critica-visual-grafica`, `identidade-visual-documentada`, `auditoria-integrada`) e externas fixadas por commit e hash (Skill Creator, pdf, frontend-design, Taste, índices DESIGN.md). Externas só entram por ordem de homologação; nenhuma tem competência aprovada.
- Estados separados (disponível, selecionada, carregada, consultada, avaliada). É um bom desenho: "instalada" não vira "usada".
- 90 candidatas catalogadas em `08_SKILLS_EXTERNAS`, sem instalação em massa.

### 2.6 Base de conhecimento e recuperação: existe RAG?

**Sim, existe recuperação real, mas lexical e quase sem uso.**

- `places_os/conhecimento.py`: indexa em SQLite FTS5, divide em trechos de cerca de 900 caracteres, ordena por BM25 com peso de escopo, filtra autorização na própria consulta (universal, cliente, demanda), exclui fonte alterada, limita a 6 trechos e 6.000 caracteres e registra cada consulta.
- Não há embeddings, busca por sinônimo, busca por imagem nem reordenação por modelo.
- Conteúdo: quatro aprendizados técnicos aprovados na base universal (`reports/evidence/fase6_aprendizados.json`). Conteúdo de clientes indexado: nao-identificada (banco não inspecionado).
- Avaliação: 18 documentos técnicos, 3 consultas, 3 acertos em primeiro. Amostra pequena.
- Uso por modelo em demanda real: nenhum registrado depois da implementação.
- Em paralelo, há **simples leitura de documentos**: prompts, skills incorporadas e materiais copiados para o espaço de trabalho, lidos com `Read`. Isso não é RAG.

### 2.7 Testes e avaliações

| Tipo | Situação |
|---|---|
| Testes de software | Fechamento 6.2 relata 469 testes OK na instalação e em extração limpa na mesma máquina. Contei 439 funções `test_` no código (a diferença é compatível com herança de classes) |
| Cenários históricos | `reports/ACEITACAO.md`: 67 PASS, 1 BLOCKED, em integração simulada; documento antigo (182 testes) |
| Testes no Adobe real | Fictício e simples (2.4) |
| Avaliação comparativa (`places_os/avaliacao.py`) | Infraestrutura pronta, cega e com avaliador independente; sem executor automático e **nunca executada com modelo** |
| Homologação técnica da Atena | 3 casos preparados, não executados |
| Homologação profissional da Atena | Curadoria e gabaritos **propostos** em 04/12 (`reports/homologacao_pro`), aguardando o supervisor |
| Testes de comportamento dos agentes (v2, retomada, intervenção, roteamento) | Não verificados com invocação |

### 2.8 Permissões, qualidade, homologação e recuperação

- **Permissões:** raízes de leitura e escrita por cliente; ferramentas por agente; autorização explícita para envio externo; classificar, aprovar e incorporar aprendizado é só do operador.
- **Controle de qualidade:** verificação objetiva de entregáveis (`places_os/verificacao.py`), estado `PRODUCTION_INCOMPLETE`, teste técnico, parecer Atena com regras de quarentena, aprovação humana separada da liberação comercial. Nada disso julga estética.
- **Homologação:** níveis N0 a N3 (`docs/CRITERIOS_HOMOLOGACAO_PROFISSIONAL.md`): configuração, sintético, profissional nativo, produção.
- **Recuperação:** transações SQLite, retomada por checkpoint, liberação de trava órfã, anulação de falha de infraestrutura, reconciliação de envio, job interrompido sem reexecução no worker, atualização do worker com cópia anterior, reversão de skills, componentes externos e prompts.
- **Lacunas de recuperação:** não há repositório git na pasta; cópia do runtime é manual ("faça cópia periódica"); não encontrei ensaio de restauração.

## 3. Capacidades: separação honesta

### 3.1 Existentes (com evidência)
Núcleo persistente com orçamento e portões; execução isolada do Claude Code; gateway tipado; ponte Adobe isolada; operações e pré-voo no InDesign; verificação objetiva de entregáveis; registro por invocação; recuperação FTS5 por escopo; ciclo de aprendizado com regressão; Hermes e contrato de parecer 2.0; intake com cópias isoladas e hashes; descoberta controlada de arquivos; exportação limpa por manifesto; testes automatizados.

### 3.2 Disponíveis e não usadas
Agentes Adobe (desligados); base de conhecimento por cliente e DESIGN.md (nenhum encaminhado até a fase 6.1); infraestrutura de avaliação e Skill Creator; prompts v2 (cerca de 4 a 5 KB contra 16 a 38 KB do v1); retomada nativa de sessão; roteamento no despacho (só quando a ordem traz o campo); skills externas fixadas; Mercúrio real; OpenBot e acesso remoto; FFmpeg e aplicativos de vídeo.

### 3.3 Lacunas
Qualidade criativa homologada; rubrica fixa e prova comparativa; Illustrator, vídeo, web e redação como competência de agente; busca semântica e recuperação por referência visual; conferência automática de texto, ortografia e dados comerciais; cor, resolução, perfil e sangria completa no PDF; entregáveis estruturados criados pelo Atlas; canal de dúvida e correção ao vivo; custo por tarefa não medido pelo provedor; portabilidade em outro computador; controle de versão e backup; documentos de estado desatualizados (`README.md` e `ESTADO_DO_PROJETO.md` da raiz ainda dizem que o sistema não está implementado; `COMPETENCIAS.json` parou na 5.4).

### 3.4 Propostas futuras
Seção 7.

## 4. Funcionar tecnicamente não é ter qualidade criativa

| Agente | Técnica | Criativa |
|---|---|---|
| Atlas | Fluxo e pacote verificados em demanda sintética; invocado na 5.6B | Juízo ainda frágil: critérios de aceite cobraram pouco e a 1ª rodada passou trocando quase só o selo (causa C8, fase 5.7A) |
| Apolo | Ferramentas e configuração verificadas | Pareceres 8,2 e 8,4 com "corrigir"; não aprovada |
| Íris | PSD criado do zero (fictício) e derivação em InDesign real com cópias | Fictício: 7,4, 8,6, 9,2 aprovado interno, sem aprovação humana. Real: portfólio produzido e folder com várias rodadas e defeitos; sem aprovação |
| Atena | Regras do parecer testadas com dados fictícios | Qualidade do julgamento no contrato 2.0 não medida |
| Orfeu, Dédalo, Clio | não ativados | não avaliada |

O aprendizado APR-001 (`docs/aprendizados`) vem de peça fictícia com ilustração simples e se declara não universal.

## 5. Competências recomendadas por função

Regra: cada agente recebe o mínimo da sua função. Quem audita não recebe o método criativo de quem produziu, para não aprovar por afinidade. Material do Hub entraria como **referência (dado)**, avaliado pelos seis critérios do próprio Places (procedência, licença, segurança, compatibilidade, dependências, competência).

| Agente | Recomendar | Não dar |
|---|---|---|
| Atlas | Completude de briefing; separação de entregáveis, insumos e referências; entregáveis verificáveis; critérios mensuráveis; conferência de dados comerciais; retomada | Design, Adobe, web |
| Apolo | Inventário de identidade do KV aprovado; curadoria de referências; direção criativa com justificativa; crítica visual; DESIGN.md; direção de imagem gerada só se autorizada | Fechamento gráfico detalhado, código |
| Íris | Operações Adobe; tipografia e composição; tratamento fotográfico fiel ao produto; fechamento e pré-voo; autocrítica sobre a prova renderizada; leitura de DESIGN.md | Skills de web e frontend, estratégia comercial |
| Hermes (código) | Empacotar, hash, pré-voo, comparação de texto, pacote cego | Qualquer skill de IA |
| Atena | Rubrica calibrada com exemplos bons e ruins; método de auditoria integrada; contraste e legibilidade; separação entre erro, sugestão e pendência | Skills de produção, raciocínio do produtor |
| Orfeu (quando ativado) | Narrativa e montagem, motion, áudio, QA assistindo ao render | Adobe gráfico além do necessário |
| Dédalo (quando ativado) | Segurança, testes, acessibilidade, privacidade, frontend; endurecimento da ponte | Direção de arte |
| Clio (sob demanda) | Redação, voz de marca, revisão em português quando pedida | Revisão automática permanente |

## 6. Comparação com os casos de referência (só categorias de método)

A pasta `07-Base-de-Conhecimento\Cases` tinha apenas o esquema no momento desta leitura. Outras frentes investigam IMA, Urban Garden, Toque Leão e Flex ON. A tabela mostra o que o Places cobre; **o que cada caso fez deve vir dos relatórios** e não foi presumido aqui.

| Categoria de método | Cobertura no Places | Pergunta para os relatórios dos casos |
|---|---|---|
| Briefing íntegro e fonte de verdade | Boa (cópia mecânica, hashes) | Como as ambiguidades foram resolvidas? |
| Inventário de identidade antes de derivar | Prevista (DESIGN.md, engenharia reversa), pouco exercitada | Que itens de identidade foram decisivos? |
| Curadoria e exploração de direções | Especificada em Apolo, não aprovada | Quantas direções, com que critério de escolha? |
| Ciclo ver, criticar e refazer | Exigido na ordem; sem critério obrigatório | Quantas voltas e o que disparava nova volta? |
| Auditoria independente | Desenhada, manual, sem calibração | Quem auditou e com que rubrica? |
| Correção localizada com acertos protegidos | Boa | Houve regressão entre versões? |
| Conferência de texto e dados comerciais | Fraca | Que erros só o humano pegou? |
| Imagem, geração e assets | Playbooks sem homologação; sem ferramenta ligada | Qual origem e controle de fidelidade? |
| Audiovisual e web | Não ativados | Que verificações finais foram usadas? |
| Retomada e memória | Checkpoint implementado, retomada nativa não verificada | O que precisou persistir entre sessões? |
| Participação humana | Portões claros; tempo do operador não medido | Em que pontos o humano mudou o resultado? |

Urban Garden: a curadoria do Places (04/12) informa que o material do laboratório criativo não está disponível nas raízes autorizadas e que suas aprovações finais não foram comprovadas.

## 7. Propostas

Prioridade: P1 antes de ligar agentes Adobe; P2 antes de produção; P3 melhoria.

### PR-01 (P1) Controlar a rede da sessão dedicada antes de ligar os agentes
- **Evidência:** `provision_isolation.ps1` não cria regra de rede; `isolation_check.py` testa arquivos e processos, não saída de rede; `run_script` no worker não passa pelo filtro que bloqueia `Socket` e comandos (esse filtro existe só em `tools/pilot/pilot_tools.py`).
- **Benefício:** reduz saída indevida de material de cliente.
- **Riscos:** quebrar login ou licença Adobe; falsa segurança se for só filtro de texto.
- **Dependências:** decisão do operador, administrador do Windows.
- **Testes:** na sessão dedicada, em janela própria e fora da homologação em curso, tentar conexão a destino de teste controlado (deve falhar) e repetir o teste nativo dos três aplicativos.
- **Reversão:** remover a regra de firewall; retirar o filtro.

### PR-02 (P1) Acesso por demanda com retirada ao encerrar
- **Evidência:** `places_os/intake.py::acl_commands` só concede; não encontrei comando que retire o acesso de demanda encerrada.
- **Benefício:** uma demanda não enxerga outra.
- **Riscos:** retirar acesso de demanda ainda em uso.
- **Dependências:** definição de "demanda encerrada"; permissão do operador sobre as pastas.
- **Testes:** duas demandas sentinela; script da segunda não lê nem escreve na primeira.
- **Reversão:** reaplicar os comandos de concessão daquela demanda.

### PR-03 (P2) Ampliar o verificador de isolamento e proteger os resultados
- **Evidência:** sondagem externa padrão só em `H:\`; outras pastas de `D:` e o servidor de rede citado na fase 5.6A não aparecem; o usuário dedicado tem Modify em `caixa`, onde ficam relatório, resultados e pré-voo usados pelo portão técnico (a 5.7B reconhece que daria para forjar).
- **Benefício:** isolamento provado onde importa; portão técnico mais confiável.
- **Riscos:** mudar permissões pode parar o worker.
- **Dependências:** PR-02; lista de caminhos que devem ser negados.
- **Testes:** sondas adicionais negadas; resultado forjado recusado; regressão de `tests/test_phase54` e `55`.
- **Reversão:** `worker\_anterior` e permissões anteriores registradas.

### PR-04 (P2) Controle de versão e backup com restauração ensaiada
- **Evidência:** não há `.git`; `docs/EXECUCAO_E_RECUPERACAO.md` pede cópia manual do runtime; banco, aprendizados e conhecimento são locais.
- **Benefício:** voltar atrás com segurança; não perder aprendizados.
- **Riscos:** versionar material de cliente ou segredo por engano; git dentro do Drive pode corromper.
- **Dependências:** repositório local fora do Drive; revisão do `.gitignore` (incluir `entrada/`).
- **Testes:** restaurar em pasta temporária e rodar `verify_package` e a suíte.
- **Reversão:** apagar apenas o repositório e a rotina novos.

### PR-05 (P2) Rubrica criativa fixa e prova comparativa
- **Evidência:** fase 5.7A, seção 7; `places_os/avaliacao.py` pronto e sem execução real.
- **Benefício:** saber se o Places entrega melhor que o método direto.
- **Riscos:** consumo da assinatura; amostra pequena; viés do avaliador.
- **Dependências:** autorização, três demandas, rubrica definida antes.
- **Testes:** mesmas cópias nos dois braços, avaliação cega, métricas já propostas.
- **Reversão:** não altera o sistema; resultados ficam arquivados sem promover nada.

### PR-06 (P2) Calibrar a Atena antes de confiar nela
- **Evidência:** roteiros em `homologacao/atena/ROTEIRO.md` e `reports/homologacao_pro` (não executados).
- **Benefício:** auditoria que acha erro sem inventar correção.
- **Riscos:** envio de material de cliente (hoje não autorizado); contaminação por memória da conta.
- **Dependências:** autorização por conjunto, controle de dados da conta, gabaritos validados.
- **Testes:** critérios do próprio roteiro, com e sem a skill, três casos por braço.
- **Reversão:** manter a skill experimental; revogar autorização (não recolhe o já enviado).
- **Cuidado:** o Hub não deve ler nem redistribuir gabaritos.

### PR-07 (P2) Transferência de identidade verificável
- **Evidência:** causas C8 e C10 da fase 5.7A; DESIGN.md validado só com dados fictícios; nenhum encaminhado.
- **Benefício:** impede derivação superficial.
- **Riscos:** engessar a criação; inventário errado virar regra.
- **Dependências:** peça-matriz aprovada por humano; inspeção nativa.
- **Testes:** a entrega que troca só um elemento deve reprovar; comparação com e sem o inventário.
- **Reversão:** revogar o documento na base (`estado revogado`).

### PR-08 (P3) Conferência determinística de texto e dados comerciais
- **Evidência:** `verificacao.py` não compara redação com o texto do arquivo; divergências comerciais e de acentuação aparecem nos registros da 5.6B e na curadoria.
- **Benefício:** menos erro caro chegando ao operador.
- **Riscos:** falso alarme com quebras e variações legítimas.
- **Dependências:** redação aprovada estruturada; texto extraído por inspeção nativa.
- **Testes:** defeitos plantados em material fictício, todos detectados.
- **Reversão:** desligar a checagem ou rebaixá-la a aviso.

### PR-09 (P3) Entregar conhecimento do Hub como pacote avaliável e medir a recuperação
- **Evidência:** base com quatro itens; avaliação com três consultas.
- **Benefício:** reaproveitar métodos dos casos sem carregar tudo em todos.
- **Riscos:** vazar identidade ou dado de cliente para o escopo universal; instrução indevida dentro de trecho.
- **Dependências:** relatórios dos casos; aprovação do operador; filtro de nomes (que é só textual).
- **Testes:** conjunto maior de consultas com resposta esperada; testes negativos entre clientes. Só avaliar busca semântica se a lexical falhar nesse conjunto.
- **Reversão:** revogar os documentos indexados.

### PR-10 (P3) Atualizar a fonte única de estado
- **Evidência:** item 3.3.
- **Benefício:** retomada sem erro.
- **Riscos:** baixos; exige regenerar manifesto.
- **Dependências:** quem implementa o Places.
- **Testes:** `verify_package`; leitura de retomada por alguém sem contexto.
- **Reversão:** versão anterior dos documentos.

## 8. Riscos de segurança

**Não identifiquei exposição ativa que exija ação imediata**, porque os agentes Adobe, a produção e o acesso remoto estão desligados. Há riscos latentes que valem antes de ligá-los. Nenhuma contenção foi aplicada.

| ID | Severidade | Exploração exige | Impacto | Contenção reversível proposta |
|---|---|---|---|---|
| RS-01 Saída de rede por script livre | Média-alta, latente (fortemente-indicada; não testada) | `agents_enabled=true` ou job de script livre; erro do modelo ou instrução escondida em arquivo do cliente; rede liberada no usuário dedicado | Envio externo de cópias de demandas; no InDesign, um script pode chamar outras linguagens com os direitos do usuário | Manter `agents_enabled=false` até PR-01 |
| RS-02 Acesso acumulado entre demandas e clientes | Média (código comprovado; permissões atuais não inspecionadas) | Duas demandas com acesso concedido e script livre | Uma demanda lê ou altera arquivos de trabalho de outra | Conferir permissões com o operador; retirar as de demandas encerradas |
| RS-03 Alcance não testado: outras pastas de `D:` e rede interna | Média (hipotetica) | Permissões padrão amplas ou compartilhamento aberto | Leitura de material fora do escopo | Rodar sondas adicionais antes de liberar |
| RS-04 Caixa gravável pelo usuário dedicado | Média, latente (comprovada no código) | Script adversário na sessão dedicada | Resultado ou pré-voo forjado passa no portão técnico | Conferência humana dos entregáveis; tratar pré-voo como indício |
| RS-05 Sem versão e backup automático | Média, operacional (comprovada) | Falha de disco, sincronização ou erro humano | Perda de histórico, fila e aprendizados | Cópia manual datada do runtime e do projeto |
| RS-06 Material de cliente e relatórios privados dentro da pasta no Drive | A confirmar (compartilhamento não verificado) | Pasta compartilhada além do necessário | Exposição de dado comercial; gabaritos também viajam na distribuição | Operador revisar quem tem acesso |

Pontos positivos: originais somente leitura com hash, worker somente leitura para o usuário dedicado, chave remota gravada na configuração apenas como hash e arquivo de chave no runtime, exportação com varredura de dados privados.

## 9. Próximos passos sugeridos (decisão de quem implementa o Places)

1. Concluir a homologação em curso sem interferência.
2. Antes de ligar agentes: PR-01 e PR-02; depois PR-03 e PR-04.
3. Medir qualidade: PR-05 e PR-06.
4. Receber os relatórios dos casos e transformar em pacotes por função (PR-09), sem distribuir tudo a todos.
