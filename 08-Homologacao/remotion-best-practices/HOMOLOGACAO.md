# remotion-best-practices

**Estado: TESTADA em ambiente descartável em 2026-12-05. NÃO homologada (aguarda decisão).**

Vídeo em código. Usos registrados: 3. Escopo proposto: global.

Condição / observação: Confirmar se a licença do Remotion para empresas se aplica à agência.

## Versão examinada
- Pasta: `C:\Users\USUARIO\.claude\skills\remotion-best-practices`
- Versão declarada: 4.0.547 · impressão digital: `42092ce814a9fb7a`
- 133 arquivos, 446 KB, 6 scripts

## Critérios
| # | Critério | Situação | Observação |
|---|---|---|---|
| 1 | Procedência e licença; versão fixada | sim | remotion-dev/skills (registrado em .agents/.skill-lock.json); termos de licença do Remotion se aplicam ao uso |
| 2 | Leitura de instruções e scripts | com ressalva | leitura por busca e amostragem |
| 3 | Telemetria desligada | com ressalva | o render do Remotion documenta telemetria; não verificada |
| 4 | Credenciais e permissões | sim | chaves de mapas só quando a técnica pede |
| 5 | Sem auto-atualização / @latest | com ressalva | criar projeto novo usa npx create-video@latest |
| 6 | Sem conflito com skill de projeto | sim |  |
| 7 | Teste com material fictício | sim | render de 2 s, ver abaixo |
| 8 | Aprovação do usuário e reversão | pendente | reversão: backup instalacoes-globais-20261205-011207.zip |

## Teste isolado (autorizado no direcionamento V4, seção 09)
- Pasta temporária fora do Hub; cache do npm dentro dela; nada instalado globalmente.
- Versões fixadas: `remotion` e `@remotion/cli` 4.0.547, `react` e `react-dom` 19.3.1; 242 pacotes (246 MB), todos com assinatura do registro npm verificada; `npm install --ignore-scripts` (só `esbuild` declara script de instalação).
- Composição escrita seguindo as regras de marcação (animação por quadro). Vídeo H.264 720x1280, 30 fps, 60 quadros, 2,0 s. Dois renders do quadro 45 idênticos (mesmo SHA-256). Quadros inspecionados: texto e acentos corretos.
- Navegador: Chrome já instalado. Nenhuma ocorrência de "telemetr" no log de render; o tráfego de rede não foi monitorado.
- **Achado:** `npm audit` aponta 6 entradas de gravidade alta, todas derivadas da biblioteca `ws` (esgotamento de memória, GHSA-37g9-w4hg-h9qr) via `@remotion/renderer` e estúdio. Não aplicar `npm audit fix --force` (rebaixaria para a versão 3). Contenção: não expor o Remotion Studio à rede.
- **Não testado:** `create-video`, Studio, legendas, mapas, SaaS, instalação de elementos.
- Termos de licença do Remotion para empresas: continuam por confirmar.
- Evidências e `package-lock.json` em `evidencia/`.
