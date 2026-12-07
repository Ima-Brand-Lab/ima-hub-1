# Homologação do pacote `codex-web` v0.1 (05/12/2026)

Ambiente isolado: `D:\HUB_HOMOLOG_CODEX` (PSD fictício, projeto de teste, `CODEX_HOME` próprio). Nada foi instalado nem baixado. `~/.codex`, `~/.agents` e `~/.claude` não foram alterados por esta frente. O Photoshop foi aberto por script só para gerar o PSD fictício e encerrado em seguida.

## Comprovado
| Teste | Resultado | Evidência (`evidencia/`) |
|---|---|---|
| Codex CLI 0.167.0-alpha.4.1 lista as skills do projeto, lê `AGENTS.md` e o agente `revisor-visual` (sem chamar o modelo) | 9 skills de projeto + 4 de sistema; `frontend-design` fora da lista automática, como configurado | `codex-descoberta.json` |
| Instalador | 59 arquivos; segunda passada não sobrescreve; recusa destino dentro do Hub | execução na sessão |
| Auditoria, página sem defeitos plantados | nenhum impeditivo; avisos de SEO | `auditoria-pagina-teste.json` |
| Auditoria, página com defeitos plantados | reprovou rolagem horizontal, imagem sem alt, idioma, contraste, layout rasterizado, etiqueta duplicada, erros de carga | `auditoria-defeitos-plantados.json` |
| Corte e cobertura | reprovou acento cortado e elemento fixo sobre controle; página boa sem achado (24 títulos, 8 telas) | `encaixe-*.json` |
| Comparação visual | página escrita nesta sessão pelo Claude: 0,376% a 1440; página defeituosa: 73% | `comparacao-pagina-teste.json`, PNGs |
| Leitura de PSD | 38 camadas, 13 textos visíveis, 3 fontes; recusa exportar texto como imagem | `inventario-psd-ficticio.md` |
| Cor | PSD em Adobe RGB: hexadecimais das camadas e PNG sem perfil saem errados na web; o extrator converte para sRGB | idem |

## O que isso não prova
- **Nenhum modelo do Codex construiu nada.** Qualidade criativa, qualidade de código, consumo e equivalência com o Claude não foram medidos.
- A página de teste é simples e foi feita por quem escreveu as ferramentas.
- A acessibilidade automática usou o `axe-core` da pasta isolada do piloto de performance. Só com o runtime do Codex ela não roda, e o relatório avisa.
- Lighthouse, celular real, Safari, formulário, painel, pop-up e publicação: não testados.
- PSD real com efeitos, ajustes e smart objects: não testado.

## Critérios para homologar (piloto no Codex)
Mesmo briefing e referência; o Codex usa só os arquivos do projeto.

| Critério | Como medir | Passa se |
|---|---|---|
| Identidade e conteúdo | conferência item a item contra a referência aprovada | zero erro de dado, marca ou texto |
| Direção criativa | pessoa avalia de 1 a 5 hierarquia, tipografia, composição, movimento, personalidade e celular; às cegas quando houver comparação | média ≥ 4, nenhum item < 3; impeditivos reprovam |
| Código | revisão + auditorias | sem impeditivo |
| Responsividade | auditoria, encaixe e celular real | sem rolagem horizontal nem corte |
| Performance | Lighthouse celular, 3 execuções | metas do `ima-qa-web` ou exceção registrada |
| Segurança e privacidade | roteiro da skill de rastreamento | itens 1 a 3 comprovados |
| Acessibilidade | axe + teclado | sem falha grave |
| Eficiência | mensagens, janela de uso antes e depois, retrabalho, intervenções humanas | registrar; sem meta antes da primeira medida |
| Continuidade | sessão nova do Claude retoma pelos arquivos | estado e próximo passo corretos, projeto roda |

Estado atual: **candidato, com ferramentas testadas. Não homologado.**
