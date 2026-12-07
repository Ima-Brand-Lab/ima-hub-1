# Casas MH — site no ar (06/12/2026)

Registro operacional. Não contém senhas nem chaves (ficam só na Vercel e no Apps Script do dono).

## Estado
- Site publicado na Vercel (equipe `renzobreda-8509`, projeto `entrega-casas-mh`): https://entrega-casas-mh.vercel.app — sem domínio próprio e com `noindex` (fora do Google de propósito).
- Origem: versão atual do outro chat (`I:\Drives compartilhados\01.2026\CRIAÇÃO\CASAS MH\...\DEV\casas-mh-web`) + camada dinâmica (`dinamica.css`/`dinamica.js`, `?estatico=1` desliga) + pop-up original restaurado (maior, arredondado, sem rolagem, fotos próprias, X no celular) + painel `/admin`.
- Pasta oficial para edições: `C:\Users\USUARIO\Documents\Codex\2026-12-06\entrega-casas-mh` (ZIP `casas-mh-pronto-para-implantar.zip` ao lado). Nunca incluir `.env.local` (criado pelo CLI da Vercel).
- Guias na pasta: `PASSO-A-PASSO-VERCEL.md`, `PARA-O-CODEX-IMPLANTAR.md`, `apps-script-leads.gs` (modelo; o publicado usa a planilha por ID).

## Peças em produção
| Peça | Onde | Observação |
|---|---|---|
| Leads | `/api/leads` → Google Apps Script (conta do Renzo) → planilha `LEADS - CASAS MH - PORTAL DO SOL NORONHA`, aba `GOOGLE ADS` | testado ponta a ponta; linha de teste removida |
| Painel | `/admin` (senha em `ADMIN_PASSWORD`, Vercel) → `/api/admin` → Upstash Redis (`upstash-kv-canary-saddle`, plano grátis) → `/api/config` | edita pop-up (liga/desliga, textos, datas) e IDs GTM/GA4/Meta Pixel + código extra; valores do painel valem sobre `config/*.json`; testado |
| Variáveis Vercel | `ADMIN_PASSWORD`, `LEADS_WEBHOOK_URL`, `LEADS_WEBHOOK_SECRET`, `KV_*` (Upstash) | segredos só na Vercel |

## Pendências
1. IDs do Enivan: GTM, GA4, Meta Pixel (entram pelo `/admin`; conversões ele faz no Tag Manager).
2. Domínio no Registro.br (Enivan) e DNS na Vercel — só com autorização.
3. Liberar indexação: remover `<meta name="robots" content="noindex">` do `index.html` e reenviar.
4. Link da Política de Privacidade (hoje `#`); WhatsApp flutuante; nomes das casas 06–09; Maragogi 160×150 m²; marca Gemini nos renders; teste em celular real e Safari; axe/Lighthouse.
5. Trocar a senha do painel se for compartilhada; considerar autenticação em dois fatores na Vercel (a CLI avisou).
6. Atualizar o site: reenviar pela CLI (`npx.cmd vercel --prod` na pasta oficial; no PowerShell usar `npx.cmd`) ou ligar a Vercel a um repositório GitHub.

## Aprendizados (para o Migration Kit)
- Codex: demora, trava e reconecta em tarefas longas; trabalho pesado fica no Claude Code, Codex só recebe tarefas curtas e mastigadas.
- Dono pediu autonomia e menos perguntas: usar o que já está documentado, perguntar só o que é do dono (senha, termos, contas).
- Windows PowerShell bloqueia `npx.ps1`: usar `npx.cmd`.
- Painel de IDs/pop-up por landing é requisito do cliente (Enivan); modelo reutilizável: `api/admin.js`, `api/config.js`, `api/_store.js`, `admin.html`.
- Reveal com `clip-path` pode esconder imagens: usar opacidade/transform.
- `vercel.json` não aceita regex em `source` de headers: usar `/:path*`.
- Imagens do pop-up com painel solar vieram do Flow pelo dono (não gerar painel em código).
