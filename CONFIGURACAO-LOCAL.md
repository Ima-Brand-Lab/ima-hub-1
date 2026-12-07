# Configuração local (preencha uma vez neste computador)

Os documentos do Hub usam dois marcadores. Defina-os aqui, para você e para qualquer agente que abrir esta pasta.

| Marcador | O que é | Seu valor neste computador |
|---|---|---|
| `<HUB>` | pasta onde este repositório está | (preencha) |
| `<DEMANDAS>` | pasta onde ficam os trabalhos, uma subpasta por demanda | padrão sugerido: `%USERPROFILE%\Documents\Demandas` |

Regras:
- Trabalho e entregas ficam em `<DEMANDAS>\<AAAA-MM-DD>_<cliente>_<demanda>`, **nunca dentro do Hub**.
- Faça cópia de segurança de `<DEMANDAS>` por conta própria (disco externo, nuvem etc.): como é pasta local, não há sincronização automática.
- Se o cliente mandar guardar em outro lugar, vale o que o cliente disse.

## Linha sugerida para o seu `CLAUDE.md` global (aplicar só com a sua autorização)
> Demanda de site, landing page, campanha, marca ou qualquer job de design, vídeo ou apresentação: antes de produzir, leia `<HUB>\GUIA-START-DE-DEMANDA.md` (somente leitura; entrega em `<DEMANDAS>`, nunca dentro do Hub). Se o caminho não existir neste computador, diga e siga sem inventar o método.

Troque `<HUB>` pelo caminho real. Para o Codex, a mesma linha vai em `~/.codex/AGENTS.md`.
