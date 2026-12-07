# Pacote `codex-web` v0.1: desenvolvimento web IMÃ no Codex

Estado: **candidato**. Ferramentas e instalação testadas em ambiente isolado; **nenhuma entrega feita por um modelo no Codex ainda**. Resultados: `../../../08-Homologacao/codex-web/HOMOLOGACAO.md`.

**Começar um projeto:** `COMECE-AQUI.md`. **Quais skills e por quê:** `SKILLS-E-RESERVA.md`.

## Conteúdo
| Pasta | O que é |
|---|---|
| `skills/` | `ima-metodo-web` (principal), `ima-qa-web`, `ima-rastreamento-privacidade`, `ima-publicacao-web`, `ima-continuidade`, `ima-referencias-psd` (auxiliar). Arquivos `SKILL.modelo.md` viram `SKILL.md` só no projeto de destino |
| `ferramentas/` | auditoria da página, corte e cobertura, comparação visual, leitura de PSD |
| `modelos/` | `AGENTS.md`, `CLAUDE.md`, `.codex/`, `docs/` de continuidade, `.gitignore` |
| `instalar.py` | prepara uma pasta de projeto; simula por padrão; não sobrescreve; nada global |

## Instalar num projeto (PowerShell, dentro desta pasta)
Simular:
```powershell
python instalar.py --destino "D:\IMA_WEB
ome-do-projeto" --portar web-design-guidelines,ui-animation,emil-design-eng,frontend-design --craft-floor
```
Depois repetir com `--aplicar`. Para usar o Claude no mesmo projeto: `--plataformas codex,claude`.

## No Codex
1. Abrir a pasta do projeto e **marcá-la como confiável** (sem isso `.codex/` é ignorado).
2. Primeira mensagem: `Use $ima-continuidade e diga o estado do projeto e o próximo passo.`
3. Modelo: Sol para construir; Astra para direção e crítica difícil.
4. Conferir `/skills` e `/mcp`. Navegador: o do próprio Codex.

## Ferramentas
Usam Chrome instalado e as bibliotecas que acompanham o Codex (Playwright, pixelmatch, pngjs). `axe-core` e Lighthouse não vêm com ele: instalar no projeto, com autorização. Leitura de PSD usa `psd-tools` e Pillow do Python desta máquina.

## Skills portadas
Copiadas na hora da instalação a partir do Claude deste computador; o Hub não redistribui. Licenças vistas: `frontend-design` Apache-2.0, `ui-animation` MIT, Impeccable (craft-floor) Apache-2.0. `emil-design-eng` e `web-design-guidelines` **sem arquivo de licença na pasta**: uso interno, conferir antes de entregar a terceiros. `design-taste-frontend` fica fora do padrão (grande, com scripts, contenção aplicada em 05/12); usar como braço de comparação.

## Opcional, desligado
Chrome DevTools MCP 1.15.0 (Apache-2.0) em `modelos/.codex/config.toml`. Baixa pacote do npm: só com autorização.

## Desfazer
Apagar a pasta do projeto de teste ou os arquivos listados em `.skills-hub/hub-lock.json`. Nada fora do projeto é alterado.
