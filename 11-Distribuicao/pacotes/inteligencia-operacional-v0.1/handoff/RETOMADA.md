# Procedimento de retomada (qualquer agente/plataforma)

Prompt de abertura para a sessão nova (cole, trocando o caminho):

> Retome a demanda lendo SOMENTE, nesta ordem: `AGENTS.md` (ou `CLAUDE.md`), o handoff mais recente em `docs/handoff/`, `docs/PENDENCIAS.md`. Rode `python handoff_check.py retomar <handoff> --projeto .`. Diga em 5 linhas: objetivo, estado, divergências encontradas, próxima ação, o que não vai fazer. Aguarde meu "ok" se houver divergência ou condição de interrupção. Não leia outros arquivos até precisar; não carregue skills além das listadas no handoff.

Passos do receptor:
1. Ler handoff; ignorar tudo que não esteja nele ou nos arquivos apontados.
2. `retomar`: hashes e Git conferem? Se não, relatar a divergência primeiro.
3. Confirmar dono de escrita. Se outro agente escreve, trabalhar em branch/worktree próprio.
4. Executar só a "próxima ação exata". Ao terminar uma etapa, emitir handoff novo (v+1).
5. Teste de aceitação da retomada: o receptor declara estado e próximo passo corretos sem ver a conversa original.

Troca de plataforma: instalar só as skills listadas em "Necessário para retomar", via adaptador (`migration-kit-canonico-v0.1/adapters/`). Hooks, memória automática, conectores e login não atravessam; ver `CONTINUIDADE.md`.
