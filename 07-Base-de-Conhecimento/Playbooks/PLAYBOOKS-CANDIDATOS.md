# Playbooks candidatos

**Candidatos, não oficiais.** Extraídos dos registros em `../Cases/`. Nenhum foi testado como receita fora do projeto de origem. Uso interno: apontam caminhos de projetos. Não viraram skills.

Classe: **P** = método próprio · **R** = apoiado em referência externa · **C** = contém critério confidencial de cliente (não copiar para outro cliente).
Portões `G0`–`G9`: `../../QUALITY-GATES.md`.

## Base comum a todos (P)
1. Pacote de briefing em arquivos, com limites explícitos (o que não publicar, não gastar, não tocar).
2. Uma sessão ou agente por frente, cada um escrevendo só na sua pasta.
3. Direção aprovada por pessoa em matriz ou piloto antes de multiplicar (G1).
4. Produção por código ou scripts, render e inspeção visual (G3).
5. Crítica humana específica ("preservar isto, mudar aquilo") e refação.
6. Registro: `STATUS`, `DECISIONS`, `SKILLS_USO` (o que foi **realmente** usado), `QA`, memória do projeto.
7. Rodada anterior preservada; entrega com manifesto sha256 (G6, G7).

## 1. Produtos digitais (Ímã) — P
Frentes separadas (marca, site, plataforma, filme) → portões humanos → pilotos reais → proposta reescrita com os resultados deles.
Reaproveitar: `IMA_Pilotos_Criativos_V01\COMUM\GATES_E_HANDOFF.md`, motor "uma descrição → PDF e PPTX" em `IMA_Proposta_Heitor_R01\_PRODUCAO\build`.
Armadilha: laboratório aprovado não é produto publicado (matriz da plataforma: parte implementada, parte simulada ou pendente).

## 2. Branding (Ímã, Toca do Leão) — P
**Padrão de entrega obrigatório: `ENTREGA-DE-MARCA.md` (e `ENTREGA-DE-MARCA-CHECKLIST.md`).**
Entender o que preservar → território e conceito → grafismos derivados da própria marca → vetor por código → Illustrator/InDesign por automação, com trava contra documentos abertos → brandbook → motion.
Na ampliação de marca existente: copiar o vetor dos arquivos oficiais, nunca redesenhar; registrar vetos do cliente na memória do projeto e aplicá-los antes de derivar.

## 3. Identidade visual — P
Repertório de elementos com estado (aprovado, reservado, descartado) e regra de uso para cada um. Variar fundo não é variar família de composição.

## 4. Campanha imobiliária (Urban Garden) — C
Processo completo e agnóstico de segmento, combinando a gestão deste case com a execução do Ímã: `CAMPANHA-DO-ZERO.md` (candidato, 07/12).
Método: laboratório em etapas → peça matriz aprovada → famílias de composição que nascem do argumento → uma composição por proporção → Illustrator nativo por script, texto vivo → mudança em arte aprovada por "patch" com conferência do que não mudou.
Impeditivos: anatomia, dado, legibilidade, erro comercial. Fidelidade ao imóvel real e rótulo de origem da imagem.
**Não transportar** para outros clientes: ângulo, paleta, fontes, elementos e regras de fachada deste empreendimento. Detalhe só em `../Cases/urban-garden.md`.

## 5. Design de interfaces (Ímã, lote 1) — P + R
Uma única skill de direção de arte por trabalho (`frontend-design` homologada; Taste Skill usada como critério na Ímã, ver investigação das três skills) → construir → revisar com `web-design-guidelines` → capturas em celular e desktop → crítica humana.
Impeccable entrou como leitura e aplicação manual, não como skill acionada.

## 6. Desenvolvimento web (Ímã, Flex ON) — P
Contrato de marca e afirmações liberadas (com ID, separando interno e externo) → site local → teste funcional pelo protocolo do Chrome → homologação com matriz item a item (implementado, parcial, simulado, não feito).
Antes de publicar: fontes licenciadas no servidor, formulário real, canal de contato, textos legais.

## 7. Produção audiovisual (Ímã, Flex ON) — P
Roteiro e mapa de tempos → motion como função do tempo → quadros em Chrome sem janela → FFmpeg → `ffprobe` e revisão com escuta humana.
Aprendizados: trilha sintetizada e voz do sistema foram reprovadas no filme da Ímã; animação de foto estática levou a abandonar uma linha; "vídeo com cara de slides" reprovou a R01 da Flex ON.

## 8. Motion design — P
`motion-design` (homologada **só para planejamento**) → um elemento condutor que se transforma → piloto de poucos segundos aprovado antes do filme inteiro. Remotion testado em ambiente isolado, ainda sem homologação.

## 9. Produção Adobe (Urban Garden, Ímã) — P
Scripts JSX em arquivos versionados, em UTF-8 com BOM; um dono por biblioteca; nunca repetir chamada COM às cegas; proteger documentos abertos; exportação pelo mesmo script; originais intocados.
Houve perda real: uma sessão sobrescreveu a biblioteca criada por outra ferramenta na mesma pasta.

## 10. Controle de qualidade criativa — P
Separar QA técnico de aceite de direção de arte (a R01 da Flex ON passou nos testes e foi reprovada). Segunda leitura por outro modelo ajuda, mas deixou passar erro anatômico grave no Urban Garden. Conferir no arquivo cada correção declarada. Aprovação só vale registrada.

## Coordenação de agentes — P
Coordenador + subagentes com dono único por arquivo deu volume e prazo (comprovado na Flex ON); não garantiu aceite criativo. QA independente definido mas não disparado conta como ausente.

## 11. Web Performance Engineering — P + R (candidato; piloto em cópia em 05/12, aguarda aceite)
Usar em todo trabalho de site ou aplicação, desde o planejamento. Detalhe e matriz das 31 práticas: `../../08-Homologacao/web-performance/RELATORIO.md`.
1. Classificar o projeto (LP, INS, IMO, INT, ECO, APP, SaaS, IA) e ativar só o perfil da seção 5. Não impor Redis, filas, banco, observabilidade ou instâncias sem necessidade medida.
2. Definir orçamento e licenças no briefing (seção 10).
3. Construir e revisar com `web-design-guidelines` e as referências `optimize.md`/`harden.md` da Impeccable; medir e corrigir pelo roteiro `frontend/web-performance.md` e Lighthouse; banco com `database-optimization`; IA com `claude-api`.
   Regras próprias (nenhuma das três cobre): não repetir a mesma chamada à API; reenvio do mesmo pedido reaproveita o identificador.
4. Medir com perfil lento fixo, 3 execuções, uma correção por vez; comparação visual e teste funcional.
5. Portão G9. Rotular laboratório e campo separadamente.
6. Armadilhas vistas no piloto (`../../08-Homologacao/web-performance/PILOTO.md`): medição com máquina ocupada engana (alternar antes/depois e registrar carga); Lighthouse não reproduziu o salto visual que a rede realmente limitada mostra; conferir se não há servidor de teste antigo ligado.
Precedência: design aprovado > metas do projeto > skills principais > demais skills como consulta.

## 12. Níveis de execução proporcionais — P + R (proposta de metodologia transversal; não implementada globalmente, não testada)
Classificar antes de escolher o fluxo: **N0** direto (peça, texto, ajuste) · **N1** verificado (bug ou mudança pequena) · **N2** planejado (site com integração) · **N3** orquestrado (aplicação ou plataforma). Subir de nível com dado do usuário, pagamento, autenticação, integração ou manutenção prevista. A camada criativa define o visual em qualquer nível. Detalhe: `../../08-Homologacao/superpowers/AVALIACAO.md`, seção 8.
