# Handoff

## Campanha e porta única (07/12)
Pedido de campanha, site ou landing: ler `GUIA-START-DE-DEMANDA.md` (o `CLAUDE.md` global já aponta para ele). Campanha: `07-Base-de-Conhecimento/Playbooks/CAMPANHA-DO-ZERO.md`, candidato sem teste. Pendente: rodar uma campanha real por ele, definir o segundo modelo de auditoria e medir as skills de planejamento.

## Marca: Método Ímã v1.0 (07/12) — leia antes de qualquer pedido de marca
Porta única: `07-Base-de-Conhecimento/Marca/00_COMECE-AQUI.md`. Modelos em `Marca/modelos/`, referências por segmento em `Marca/referencias/INDICE.md`. Origem e diagnóstico: `Auditoria-IMA-2026-12-07/RELATORIO-METODO-IMA.md`. Pendente: teste cego (advocacia) e dois testes no Codex; depois, ajustar as fichas com o resultado.

## Wan 2.2 (06/12) — investigação pronta, aguardando autorização
Ler `08-Homologacao/wan22/RELATORIO.md` e `PILOTOS.md`. Pacote em staging: `11-Distribuicao/pacotes/wan22-v0.1-staging`. Bloqueio: autorizar ComfyUI+venv em D: e download do 5B (~15 GB) para rodar pilotos. Nada instalado.

## Entrega de marca (06/12) — leia antes de qualquer pedido de marca
O teste ruTHOR saiu abaixo do padrão. O padrão real (Toca do Leão, Ímã, Sayfold, Crossread, Knurl, Flex ON) agora está em `07-Base-de-Conhecimento/Playbooks/ENTREGA-DE-MARCA.md`, com checklist ao lado. Pendência: refazer a ruTHOR seguindo o padrão (Gate A com 3 territórios).

## Casas MH NO AR (06/12) — leia primeiro
Site publicado em https://entrega-casas-mh.vercel.app (sem domínio, `noindex`). Leads gravando na planilha (aba GOOGLE ADS), painel `/admin` funcionando com Upstash. Detalhes, pendências e aprendizados: `07-Base-de-Conhecimento/Multiplataforma/CASAS-MH-NO-AR-2026-12-06.md`. Próximo: IDs do Enivan, domínio, liberar indexação. Regra nova: o trabalho de construção fica no Claude Code; o Codex só recebe tarefas curtas.

## Prioridade atual (05/12): Codex + Casas MH
Ler `07-Base-de-Conhecimento/Multiplataforma/ENTREGA-01-CODEX-WEB.md`. O núcleo é o Método IMÃ; PSD é auxiliar. Pacote: `11-Distribuicao/pacotes/codex-web-v0.1`. Testes: `08-Homologacao/codex-web/HOMOLOGACAO.md` (ambiente `D:\HUB_HOMOLOG_CODEX`). Etapa do Hub encerrada: o piloto roda direto no Codex (`Multiplataforma/CASAS-MH-ABERTURA.md`). No Hub, aguardar o retorno em `07-Base-de-Conhecimento/Submissoes/` e então revisar o pacote e retomar a missão global.

## Onde paramos
Direcionamento V4 executado em 05/12/2026. Relatório consolidado: `RELATORIO-V4.md`. Decisões pendentes: `DECISIONS.md`. Nada além do Hub foi alterado nessa rodada.

## Candidato aberto
VoiceStudio avaliado por leitura (`08-Homologacao/voicestudio/AVALIACAO.md`). Teste instalado e rodado (`08-Homologacao/voicestudio/teste/RESULTADO.md`). Próximo: notas do usuário em `ouvir.html` e gravação de referência para a clonagem.

## Frente nova: web performance
Auditoria (`08-Homologacao/web-performance/RELATORIO.md`) e piloto em cópia (`PILOTO.md`, mesma pasta) concluídos. Site da Ímã intocado. Cópia, correções e roteiros em `D:\HUB_PILOTO_WEBPERF` (confidencial). Próximo: decisões 7 a 9 de `DECISIONS.md`.

## Frente nova: Superpowers
Diagnóstico em `08-Homologacao/superpowers/AVALIACAO.md`; T0 aprovado no CLI (`T0-RESULTADO.md`). T3 e T4 suspensos até a auditoria de eficiência e consumo do Hub. N0 a N3 são só proposta.

## Retomar
1. Ler `CLAUDE.md`, `RELATORIO-V4.md`, `DECISIONS.md`.
2. Atualizar dados: `scan.py` → `usage_mcp.py` → `baseline.py` → `registries.py` → `build.py` → `report.py` (em `00-Gestao/tools`).
3. Painel é gerado: editar `00-Gestao/painel/template.html`, nunca `PAINEL.html`. Registros mestre: editar em `00-Gestao/data/`.

## Auditoria de inteligência operacional (05/12)
**Em espera:** não iniciar a extração do Método IMÃ antes da auditoria do ChatGPT; instalações, desativações, configurações e homologações caras suspensas (ver DECISIONS.md).
`RELATORIO-AUDITORIA-INTELIGENCIA.md` (só investigação e plano). Próximo: decisões do §12 desse relatório. Nada implementado.

## Frente: preservação e HyperFrames
Cópia local válida `20261205-033519` e as seguintes em `D:\HUB_PRESERVACAO` (não usar a `20261205-031831`). Rotina e limites: `MIGRATION-PLAN.md`. HyperFrames em homologação parcial. Próximo: decisões 13 a 17 de `DECISIONS.md`.

## Primeiro a fazer
Contenção das três skills aplicada em 05/12 (cópias em `08-Homologacao/investigacao-3-skills/antes-20261205-024422`). Falta: reiniciar sessões abertas e, em sessão nova, usar `design-taste-frontend` e confirmar que o fim da resposta não roda `gate.mjs`. HyperFrames 0.10.2 testado com vídeo fictício (ok); o primeiro uso pelo lançador baixa pacotes do npm.

## Cuidados
- Não tocar em `PLACES_OS`, `D:\PLACES_HOMOLOG` nem no perfil `places_homolog`.
- Flex ON é projeto ativo.
- `report.py` sobrescreve `INVENTORY-REPORT.md`.
- `10-Arquivo/baseline` e backups são referência: não editar.

## 06/12 — Inteligência operacional (staging, não promovido)
Branch local `staging/inteligencia-operacional`. Ler `08-Homologacao/inteligencia-operacional/RELATORIO-FINAL.md`. Pendente: decisão do Renzo, pilotos A–F, docs do Codex, skill do vídeo A.
