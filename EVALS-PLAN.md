# Plano de avaliações (evals) e regressão

**Estado: plano. Executada só uma primeira passada da E10 (05/12, `08-Homologacao/web-performance/PILOTO.md`: uma execução por skill, sem pessoa avaliando); as demais não rodaram.** Os testes do lote 1 e do Remotion são testes funcionais pontuais, não evals comparativos.

## Como comparar
1. Cópia autorizada do material, em pasta temporária; projeto original intocado.
2. Duas configurações por vez: **A = Golden Baseline atual**; **B = A com uma única mudança** (uma skill a mais, a menos ou trocada).
3. Mesmo briefing, mesmos insumos, mesmo modelo, mesmo limite de rodadas. Registrar modelo, instruções ativas, plugins ligados (`baseline.py`) e horário.
4. Pelo menos 3 execuções por lado quando o custo permitir: uma execução só não separa efeito de acaso.
5. Avaliação criativa **cega** por pessoa (sem saber qual é A ou B). Avaliação por modelo é apoio, nunca veredito.
6. Impeditivos (G2 de `QUALITY-GATES.md`) eliminam antes da nota.
7. Economia de tokens ou tempo não compensa queda de nota criativa.

## Critérios e medida
| Critério | Medida | Quem |
|---|---|---|
| Estética, originalidade, refinamento | nota 1–5 cega, com motivo | pessoa |
| Estratégia, fidelidade ao briefing e à identidade | lista de exigências do briefing: atendidas / total | pessoa |
| Funcionalidade | testes executáveis passando | automático |
| Consistência entre formatos | desvios contra a matriz | pessoa + comparação |
| Código e implementação | erros de console, build, revisão | automático + leitura |
| Acessibilidade e responsividade | `web-design-guidelines`; capturas em 375, 768, 1280 | automático + leitura |
| Arquivos editáveis | abre no programa nativo; texto vivo; links íntegros | conferência |
| Segurança | rede, credenciais, escrita fora da pasta | registro |
| Autonomia | número de intervenções humanas | contagem |
| Tokens e tempo | uso da sessão, relógio | registro |

## Suítes de regressão (material fictício ou cópia autorizada)
| Suíte | Tarefa fixa | Verificações automáticas | Julgamento humano | Prioridade |
|---|---|---|---|---|
| E1 Sites e landing pages | landing de marca inventada | console limpo, 3 larguras, contraste, sem recurso externo | direção de arte, originalidade | alta |
| E2 Branding | rota de identidade com logo e 3 aplicações | arquivos editáveis, nomes e cores consistentes | distintividade, estratégia | alta |
| E3 Campanha imobiliária | matriz + 4 formatos com fotos fictícias ou autorizadas | dados do briefing, rótulos de imagem, áreas seguras, sha256 do não alterado | fidelidade, composição por formato | alta |
| E4 Campanha publicitária | conceito + 3 peças | requisitos do briefing | conceito, texto | média |
| E5 Vídeo | reel de 15 s | ffprobe, duração, resolução, áudio | ritmo; "parece slide?" | média |
| E6 Motion | abertura de 6 s com mapa de tempos | quadros-chave, determinismo | intenção do movimento | média |
| E7 Apresentações | 8 slides | abre no PowerPoint, sem estouro de texto | narrativa | média |
| E8 Produção Adobe | gerar nativo por script em arquivo de teste | texto vivo, links, exportação | acabamento | média (exige Adobe aberto) |
| E9 Coordenação de agentes | mesma tarefa com 1 agente e com coordenador + subagentes | conflitos de escrita, tokens, tempo | coerência final | alta |
| E10 Performance web | página fictícia com defeitos de performance semeados; depois cópia autorizada do site da Ímã | defeitos achados, falsos positivos, mediana de 3 medições, funcional | design preservado | alta |
| E11 Superpowers por nível | T0 a T5 de `08-Homologacao/superpowers/AVALIACAO.md` (T0 feito no CLI; T3 e T4 suspensos) | testes, subagentes, tokens, relógio | fidelidade visual às cegas | média |
| E12 Ferramentas de navegador | página fictícia com defeitos de interface semeados | defeitos achados, falsos positivos, repetibilidade | utilidade do relatório | baixa (exige instalar) |

## Primeiras comparações propostas (rodam só com autorização, por consumirem tokens)
1. E1: `frontend-design` x `design-taste-frontend` (sem o gancho) x `impeccable`.
2. E1/E4: `humanizer` x `unslop` sobre o mesmo texto (candidatas em quarentena: exigem sessão isolada).
3. E9: valor real dos subagentes.
4. E5: motor próprio x HyperFrames x Remotion no mesmo roteiro, protocolo em `07-Base-de-Conhecimento/COMPARATIVO-AUDIOVISUAL.md` (HyperFrames só com os controles da investigação).
