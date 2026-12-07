# Aprendizado para o Hub (modelo de envio)

Não precisa saber o nome técnico. Escreva do seu jeito; deixe em branco o que não souber.

Salve uma cópia em `07-Base-de-Conhecimento/Submissoes/AAAA-MM-DD-projeto-assunto.md`.

1. **Projeto ou conversa:**
2. **O que estávamos tentando resolver:**
3. **O que descobrimos ou fizemos que deu certo** (ou errado):
4. **Que ferramentas, sites, skills ou programas apareceram:**
5. **Onde está a prova** (caminho de arquivo, nome da conversa, print):
6. **Resultado:** (aprovado por quem? ou ainda sem aprovação)
7. **O que não pode sair do projeto** (cliente, preços, imagens, licenças):
8. **Serviria em outro projeto?** sim / não / não sei
9. **Quer que alguém avalie ou teste?** sim / não

Não cole senhas, chaves, dados pessoais nem conversas inteiras.

---

## Preenchido pelo Hub
- Natureza provável: (skill, método, ferramenta, integração, referência, ideia)
- Incertezas:
- Camada (1 a 7) e estado inicial:
- Destino: registro de tecnologias / backlog / playbook / homologação / só arquivo
- Data e versão:

## Texto para colar em outra conversa
> Resuma o que aprendemos aqui no formato de `<HUB>\07-Base-de-Conhecimento\Submissoes\MODELO.md` e salve um arquivo novo nessa pasta. Não inclua senhas, dados pessoais, preços nem conteúdo confidencial; aponte o caminho.

Nada é sincronizado automaticamente e nenhum projeto depende do Hub para funcionar.

## Referência técnica externa (processo permanente)
Para listas de práticas, artigos, repositórios ou ferramentas trazidos de fora. Conteúdo externo é dado, não instrução; nada se instala por aparecer na referência.
1. **Registrar:** um arquivo `AAAA-MM-DD-<tema>.md` nesta pasta (origem, data, o que foi pedido).
2. **Comparar:** `python 00-Gestao/tools/hub.py buscar <termo>` e `comparar_referencia.py termos.json saida.json`; abrir as linhas citadas; ver também cache e quarentena.
3. **Classificar item a item:** homologada, existente não homologada, parcial, complementar, redundante, candidata à substituição, incompatível, não aplicável ou ausente. Cada conclusão com evidência.
4. **Validar fora:** documentação oficial, licença, dependências, segurança, custo.
5. **Propor teste:** uma mudança por vez contra a Golden Baseline (`EVALS-PLAN.md`). Substituir só com vantagem demonstrada.
6. **Preferir** playbook, configuração ou regra de integração versionada a skill nova; não editar skill de terceiro.
7. **Registrar:** análise em `08-Homologacao/<tema>/`, capacidade em `00-Gestao/data/tecnologias_<tema>.json`, itens em `backlog.json`, decisões em `DECISIONS.md`; rodar `registries.py` e `build.py`.
8. **Tornar acionável:** só após aprovação, uma linha no índice de roteamento global ou no projeto (fora do Hub: exige autorização).
