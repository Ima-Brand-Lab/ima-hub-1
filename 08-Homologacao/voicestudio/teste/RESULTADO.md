# Resultado parcial — 2026-12-05

**Execução concluída; qualidade ainda não avaliada** (falta audição humana). Clonagem não testada (sem gravação de referência).

- Instalado em `D:\HOMOLOG_VOZ` (torch 2.9.1+cu126, voxcpm 2.0.3, supertonic 1.3.1; versões em `pip-freeze.txt`). Python 3.13; `pip check` sem conflitos.
- Primeira instalação parou porque o script tratava aviso de rede do pip como erro; `preparar.ps1` corrigido e retomado.
- VoxCPM2: SHA-256 de `model.safetensors` e `audiovae.pth` igual ao publicado na revisão fixada.
- 15 áudios em `D:\HOMOLOG_VOZ\saidas\20261205-030037`: 5 frases x Supertonic-3 F1, M1 e VoxCPM2 padrão.
- Geração completa: 1083 s (inclui carregar modelos; tempo por motor não medido). Pico de memória da placa alocada: 5670 MiB.
- Observar: o áudio do VoxCPM2 para a frase 2 saiu muito mais alto que os outros (pico 0,99; RMS 0,288), possível defeito.
- Avaliação às cegas: `ouvir.html` na pasta dos áudios (cópias com volume igualado em `ouvir/`; originais intactos).

Nenhuma licença ou qualidade foi homologada.
