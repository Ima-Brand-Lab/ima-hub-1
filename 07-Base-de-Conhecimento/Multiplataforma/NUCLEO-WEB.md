# Núcleo web reutilizável: alternativas e recomendação (05/12/2026)

Proposta. Nada foi construído nem contratado. A escolha depende de: hospedagem do cliente, destino dos leads, quem usa o painel, integrações e domínio.

## O que o núcleo precisa
Painel para identificadores de GTM, GA4 e pixels; pop-up promocional; login; configuração persistente com histórico; isolamento por cliente; publicação em domínio próprio; backup e retorno. Regras de segurança na skill `ima-rastreamento-privacidade`.

## Alternativas
| | Arquitetura | Custo de infraestrutura | A favor | Contra | Quando faz sentido |
|---|---|---|---|---|---|
| A | Site estático; o GTM é o "painel" de etiquetas | zero além de hospedagem e domínio | mínimo de código | não configura pop-up; marketing precisa dominar o GTM; quem acessa o GTM injeta script | só se o requisito de painel for flexibilizado |
| B | **Site estático + funções e armazenamento na Cloudflare, painel protegido por Cloudflare Access** | plano gratuito cobre uma LP de campanha dentro dos limites abaixo; Workers Paid a partir de US$ 5/mês | sem servidor para manter; login sem senha própria; estático rápido; replicável por cliente | exige DNS ou subdomínio na Cloudflare; Access pede aceite de cobrança excedente ao ativar (relato de fórum) | **recomendação preliminar** |
| C | Micropainel em PHP na hospedagem atual do cliente, configuração em arquivo ou SQLite | o que o cliente já paga | sem fornecedor novo | login, atualização e backup por nossa conta; varia a cada hospedagem | se o cliente exigir a hospedagem dele |
| D | Next.js com banco gerenciado (Vercel e Supabase, por exemplo) | Vercel Hobby é para uso pessoal ou não comercial; uso comercial pede plano pago | bom para virar produto com muitos clientes | complexidade e mensalidade desnecessárias agora | plataforma multicliente futura |
| E | WordPress com plugin | hospedagem | painel conhecido | superfície de ataque, manutenção, perda de controle do front-end | não recomendado para este caso |

Referências de limite (páginas oficiais da Cloudflare, consultadas por resumo de busca em 05/12/2026; conferir antes de decidir): Workers gratuito 100 mil pedidos/dia e 10 ms de CPU por chamada; arquivos estáticos sem limite de pedidos; KV 100 mil leituras e 1 mil escritas/dia; D1 5 GB.
Fontes: https://developers.cloudflare.com/workers/platform/pricing/ · https://developers.cloudflare.com/workers/platform/limits/ · https://vercel.com/legal/terms
Preços de domínio e da hospedagem do cliente: **não levantados**.

## Front-end
A tecnologia do site é decidida pela demanda (ver `METODO-IMA-WEB.md`). Para uma LP: HTML estático gerado no build, CSS com tokens (Tailwind é opção, não obrigação) e JavaScript só onde há interação.

## Reuso entre clientes
Separar em três partes: **núcleo** (painel, validação, consentimento, pop-up, publicação), **configuração do cliente** (identificadores, textos, datas) e **site** (direção própria). O visual nunca é compartilhado. Um ambiente, banco ou chave por cliente.
Só extrair o núcleo como biblioteca **depois** de a primeira LP funcionar.

## Para 12/12
Se o painel ameaçar o prazo: publicar o site com GTM único e pop-up configurado em arquivo, e entregar o painel na sequência. É redução de escopo e precisa do aceite de quem vendeu o projeto.
