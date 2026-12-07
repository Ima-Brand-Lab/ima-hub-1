# Dez repositórios externos diante do Golden Baseline

Todos seguem em quarentena; nada foi instalado nesta etapa. Commits, licenças e riscos vêm da auditoria estática da primeira entrega (por amostragem nos grandes), detalhada no painel e em `00-Gestao/data/repos_audit.json`. As origens foram conferidas na API do GitHub naquela ocasião (nenhum é fork) e **não** foram reconsultadas agora.

| Repositório | Versão fixada | Licença | Contra o que já existe | Ganho possível | Conflito / risco | Recomendação |
|---|---|---|---|---|---|---|
| heydamir/unslop | 8091f22a | CC BY 4.0 (exige crédito) | sobrepõe em parte Taste, Impeccable, frontend-design | limpeza de texto e de visual "de IA" em redesenho | não empilhar com humanizer | pilotar (suíte E1/E4) |
| nextlevelbuilder/ui-ux-pro-max-skill | v2.15.0 · 81926e82 | mista | já há `ui-ux-pro-max` e `banner-design` instaladas | base de consulta mais nova | pacote com geradores que carregam `.env` | parcial; comparar antes de atualizar |
| cathrynlavery/diagram-design | 8a6398c9 | MIT, ícones de terceiros | complementa hand-drawn-diagrams, d3, dataviz | diagramas editoriais | gatilho amplo | pilotar |
| blader/humanizer | v4.0.0 · a32f2440 | MIT | concorre com unslop e skills de redação | revisão de texto | escolher uma principal | pilotar |
| mvanhorn/last30days-skill | v4.9.0 · f9dadcaf | MIT | sem equivalente | pesquisa recente | gancho que lê a transcrição; risco alto | manter em quarentena |
| D4Vinci/Scrapling | v0.5.2 · 6c61f60f | BSD-3 | sem equivalente | coleta de páginas | coleta com contorno de bloqueios; risco alto | manter em quarentena |
| virgiliojr94/book-to-skill | v2.1.0 · 7675fe1c | MIT (não cobre o livro) | complementa skill-creator | estruturar playbooks em skills | instalações e conteúdo protegido | parcial, modo local, depois dos playbooks validados |
| DietrichGebert/ponytail | v5.3.3 · ebd8654c | MIT | sobrepõe revisão de código | código mais enxuto | ganchos em toda sessão e registro local ligado | parcial: só as skills |
| JuliusBrussee/caveman | v5.1.0 · 41d4d9af | Apache-2.0 + marca | só muda estilo de resposta | menos tokens; **risco de perder qualidade** | CLI com telemetria ligada por padrão; ganchos | parcial: só o texto; não usar em criação |
| obra/superpowers | v7.0.2 · 22f0b463 | MIT | estava ativo; **desligado hoje** por padrão | disciplina de engenharia | trava fluxos criativos rápidos; telemetria no recurso visual | manter desligado; religar por projeto de código |

Uso nos cases: dos dez, só o `superpowers` aparece nas evidências (Ímã). Os outros nove são **propostos**, não utilizados.
Skill Creator: disponível na conta, sem uso comprovado nos cases.
