---
name: ima-continuidade
description: Usar ao começar uma sessão de projeto, ao encerrar, antes de acabar o limite de uso, ou ao passar o trabalho entre Claude Code e Codex.
---

# Continuidade entre plataformas

A verdade do projeto está nos arquivos, não na conversa.

## Ao começar
1. Ler `AGENTS.md`, `docs/ESTADO.md`, `docs/PENDENCIAS.md` e as últimas entradas de `docs/DECISOES.md`.
2. Rodar `git status` e `git log --oneline -10`. Se o repositório não bate com `ESTADO.md`, dizer isso antes de mexer.
3. Abrir a página no navegador antes de editar.

## Durante
Uma plataforma e um agente por conjunto de arquivos de cada vez. Decisão tomada vai para `DECISOES.md` no momento (o quê, por quê, quem).

## Ao encerrar (ou perto do limite)
- Atualizar `ESTADO.md`: o que funciona, o que está pela metade, próximo passo concreto, como rodar, último build testado.
- `PENDENCIAS.md`: quem precisa fazer o quê e o que bloqueia.
- `EVIDENCIAS.md`: só o que foi realmente testado.
- Registrar plataforma, modelo e skills **realmente usadas**.
- Commit quando o usuário pedir; sem commit, listar os arquivos alterados em `ESTADO.md`.

## Nunca
Copiar transcrições, senhas, tokens ou cookies para o projeto; depender de memória própria da plataforma para fatos do projeto.
