# Plano de homologação e distribuição

Nenhuma etapa a partir da 2 é executada sem autorização. Situação em 05/12: etapas 2, 3 e 5 feitas; 4 feita em parte (lote 1); próximas decisões em `DECISIONS.md`.

| Etapa | Ação | Muda algo fora do Hub? |
|---|---|---|
| 1 | Revisar relatório e painel; confirmar fontes canônicas e projetos | não |
| 2 | Backup das instalações globais (`backup.py --executar`) | não (só cria ZIP no Hub) |
| 3 | Decidir sobre `superpowers` já ativo (manter, restringir por projeto, desligar telemetria) | sim |
| 4 | Homologar competências próprias em uso (evidência em `08-Homologacao`) | não |
| 5 | Resolver divergências: para cada skill com mais de uma versão, escolher canônica e registrar derivações | não |
| 6 | Pilotar candidatas de baixo risco em sessão isolada: humanizer, diagram-design, unslop | não (ambiente descartável) |
| 7 | Parciais, só o texto/skill local: ui-ux-pro-max (comparar com a instalada), ponytail (skills), caveman (skill), book-to-skill (modo local), superpowers (versão fixada) | sim, se instalar |
| 8 | Manter em quarentena: last30days-skill, Scrapling (e runtime do caveman) | não |
| 9 | Empacotar plugins `hub-*` em `11-Distribuicao` e instalar por marketplace local | sim |
| 10 | Enxugar o global: usar `skillOverrides` antes de qualquer remoção | sim |

## Roteiro de homologação (por competência)
1. Abrir ficha (`hub.py ficha`). 2. Checar critérios de `SECURITY-POLICY.md`. 3. Extrair do ZIP em pasta temporária fora do Hub. 4. Testar com material fictício. 5. Registrar evidência, limites e versão em `08-Homologacao/<nome>/HOMOLOGACAO.md`. 6. Aprovação. 7. Publicar e atualizar o lock.

As homologações já existentes do Places OS (`02_SKILLS/HOMOLOGACAO.json`, evidência local fictícia) são respeitadas e apenas referenciadas.
