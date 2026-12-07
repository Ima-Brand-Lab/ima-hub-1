# Estimativa de custos operacionais (05/12/2026)

**Nada medido no Codex ainda.** Serve para planejar; trocar por consumo real após o piloto.

## Preços publicados (https://learn.chatgpt.com/docs/pricing.md, consultado em 05/12/2026)
| Plano | Preço |
|---|---|
| Plus | US$ 20/mês |
| Pro | US$ 100, 200 ou 500/mês |
| Business | US$ 20/usuário/mês anual (mínimo 2) ou US$ 25 mensal |

| Modelo (Standard) | Créditos por 1 milhão: entrada / cache / saída | Mensagens locais por 5 h no Plus (estimativa da OpenAI) |
|---|---|---|
| GPT-6.2 Astra | 200 / 10 / 1.000 | 6 a 50 |
| GPT-6.2 Sol | 50 / 2,5 / 250 | 17 a 180 |

O preço em dólar do crédito não é informado na página. O plano contratado neste computador **não foi verificado** (credenciais não são lidas). O modelo configurado hoje no Codex é `gpt-6.2-astra`, esforço `low`. Limites semanais podem existir.

## Uma landing page deste porte
Hipótese de trabalho, não medida: 60 a 150 mensagens entre direção, construção, painel, revisões e QA.

| Cenário no Plus | Janelas de 5 h necessárias (faixa teórica) |
|---|---|
| Tudo em Sol | 1 a 9 |
| Tudo em Astra | 2 a 25 |

Com o prazo de 12/12, o Plus sozinho é risco se o uso cair na ponta cara. Decidir **após o piloto**: plano Pro por um mês ou créditos. Comprar é decisão do usuário.

## Como gastar menos sem perder qualidade
- Sol para construção; Astra para direção de arte, crítica e problemas difíceis.
- `AGENTS.md` curto; skills carregam só quando usadas; MCPs não usados desligados.
- Auditorias por script (custo zero de modelo) antes de pedir revisão ao modelo.
- Subagente revisor só em marcos.
- Anotar no `ESTADO.md` o consumo da janela antes e depois de cada etapa.

## Outros custos possíveis
Domínio, hospedagem (ver `NUCLEO-WEB.md`), licença web de fontes, banco de imagens. Nenhum contratado.
