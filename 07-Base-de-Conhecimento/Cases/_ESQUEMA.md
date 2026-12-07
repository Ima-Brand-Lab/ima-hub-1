# Esquema dos registros de case (v1)
Cada case tem `Cases/<id>.md` (leitura humana, português simples) e `00-Gestao/data/cases/<id>.json`.

## JSON do case
{"id","nome","prioridade","situacao_da_investigacao","objetivo","entregaveis":[],"configuracao_disponivel":[],
"competencias":[{"nome","tipo","confianca","evidencia"}],"ferramentas":[{"nome","versao","confianca","evidencia"}],
"agentes":{"descricao","confianca","evidencia"},"modelos":[],"metodologia":"","sequencia":[],"interacoes_humanas":[],
"revisoes":[],"fatores_sucesso":[{"fator","confianca","evidencia"}],"problemas":[],"correcoes":[],"resultados":"",
"aprendizados":[],"reutilizaveis":[],"limitacoes_reproducao":[],"evidencias":[],"lacunas":[],"confidencial":true}

`confianca`: comprovada | fortemente-indicada | hipotetica | nao-identificada.
Estar instalada não prova uso; uso não prova causa do resultado.

## Tecnologias (00-Gestao/data/tecnologias_*.json: lista)
{"id","nome","categoria","definicao","finalidade","origem_descoberta","projeto_origem","referencias":[],"versao",
"dependencias":[],"estado","evidencias":[],"aplicacoes":[],"projetos_beneficiados":[],"compatibilidade","riscos",
"restricoes","custos","proximas_acoes","places_os","portabilidade","escopo","procedencia","avaliacao_seguranca"}
`estado` (um): descoberta | documentada | em-investigacao | disponivel | instalada | utilizada-com-evidencias |
testada | funcionalmente-homologada | aprovada-para-distribuicao | em-revisao | arquivada.
`avaliacao_seguranca` (independente do estado): nao-avaliada | leitura-por-amostragem | leitura-integral | risco-identificado.
Camadas para `categoria`: 1-conhecimento | 2-competencias | 3-agentes | 4-integracao | 5-producao | 6-qualidade | 7-persistencia.
