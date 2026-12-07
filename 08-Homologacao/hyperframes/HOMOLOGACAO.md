# hyperframes

**Estado: HOMOLOGAÇÃO PARCIAL (05/12/2026).** Cobre só criar, verificar e renderizar com a 0.10.2 já preservada. Não vale para preview, registro de blocos, `media-use`, publicação ou geração. A tabela de critérios abaixo é a da ficha original, anterior à contenção e aos testes.

Vídeo a partir de HTML. Usos registrados: 3. Escopo proposto: global.

Condição / observação: Caminho para homologar: desligar a telemetria (HYPERFRAMES_NO_TELEMETRY=1) e fixar a versão (instalação como plugin).

## Versão examinada
- Pasta: `C:\Users\USUARIO\.claude\skills\hyperframes`
- Versão declarada: não informada · impressão digital: `efbcedaaf53aa8d7`
- 81 arquivos, 1145 KB, 9 scripts

## Critérios
| # | Critério | Situação | Observação |
|---|---|---|---|
| 1 | Procedência e licença; versão fixada | com ressalva | HeyGen; a pasta não traz licença |
| 2 | Leitura de instruções e scripts | com ressalva | leitura por busca e amostragem |
| 3 | Telemetria desligada | não | manda enviar um aviso de uso a cada início (ligado à conta se houver login); variáveis de desligamento não definidas neste PC |
| 4 | Credenciais e permissões | com ressalva | ver media-use |
| 5 | Sem auto-atualização / @latest | não | instalação avulsa executa a versão mais nova publicada no npm |
| 6 | Sem conflito com skill de projeto | sim |  |
| 7 | Teste com material fictício | pendente |  |
| 8 | Aprovação do usuário e reversão | pendente | reversão: backup instalacoes-globais-20261205-011207.zip |

## Correção após auditoria completa (05/12/2026)
Ver `../investigacao-3-skills/RELATORIO.md`.
- Origem e licença identificadas: `heygen-com/hyperframes`, commit 133965e4, Apache-2.0.
- A telemetria está **desligada hoje** por `telemetryEnabled=false` na configuração local (a ficha anterior só olhou variáveis).
- Confirmado: o lançador roda a versão mais nova do npm. Novo: `hyperframes usage` usa o login do Claude/Codex; a skill manda rodá-lo.

## Contenção aplicada (05/12/2026)
Versão fixada em 0.10.2; telemetria, atualização de skills e instalação automática desligadas por variáveis. `usage` continua existindo: não rodar. Execução da 0.10.2 testada depois (abaixo).
Não é homologação. Cópias: `../investigacao-3-skills/antes-20261205-024422/`.

## Teste da versão fixada (05/12/2026, autorizado)
- Cópia 0.10.2 já guardada no computador, executada direto, com pasta de usuário falsa (sem logins), npm sem rede e telemetria desligada.
- `init --skip-skills`, `check` (passou; 4 avisos sobre a peça de teste) e `render`: H.264 1080x1920, 30 fps, 90 quadros, 3,0 s. Quadros conferidos. Evidências em `evidencia/teste-0.10.2/`.
- O lançador instalado monta o comando com `hyperframes@0.10.2` (conferido sem executar o npm).
- **Pelo lançador, sem rede, não rodou:** o npm pede ao menos `ws` 8.23.1, ausente do cache. O primeiro uso real vai baixar pacotes. As dependências não são fixadas.
- O render buscou a fonte Inter no Google Fonts.
- Depois do teste restaram 4 processos de Chrome sem janela da execução; foram encerrados.
- Não testado: preview, registro de blocos, `media-use`. Continua sem homologação.

## Reprodutibilidade (investigação de 05/12)
- Preservado em `D:\HUB_PRESERVACAO\runtimes\hyperframes-0.10.2`: pasta instalada, 74 pacotes do npm (integridade conferida) e o navegador `chrome-headless-shell` 158.0.8127.88. Lock e manifesto em `evidencia/runtime-0.10.2/`.
- O lock fixa `ws` 8.23.0; o lançador via `npx` resolve de novo e pede 8.23.1. Fixar só a versão do HyperFrames **não** torna a instalação reproduzível.
- Caminho proposto, **não executado** (é instalação e depois muda o lançador): `package.json` com `"hyperframes": "0.10.2"` exato + este lock → `npm ci --offline` numa pasta própria → apontar o lançador para ela. Único pacote com script de instalação: `esbuild` 0.28.2.
- Restauração a partir da cópia: **não ensaiada**. Windows x64 e Node >= 22.19.

## Fontes (testado em 05/12, ambiente isolado)
- Com `@font-face` apontando para arquivo dentro do projeto: `check` e `render` passaram, Node sem rede (proxy morto), cache de fontes vazio ao fim, texto na fonte declarada (`evidencia/runtime-0.10.2/quadro-fonte-local.png`).
- Sem `@font-face`: no teste anterior, `Arial` virou Inter baixada do Google Fonts. O código tem tabela de substituição de fontes de sistema.
- Regra: toda fonte de marca entra como arquivo local no projeto, conferindo se a licença permite. Não copiar fontes para o Hub.

## Navegador que fica aberto (causa encontrada)
- `check` sem terminal interativo dispara de propósito um processo `warmCheck` com navegador, para acelerar a verificação seguinte; encerra sozinho após 5 min ociosos (leitura do código; o encerramento aos 5 min não foi cronometrado).
- Medido: `check` normal deixou 10 processos (`node` warmCheck e Chrome); `check` com `CI=1` deixou 0.
- `render`: numa medição ainda havia 5 processos de Chrome aos 8 s; na repetição, 0 aos 5 s. Sem evidência de sobra permanente.
- Recomendação: `CI=1` só no comando `check` (também afeta outros comportamentos; não definir globalmente). Não apliquei mudança.

## Testes restantes (planejados, não executados)
| Teste | O que exige | Rede ou download | Custo | Autorização |
|---|---|---|---|---|
| `preview` | servidor local e navegador, projeto fictício; conferir porta, acesso só local e encerramento | não previsto | nenhum | só confirmação |
| Blocos: `catalog --query` | busca no manifesto em cache | não, se houver manifesto | nenhum | só confirmação |
| Blocos: `add` de 2 itens | baixa código do GitHub para o projeto; ler antes de rodar | **download** | nenhum | sim |
| Blocos: busca por significado | modelo de cerca de 33 MB | **download** | nenhum | sim |
| `media-use`: `media-treatment` em imagem fictícia | local | não previsto | nenhum | só confirmação |
| `media-use`: transcrição local | `faster_whisper` está instalado; o motor que o comando usa (Parakeet ou whisper) pode baixar modelo | **provável download** | nenhum | sim |
| `media-use`: voz (Kokoro) e recorte de fundo | pacotes e modelos ausentes (`kokoro`, `rembg`, `torch`) | **instalação e download**, tamanho a levantar | nenhum | sim |
| `media-use`: logotipos e Openverse | consulta a serviços externos | **serviço externo** | nenhum | sim |
| HeyGen, nuvem, `publish`, `share`, `auth`, `usage` | login | externo | pago ou usa credencial | fora do plano |

Comparação com Remotion, FFmpeg e Adobe: `../../07-Base-de-Conhecimento/COMPARATIVO-AUDIOVISUAL.md`.
