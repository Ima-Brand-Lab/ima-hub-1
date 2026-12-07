# Backlog tecnológico

Gerado de `00-Gestao/data/backlog.json` (editar lá). Estar aqui **não** autoriza instalar.

## P1 (8)
| Item | Impacto | Maturidade | Próximo passo | Precisa de autorização |
|---|---|---|---|---|
| Conter o gancho automático da design-taste-frontend | segurança | aplicada em 05/12 | conferir em sessão nova e testar com projeto fictício | concedida |
| Fixar a versão do HyperFrames e proibir 'usage' e gasto sem pedido | segurança e custo | aplicada e testada em 05/12 | primeiro uso real baixa dependências; observar | concedida |
| Preservar memórias e transcrições dos cases fora de pasta compartilhada | preservação das evidências | cópia local feita e restauração de arquivos ensaiada em 05/12 | rotina semanal; decidir criptografia e cópia fora do computador | concedida |
| Cópia local dos plugins e skills da conta (as versões podem mudar) | reprodutibilidade | cópia local feita em 05/12 | testar carregamento a partir da cópia no ensaio de migração | sim (licenças incertas) |
| Places OS: controlar saída de rede e acesso por demanda antes de ligar agentes Adobe | segurança do Places OS | proposta PR-01 e PR-02 | entregar ao projeto Places OS | decisão do Places OS |
| Site da Ímã: fontes licenciadas no build, formulário real com timeout, hospedagem e textos legais | bloqueia publicação | achados confirmados | decidir licença e hospedagem (relatório web-performance, seção 9) | sim (projeto Ímã e decisões comerciais) |
| Cópia de preservação fora deste computador, criptografada | recuperação em furto ou defeito | não existe | escolher disco externo ou pacote criptografado | sim |
| Auditoria de eficiência e consumo do Hub | condição para retomar T3 e T4 | não iniciada | definir escopo com o usuário | a definir |

## P2 (13)
| Item | Impacto | Maturidade | Próximo passo | Precisa de autorização |
|---|---|---|---|---|
| Rodar a suíte E1 (sites): frontend-design x Taste sem gancho x Impeccable | qualidade criativa | plano | escrever briefing fictício e rubrica | sim (consumo de tokens) |
| Suíte E9: ganho real de subagentes | custo e qualidade | plano | definir tarefa fixa | sim (consumo de tokens) |
| Rubrica criativa comum, avaliada às cegas por pessoa | qualidade; falta também no Places OS | critérios esboçados | validar a rubrica com o usuário | não |
| RAG de verdade para o patrimônio (começar por busca lexical sobre registros e playbooks) | recuperação de conhecimento | não implementado no Hub; Places OS tem busca lexical | protótipo local sem dados de cliente | não para protótipo |
| Pilotar humanizer, unslop e diagram-design em sessão isolada | texto, desenho visual e diagramas | quarentena, leitura estática | ambiente descartável e suíte comparativa | não instalar globalmente sem pedido |
| Remotion: decidir homologação e confirmar licença para a agência | vídeo em código | testado em ambiente isolado | ler termos oficiais | decisão do usuário |
| Backup e controle de versão para scripts valiosos dos cases | evitar perda (já houve sobrescrita no Urban Garden) | lacuna | propor por projeto | sim (projetos ativos) |
| VoiceStudio: testar voz em português com modelo de licença comercial | produção de voz e custo | avaliado por leitura (08-Homologacao/voicestudio) | teste isolado com VoxCPM2 e voz autorizada | sim (instalar e baixar modelo) |
| Web performance: aplicar ao site da Ímã as 3 correções aprovadas no piloto (H4) | qualidade técnica vendável | testadas em cópia | ponto de recuperação, aplicar, testes, aceite visual | sim (altera o site) |
| Superpowers: piloto comparativo T0, T3 e T4 (suíte E11) | qualidade e retrabalho em desenvolvimento, contra custo em tokens | T0 aprovado no CLI; T3 e T4 suspensos | retomar só depois da auditoria de eficiência e consumo do Hub | sim (religar em pasta de teste e tokens) |
| Níveis de execução N0 a N3 (playbook 12 candidato) | evita fluxo pesado em tarefa simples | proposta de metodologia transversal; não implementada | validar com o usuário; depois linha no índice global | sim para alterar o índice fora do Hub |
| Reprodução do HyperFrames 0.10.2 com npm ci --offline e lançador local | repetibilidade | arquivos preservados; não ensaiado | ensaiar em pasta isolada | sim (instalação) |
| Pacote portátil sanitizado do método próprio | portabilidade | só simulado: 29 prontos, 81 a limpar | generalizar cases e caminhos antes de gerar | sim |

## P3 (5)
| Item | Impacto | Maturidade | Próximo passo | Precisa de autorização |
|---|---|---|---|---|
| Avaliar Skill Creator e book-to-skill para estruturar playbooks maduros | formalização | disponível / quarentena | só depois de um playbook validado | não instalar sem pedido |
| Ensaiar a migração em outro perfil ou computador | portabilidade | documentada | executar MIGRATION-PLAN em ambiente de teste | sim |
| Inventariar servidor Z:, Branding Lab em outras origens e conversas do ChatGPT/claude.ai | lacunas de evidência | inacessível hoje | aguardar acesso ou exportação | exportações dependem do usuário |
| Medição de usuários reais (web-vitals) nos sites publicados | Core Web Vitals reais | documentado | depende de publicação, endpoint e privacidade | sim |
| Agent Browser: comparativo E12 de navegação e regressão | regressão visual e funcional repetível | documentado; não instalado | página fictícia com defeitos; instalar em pasta isolada junto com Playwright | sim (download e instalação) |
