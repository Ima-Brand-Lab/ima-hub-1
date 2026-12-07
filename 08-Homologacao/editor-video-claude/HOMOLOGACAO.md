# editor-video-claude

**Estado: HOMOLOGADA (funcional preliminar) em 2026-12-05.** Autorização: Direcionamento V4 do usuário (CLAUDE-SKILLS-HUB-V4.md, seção 09). Escopo: global. Comportamento coberto: montagem de imagens e clipes com FFmpeg local. Condição: Não preserva áudio dos clipes; não transcreve. Homologação funcional preliminar: não é certificação de segurança; auditoria estática, em skills grandes por busca e amostragem. Não autoriza instalação global automática, atualização, substituição, transferência entre projetos.

Montagem de Reels com FFmpeg. Usos registrados: 2. Escopo proposto: global.

Condição / observação: Limite conhecido: descarta o áudio original dos clipes e não transcreve.

## Versão examinada
- Pasta: `C:\Users\USUARIO\.claude\skills\editor-video-claude`
- Versão declarada: não informada · impressão digital: `0cfed2ef97f5467a`
- 8 arquivos, 22 KB, 2 scripts

## Critérios
| # | Critério | Situação | Observação |
|---|---|---|---|
| 1 | Procedência e licença; versão fixada | sim | conteúdo próprio da skill, CC0 (README); versão fixada pela impressão digital da pasta (sem commit de origem) |
| 2 | Leitura de instruções e scripts | sim | dois scripts Python lidos; chamam só FFmpeg/FFprobe locais |
| 3 | Telemetria desligada | sim | nenhuma |
| 4 | Credenciais e permissões | sim | nenhuma |
| 5 | Sem auto-atualização / @latest | sim |  |
| 6 | Sem conflito com skill de projeto | sim |  |
| 7 | Teste com material fictício | sim | vídeo 360x640, 30 fps, 3,9 s, com som; recusou sobrescrever |
| 8 | Aprovação do usuário e reversão | sim | reversão: backup instalacoes-globais-20261205-011207.zip |

## Evidência
Pasta `evidencia/`.
