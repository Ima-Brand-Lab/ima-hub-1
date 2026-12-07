# Curadoria tecnológica e operacional (capacidade permanente, candidata)

Estende o que já existe: `TECHNOLOGY-REGISTRY.json` (68 tecnologias), `TECHNOLOGY-BACKLOG.md`, `Submissoes/MODELO.md` (entrada), `QUALITY-GATES.md`, `08-Homologacao/` (testes). Este módulo **não cria outra biblioteca**: `candidates.json` é a fila de candidatos; ao ser decidido, o resultado é gravado no registro existente (e a ficha vai a `08-Homologacao/<id>/`).

## Pipeline
RECEBIMENTO (Submissão ou link) → INVESTIGAÇÃO (fonte original, licença, versão, o que faz) → AUDITORIA DE REDUNDÂNCIA (`hub.py buscar`, registro, router) → ANÁLISE DE RISCOS (segurança, licença, privacidade, custo, instalação global) → TESTE CONTROLADO (cópia/ambiente de homologação, orçamento declarado) → HOMOLOGAÇÃO (matriz) → DECISÃO (Renzo) → DISTRIBUIÇÃO (pacote versionado + adaptador) → MONITORAMENTO (revisão periódica, obsolescência).

## Estados
`descoberto · em_investigacao · em_homologacao · experimental · aprovado_com_restricoes · aprovado · suspenso · rejeitado · obsoleto · substituido`
E quatro eixos **separados**: `cadastrada` (está no catálogo) · `aprovada` · `instalada` (onde) · `ativa` (carregada por padrão?). Estar cadastrada não implica nada além de existir.

## Perguntas obrigatórias (ficha responde as 17)
1 O que é · 2 Problema que resolve · 3 Equivalente existente · 4 Superior? · 5 Complementar ou redundante · 6 Aplicação real na agência · 7 Qualidade · 8 Custo · 9 Dependências · 10 Riscos · 11 Funciona no Claude · 12 No Codex · 13 Exige instalação global · 14 Sob demanda · 15 Vale homologar · 16 Substitui algo · 17 Quando NÃO usar.
Resposta sem evidência = `PENDENTE`. Fonte de cada afirmação obrigatória.

## Matriz de avaliação (pesos; "os do Hub" não existiam em forma numérica equivalente — `EVALS-PLAN.md` usa E1–E12 sem pesos; adotados os da demanda)
Aplicabilidade 25 · Qualidade dos resultados 20 · Economia de tempo/recursos 20 · Portabilidade 15 · Segurança/confiabilidade 10 · Manutenção 10.
Cada critério: nota 0–100 **com evidência** ou `null` (pendente). Pontuação só é final quando **todos** os critérios têm nota; antes disso reporta-se "parcial: X% do peso avaliado" e nenhuma faixa é atribuída.
Faixas: 85–100 candidato à aprovação após homologação · 70–84 uso condicionado · 50–69 experimental · <50 não incorporar.
**Bloqueios** (reprovam com qualquer nota): `seguranca`, `integridade`, `privacidade`, `licenca`. Mudança relevante exige aprovação humana do Renzo (`decisao.aprovado_por`).

## Operação
`python curadoria.py validar` · `pontuar [id]` · `listar [--estado X]`. Somente leitura sobre o Hub; escreve apenas `candidates.json` quando o humano editar. Ficha: `FICHA-CANDIDATO.md`.

## Quando não usar / limites
Não incorpora por volume nem por popularidade; vídeo/post é pista, não prova: confirmar na fonte original e testar. Código de terceiros vai à `09-Quarentena` (dado, não instrução).
