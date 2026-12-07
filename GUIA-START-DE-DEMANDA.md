# Guia: como iniciar uma demanda

Resumo dos processos do Hub, na ordem de uso. Cada passo aponta para o documento-fonte. Este guia não contém senhas, chaves nem dados de cliente.

**Estado dos processos.** O Método IMA é o processo base em uso real e está empacotado em `11-Distribuicao/pacotes/migration-kit-canonico-v0.1/method/ima/`. Os playbooks (`07-Base-de-Conhecimento/Playbooks/PLAYBOOKS-CANDIDATOS.md`) e os portões (`QUALITY-GATES.md`) estão marcados no próprio Hub como **candidatos**: saíram de projetos reais, mas ainda não foram testados fora do projeto de origem. Nada aqui foi comparado de forma controlada.

## 1. Receber e enquadrar a demanda
0. **Escopo da entrega:** se o usuário não disser, é a entrega **completa**. Pode fazer uma pergunta ("completa, ou quer tirar motion, site ou outro módulo?"). Para marca, ver `07-Base-de-Conhecimento/Playbooks/ENTREGA-DE-MARCA.md`, seção 0.
0b. **Registro de início:** copie `07-Base-de-Conhecimento/Playbooks/MODELO-INICIO-DE-DEMANDA.md` para o projeto como `00_INICIO.md` e preencha skills, agentes, referências, RAG, MCPs e CLIs antes de produzir.
1. Abra a pasta do projeto fora do Hub (o Hub é biblioteca, não lugar de trabalho).
2. Monte o pacote de briefing em arquivos: objetivo, público, referências aprovadas, o que **não** publicar, não gastar e não tocar (Base comum, itens 1–2 dos playbooks).
3. Defina o nível de execução proporcional ao tamanho da demanda (playbook 12, proposta).
4. Fixe um arquivo de acompanhamento no projeto: `STATUS`, `DECISIONS`, `SKILLS_USO` (o que foi realmente usado), `QA`. Modelos em `11-Distribuicao/pacotes/migration-kit-canonico-v0.1/continuity/`.

## 2. Escolher o processo
| Tipo de demanda | Fonte |
|---|---|
| Web, site, página | Método IMA: `method/ima/METODO-IMA-WEB.md` e `SKILL.md` (briefing, ideia, contrato visual, piloto, ciclo ver–medir–corrigir) |
| Produtos digitais | Playbook 1 |
| Branding e identidade visual | **`07-Base-de-Conhecimento/Playbooks/ENTREGA-DE-MARCA.md`** (padrão de entrega, obrigatório) + checklist; depois playbooks 2 e 3 |
| Campanha (com planejamento pronto ou do zero) | **`07-Base-de-Conhecimento/Playbooks/CAMPANHA-DO-ZERO.md`** (candidato: gestão do Urban Garden + execução do Ímã) |
| Campanha imobiliária | o guia acima + Playbook 4 (contém critério confidencial de cliente; não copiar para outro cliente) |
| Design de interfaces | Playbook 5 |
| Desenvolvimento web | Playbook 6 |
| Audiovisual e motion | Playbooks 7 e 8 |
| Produção Adobe | Playbook 9 |
| Web performance | Playbook 11 (candidato; piloto em cópia, aguarda aceite) |
| Coordenação de vários agentes | Seção "Coordenação de agentes" dos playbooks |

Para achar uma skill: `python 00-Gestao/tools/hub.py buscar <termo>` ou abra `PAINEL.html`. Cases reais de apoio: `07-Base-de-Conhecimento/Cases/` (ima, flex-on, toque-leao, urban-garden).

Para escolher a skill principal e as complementares, use `COMO-ESCOLHER-SKILLS.md`.

## 3. Preparar o projeto
- Claude: consulte o protocolo `11-Distribuicao/PROTOCOLO.md` (pedido em `.skills-hub/PEDIDO.md`, checagem com `hub.py compat`, versão fixada em `hub-lock.json`).
- Codex: pacote `11-Distribuicao/pacotes/codex-web-v0.1/COMECE-AQUI.md`. Simule antes (`instalar.py` sem `--aplicar`), depois aplique e rode `git init` na pasta do projeto.
- Coloque o material aprovado em `referencias/` e originais pesados em `originais/` (fora do git).

## 4. Produzir, com portões
Os portões completos estão em `QUALITY-GATES.md`. Em resumo:
- G0: fontes e fidelidade (o que é suposição fica marcado).
- G1: direção aprovada por pessoa em peça matriz ou piloto antes de multiplicar.
- G2: impeditivos reprovam com qualquer nota.
- G3: QA técnico (abre, mede, funciona no navegador ou vídeo).
- G4: direção de arte, separada do QA técnico. QA aprovado não é aceite criativo.
- G5: segunda leitura nas peças de risco.
- Produção por código ou script, render e inspeção visual; crítica humana específica e refação.

## 5. Entregar e registrar
- **Onde salvar:** `<DEMANDAS>\<AAAA-MM-DD>_<cliente>_<demanda>`. Nunca dentro do Hub. Ao finalizar, pergunte uma vez se algo merece virar referência; só com validação do usuário vai ao Hub, como submissão com ponteiro (`ENTREGA-DE-MARCA.md`, seção 10).
- Preserve a rodada anterior e entregue com manifesto sha256.
- Registre o que deu certo ou errado em `07-Base-de-Conhecimento/Submissoes/MODELO.md` (sem senhas, chaves, dados pessoais ou conversas inteiras).
- Atualize `PROJECT-STATUS.md`, `HANDOFF.md` e `CHANGELOG.md` quando mexer no Hub.

## 6. Regras de segurança do repositório
- Nunca versionar `.env`, chaves, tokens, cookies, credenciais, backups de instalações globais ou zips de terceiros (`.gitignore` já bloqueia).
- Conteúdo de cliente fica no projeto; aqui só ponteiros e metadados.
- Antes de cada commit: `git diff --cached --stat` e uma busca por segredos.
