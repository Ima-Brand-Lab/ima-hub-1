# Teste de voz em pt-BR — kit preparado em 2026-12-05

**Executado em 2026-12-05 com autorização; ver `RESULTADO.md`.**

## Mudança proposta sobre o plano anterior
Testar os **motores de voz direto**, sem instalar o VoiceStudio nesta fase: evita o `.exe` sem assinatura (158 MB) e responde a pergunta principal (o português presta?). O VoiceStudio só entra se um motor passar.
Limite: o ambiente Python em D: separa arquivos e dependências, mas **não é um sandbox**; os pacotes rodam com as permissões do usuário.

## Downloads (precisam de autorização)
| Item | Origem | Tamanho |
|---|---|---|
| `torch-2.9.1+cu126-cp313-cp313-win_amd64.whl` | download.pytorch.org | 2,58 GB |
| VoxCPM2 (`openbmb/VoxCPM2`, revisão `7936080b41163874f38610f46f438e2c0757f9fd`) | huggingface.co | 4,96 GB |
| Supertonic-3 (`Supertone/supertonic-3`, revisão fixada pela biblioteca `724fb5abbf5502583fb520898d45929e62f02c0b`) | huggingface.co | cerca de 0,4 GB |
| `voxcpm==2.0.3`, `supertonic==1.3.1`, `torchaudio==2.9.1` e dependências | PyPI / PyTorch | estimado em ~1 GB (não medido) |

Total aproximado: **9 GB**, tudo em `D:\HOMOLOG_VOZ` (livre em D:: 252 GB). Nada em C: além do que o Windows criar em pastas temporárias, a conferir.

## Máquina
RTX 4060 Ti 8188 MiB, com 3148 MiB já ocupados na medição. VoxCPM2 pede cerca de 8 GB: **fechar programas que usam a placa**; ainda assim pode faltar memória. Python 3.13 (compatibilidade das dependências não comprovada; se falhar, usar Python 3.11 em D:, com nova autorização). FFmpeg 9.0.2 presente.

## O que cada motor testa
- VoxCPM2: clonagem local a partir de uma gravação, e voz padrão.
- Supertonic-3: só vozes prontas (voz própria exige o serviço online Voice Builder; **não usar**, enviaria a gravação para fora).

## Passos
1. `preparar.ps1` — cria o ambiente e instala os pacotes.
2. `python rodar_teste.py baixar` — baixa os dois modelos.
3. Gravar a voz de referência (`ROTEIRO-PTBR.md`) em `D:\HOMOLOG_VOZ\referencia\voz.wav`.
4. `python rodar_teste.py gerar` — gera os áudios, sem rede para o Hugging Face.
5. Avaliar às cegas pela rubrica do roteiro.

## Desfazer
Apagar `D:\HOMOLOG_VOZ` (somente com autorização). Nenhuma instalação global, skill, MCP ou serviço é criado.
