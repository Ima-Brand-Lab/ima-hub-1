# Auditoria do método Ímã — por que ele acerta (07/12/2026)

Leitura somente leitura. Nada foi alterado fora do Hub. Fontes: pastas em `@ÍMÃ JOBS`, `Marca Ima` (Places/PLURI) e o início das transcrições das sessões (19/11 a 06/12). Não li as transcrições inteiras (algumas passam de 100 MB); li as primeiras mensagens, as ferramentas usadas e os arquivos de registro que o próprio método gerou.

## Linha do tempo (origem)
| Data | Sessão / pasta | O que é |
|---|---|---|
| 19/11 | Marca Ima (`@PLURI\Marca Ima`) | **Primeira tarefa.** Kit de identidade da Ímã. Já nasceu com briefing + inventário + "bases conferidas" + referência humana pronta |
| 20/11 | Pesquisa de branding Ímã | Pesquisa independente com fontes primárias, 3 referências concretas abertas, sem inventar número |
| 26/11 | IMA_MAPILA_TAREFA | Primeiro pacote ZIP de execução (LEIA_PRIMEIRO + PROMPT + QA + referências + dados) |
| 01/12 | IMA_VERBO_CLAUDE_R01 | Segundo pacote, já com `CLAUDE.md` próprio |
| 03/12 | IMA_Pilotos_Criativos_V01 | Pacote maduro: COMUM + REFERENCIAS + WEB + BRANDING, MANIFEST com SHA-256, gates |
| 03–04/12 | BRANDING (Sayfold) | Fase A (3 territórios), gate humano, Fase B |

## O que faz o método acertar (em ordem de peso)
1. **Referência de entrega humana pronta, como régua.** Na 1ª tarefa o briefing manda "reproduza o nível de acabamento, a organização e a editabilidade" do manual da Bruna e do manual do Renzo, e "repita esse método de adaptação". A IA não inventa o padrão: copia o nível de algo que já foi aprovado.
2. **Pacote de partida autocontido.** Pasta numerada, `LEIA_PRIMEIRO`, um `PROMPT` único que manda ler os arquivos certos na ordem, briefing, checklist de QA, regras comuns e manifesto com hash. Quem abre a pasta já sabe tudo. Não depende de memória de conversa.
3. **Biblioteca visual por território, com instrução de olhar de verdade.** `01_referencias/cases_visuais`: 10 URLs de cases (MIRA, Clario, Metroscope, Freeform, Vevo, Lumafield, Natix…) separadas em 3 territórios (Signal/Electric, Chromatic/Modular, Optical/Fluid), mais vídeo de referência com 18 quadros e painel HTML. A ordem é: "não apenas leia as descrições; faça a curadoria visual real; use como referência interna, não como ativo".
4. **Gates humanos.** Fase A termina em 3 propostas comparáveis, PARA, só segue com aprovação explícita. Aprovação de gasto, publicação e dados reais é separada.
5. **Limites duros e honestos.** Zero gasto, sem instalação global, "não confunda plano com execução nem resultado com homologação", escopo declarado (concept work, preço hipotético, sem prometer motion incluído).
6. **Poucas skills, muita ferramenta real.** Foram consultadas só 3 skills (brainstorming, taste, motion-design). A curadoria listava ~10 repositórios e quase todos foram dispensados com motivo. O trabalho pesado foi Python/fontTools, Chrome headless, FFmpeg e Illustrator/Photoshop/InDesign via COM.
7. **Verificação em arquivo, não em declaração.** Ex.: AI reabertos com 0 raster, 0 vínculos, 0 texto vivo; contraste corrigido (Jade escurecido); CTA fora da área segura detectado e refeito.
8. **Registro obrigatório de evidência** (`SKILLS_USO.md`): ferramenta, etapa, evidência, custo, status, o que foi dispensado, retrabalho e intervenções humanas.

Conclusão: o acerto vem de **referência + pacote + gate + verificação**, não de uma escolha mágica de skills.

## Sobre as referências visuais (resposta à dúvida)
- No Ímã elas existem como **URLs e um vídeo**, não como biblioteca offline. O próprio `LEIA_ME` diz que o ambiente não conseguiu baixar os CDNs; 4 das 10 URLs nem foram abertas na sessão. O vídeo original e os 18 quadros estão dentro do ZIP `Branding_Lab_Piloto_001_V2.zip`.
- **Todas são de marca tech/SaaS.** Não há nada para marca tradicional (advocacia, saúde, indústria). Esse é o buraco real.
- O Hub só guarda ponteiros para isso (`ENTREGA-DE-MARCA.md`). Não tem biblioteca nem palavras-chave de busca.

## Erros e limites vistos (para não repetir)
- Referências não baixadas; curadoria dependeu de a sessão conseguir abrir as URLs.
- A skill de estilo usada (`design-taste-frontend`) é voltada a sites; só foi aproveitada como crítica.
- Retrabalho registrado: texto cortado em heros, Jade sobre Jade, fundos faltando em mockups, CTA fora da área segura, estilo "Regular " com espaço na Fira Sans.
- Mapila (26/11): ativos externos não vieram no ZIP e o download ficou para a sessão.
- O modelo sugerido era Opus Low; a execução usou Sonnet 5.5. Não medi diferença de qualidade.

## O que levar para o Hub (proposta)
1. Pacote **Método Ímã v1.0**: estrutura de pasta, `PROMPT` modelo, briefing modelo com "régua de entrega humana", `COMUM` (regras, gates, tecnologias), QA e `SKILLS_USO` modelo. Gerado a partir de `IMA_Pilotos_Criativos_V01`, sem conteúdo de cliente.
2. **Biblioteca de referências por segmento** (links + palavras-chave PT/EN + fazer/evitar + território). Começar por: jurídico/tradicional, saúde, imobiliário, indústria, gastronomia, luxo/moda; manter tech.
3. **Roteador** no `CLAUDE.md`: pedido de marca → régua de entrega + segmento + ficha de referências → pacote.
4. Teste cego: tarefa de marca de escritório de advocacia numa pasta limpa.

## Não verificado
- Se houve limpeza de skills antes da 1ª tarefa (não vi isso nas primeiras mensagens; a sessão "Relatório de limpeza de skills" é de 05/12, posterior ao acerto).
- Conteúdo integral das sessões de FlexZone e Toca do Leão.
