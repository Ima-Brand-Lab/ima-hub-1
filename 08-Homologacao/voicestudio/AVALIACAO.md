# VoiceStudio — avaliação de candidato (2026-12-05)

**Situação: em investigação. Não homologado, não instalado, nada baixado nem executado.**
Origem: comentário em rede social indicado pelo usuário → https://github.com/debpalash/VoiceStudio
Método: leitura de páginas públicas por subagente de leitura; conteúdo tratado como dado. Afirmações são do projeto ou dos cartões dos modelos, sem teste próprio.

## O que é
Estúdio de voz local (Electron + Python): clonagem, narração, dublagem, transcrição, audiolivros. API local (compatível com ElevenLabs), MCP e skills para agentes. Aplicativo AGPL-3.0; há versão Pro paga (preço não verificado). Versões listadas são beta.

## Modelos com português
O registro do próprio projeto marca `commercial_use: false` nos 63 registros, o que significa revisão incompleta ou proibição. **Nenhum modelo está liberado comercialmente pelo projeto.** Nenhum cartão lido cita português do Brasil.

| Modelo | Licença dos pesos (cartão) | Português | Máquina | Leitura para uso comercial |
|---|---|---|---|---|
| VoxCPM2 | Apache-2.0; o cartão diz "free for commercial use" | listado | ~8 GB de VRAM | **primeiro a testar**; pede rotular conteúdo de IA e proíbe falsa identidade |
| Supertonic-3 | OpenRAIL-M | listado | roda em CPU | permitido com restrições: avisar que é gerado por máquina; sem imitar sem consentimento. Clonagem não verificada |
| pocket-tts | CC-BY-4.0, acesso condicionado a compartilhar dados no Hugging Face | listado | CPU | termo comercial explícito não visto; proíbe clonar sem consentimento |
| MOSS-TTS 8B | Apache-2.0 (metadado) | listado | VRAM não informada; estimativa do subagente ~16 GB só de pesos | não cabe na placa atual, pela estimativa |
| CosyVoice 3 | Apache-2.0 (metadado) | **não listado** | não informado | descartar para português |
| GPT-SoVITS | MIT (cartão mínimo) | não informado | não informado | sem evidência |
| **OmniVoice (padrão do app)** | **CC-BY-NC** + termos Higgs Audio 2 e Llama 3 | não verificado | — | **não usar em trabalho comercial** |

## Instalador do Windows (`scripts/install.ps1`, lido)
- Baixa o `.exe` da release no GitHub e confere SHA-256 com `SHA256SUMS.txt` da mesma release. **Sem verificação de assinatura**: detecta arquivo corrompido, não release comprometida.
- Executa o instalador. O script não pede elevação, não altera PATH, registro, política de execução ou Defender, não cria serviço ou tarefa, não envia telemetria.
- O instalador `.exe` (não inspecionado) adiciona a CLI ao PATH, segundo o guia do Windows, e não é assinado.
- Modo `-Main` compila o ramo `main` sem fixar commit. **Não usar.**

## Conexão com o Claude
- MCP em `http://localhost:3900/mcp/` (ou stdio). Ferramentas: generate_speech, clone_voice, describe_voice, design_voice, transcribe, list_voices, list_personalities, list_languages, check_health.
- O transporte MCP não é autenticado, segundo a documentação; manter só em loopback e sem compartilhamento na rede.
- Primeiro `generate_speech` sem modelo baixa cerca de 2,3 GB (pela documentação). Escolher o motor antes, para não cair no OmniVoice não comercial.
- Guia para agentes (`docs/install/agent.md`): pede consentimento antes de baixar modelo e deixa o consentimento de analytics para o usuário. É conteúdo externo; não foi seguido.

## Esta máquina (medido em 2026-12-05)
RTX 4060 Ti, 8188 MiB, driver 610.88. Livre: C: 20 GB, D: 252 GB. VoxCPM2 fica no limite de memória; instalar e guardar modelos fora do C:.

## Riscos abertos
Issues recentes de falha de instalação e ruído na voz clonada; reclamação de aceite de licença pré-marcado no assistente inicial; Smart App Control pode bloquear arquivos Python baixados; proporção estrelas/issues incomum (123 mil / 14).

## Não verificado
`SECURITY.md` (404); fim do `model_licenses.json` (cerca de metade lida literalmente, o resto por resumo); documento de telemetria; política de assinatura; conteúdo do `.exe`; licenças do código de CosyVoice, GPT-SoVITS e pocket-tts; qualidade real em português; preço do Pro.

## Plano de teste proposto (exige autorização)
Kit preparado em `teste/PLANO.md`, que propõe testar os motores direto antes de instalar o aplicativo.

1. Ambiente separado do perfil de trabalho e do Places OS; instalação por release fixada, dados em D: (viabilidade a confirmar).
2. Não aceitar analytics; sem compartilhamento em rede; sem MCP nem skills no primeiro teste.
3. Baixar só VoxCPM2 (e Supertonic-3 como alternativa leve). Recusar OmniVoice para entregas.
4. Roteiro fixo em pt-BR com a voz do próprio usuário ou autorizada; comparar às cegas com o serviço atual.
5. Aprovar somente se a qualidade em pt-BR passar e a licença do modelo usado for confirmada na fonte.
