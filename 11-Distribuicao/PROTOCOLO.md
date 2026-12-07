# Protocolo Hub ⇄ Projetos (proposta; nenhum projeto foi alterado)

## 1. Consultar
`python "<HUB>\00-Gestao\tools\hub.py" buscar <termo> [--homologadas]` · `ficha <nome>`

## 2. Solicitar
O projeto cria `<projeto>/.skills-hub/PEDIDO.md`: competência, finalidade, projeto, prazo, restrições de confidencialidade.

## 3. Compatibilidade
`hub.py compat "<projeto>"` antes de instalar. Conflito de nome bloqueia a instalação global.

## 4. Fixar versão
`<projeto>/.skills-hub/hub-lock.json`:
```json
{"hub": "skills-hub/1", "skills": {"nome-da-skill": {"tree_hash": "…", "origem": "…", "instalada_em": "AAAA-MM-DD", "escopo": "projeto"}}}
```
Conferência: `hub.py verificar <projeto>\.skills-hub\hub-lock.json` (código de saída 1 se divergir).

## 5. Submeter competência nova
Pasta `<HUB>\08-Homologacao\_submissoes\<AAAA-MM-DD>-<projeto>-<nome>\` com `FICHA.md` (autor, finalidade, dependências, licença, dados usados) e a skill empacotada em ZIP. Sem dados de cliente nem segredos.

## 6. Derivações e melhorias
Nome prefixado + em `FICHA.md`: `derivada_de`, `tree_hash` de origem, o que mudou e por quê. O Hub nunca sobrescreve a mãe.

## 7. Atualizar e reverter
Atualização é pedido explícito do projeto; o lock só muda após teste. Reversão: restaurar a versão do lock anterior (ver `ROLLBACK-PLAN.md`).

## 8. Memória
Nada depende de conversa: o projeto guarda `.skills-hub/`; o Hub guarda registro, lock, histórico e HANDOFF.

## Trecho sugerido para o CLAUDE.md de um projeto (aplicar só com autorização)
> Competências: consulte o Claude Skills Hub (`hub.py buscar`) antes de criar skill nova; use as versões de `.skills-hub/hub-lock.json`; submeta o que for reutilizável.
