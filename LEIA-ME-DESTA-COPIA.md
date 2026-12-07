# Leia-me desta cópia (Claude Skills Hub, versão portátil)

Esta é uma **cópia** do Claude Skills Hub de Renzo, feita em 07/12/2026 a partir da branch de trabalho dele, com **histórico novo** (um único commit inicial). O repositório original continua com o dono e não foi alterado.

## O que mudou em relação ao original
- **Nada aponta para o Google Drive do autor.** Os caminhos do Hub e da pasta de demandas viraram marcadores: `<HUB>` (onde esta pasta está no seu computador) e `<DEMANDAS>` (onde você guarda o trabalho, veja `CONFIGURACAO-LOCAL.md`). O trabalho vai para o disco local, não para um Drive.
- `CLAUDE.md` e `AGENTS.md`: regra de salvar em pasta local; sem a autorização de push/merge do autor.
- `00-Gestao/tools/scan_config.json`: restam só as raízes de varredura comuns (usuário, `D:\`); as pastas de Drive do autor saíram.
- `00-Gestao/tools/build.py`: o caminho do Places OS do autor é opcional (variável `PLACES_OS_HOMOLOG_JSON`).
- O nome de usuário do Windows do autor foi trocado por `USUARIO` nos registros.

## O que continua sendo do autor (histórico, não funciona no seu computador)
- Caminhos como `I:\Drives compartilhados\...`, `H:\Meu Drive\@NEWW\...` e `D:\HUB_*` que aparecem em **Cases, registros e relatórios** descrevem o ambiente dele. Servem como evidência, não como instrução.
- `PAINEL.html`, `SKILLS-REGISTRY.json`, `skills.lock.json` e `00-Gestao/data/` são o **retrato do computador do autor**. Para ter o seu, rode as etapas de "Atualizar o catálogo" do `CLAUDE.md` no seu computador.
- Cases e handoffs citam clientes e projetos dele. Uso interno entre sócios; não repassar.

## Como usar
1. Clone ou baixe esta pasta para onde quiser (essa pasta é o `<HUB>`).
2. Leia `CONFIGURACAO-LOCAL.md` e defina sua pasta de demandas.
3. Aponte o seu Claude Code (e o Codex, se usar) para ler `<HUB>\GUIA-START-DE-DEMANDA.md` antes de cada demanda. Modelo de linha para o seu `CLAUDE.md` global está em `CONFIGURACAO-LOCAL.md`.
4. Nada é instalado globalmente por esta cópia. Instalar skills ou pacotes segue as regras de `CLAUDE.md` e `SECURITY-POLICY.md`.

## Receber atualizações e guardar as suas mudanças
- Este repositório é somente leitura para você: `git pull` traz as novidades do autor; `git push` será recusado.
- Para editar e guardar mudanças suas, crie **seu próprio repositório** (privado) e troque o endereço:
  ```
  git remote rename origin upstream
  git remote add origin <endereço do seu repositório>
  ```
  Depois `git pull upstream main` traz as atualizações do autor e você resolve conflitos com as suas mudanças.
