# Audiovisual: o que cada tecnologia faz melhor

Data: 05/12/2026. **Não é homologação comparativa:** nenhuma tarefa igual foi feita nas diferentes ferramentas. Nada aqui autoriza substituir ferramenta ou método em uso. A comparação medida é a suíte E5 (`../EVALS-PLAN.md`).

Base: **U** = usada em projeto com evidência · **T** = testada isoladamente com material fictício · **D** = só documentação ou leitura de código · **H** = hipótese.

## Inventário
| Tecnologia | Base | Onde apareceu | Estado | Custo e licença |
|---|---|---|---|---|
| Motor próprio (HTML + Chrome sem janela + FFmpeg) | U | Ímã, Toca do Leão, Flex ON R01 | utilizado, não homologado como produto | sem custo extra; scripts vivem nos projetos |
| FFmpeg 9.0.2 (+ skill `editor-video-claude`) | U, T | quase todas as entregas | skill homologada (preliminar) | livre; conferir licença da compilação antes de redistribuir |
| HyperFrames 0.10.2 | U, T | BeLi, Vistta JK, Flex ON, testes de 05/12 | parcial, **não homologado** | Apache-2.0; serviços HeyGen são pagos |
| Remotion 4.0.547 | U, T | vídeo habitação Portugal; teste de 05/12 | testado, aguardando decisão | licença para empresa **por confirmar** |
| Illustrator, Photoshop, InDesign 2026 | U | Ímã, Toca, Urban Garden | utilizados por script | assinatura Adobe |
| After Effects, Premiere, Media Encoder 2026 | D | instalados; sem uso comprovado | não avaliados | assinatura Adobe |
| Google Flow (imagem e vídeo generativos) | U | Ímã x Mapila, Flex ON | utilizado, login manual | conta; termos de uso não verificados |
| Whisper (transcrição local) | U | vídeo habitação Portugal | em investigação | `faster_whisper` presente; modelos não inventariados |
| `motion-design` (planejamento) | U, T | Ímã, Toca, Flex ON | homologada só para planejar | não redistribuir |
| VoiceStudio, ViewMax | D | candidatos | em investigação | ver fichas |

## Vantagem por demanda
| Demanda | Primeira opção hoje | Por quê | Base | Alternativa a comparar |
|---|---|---|---|---|
| Cortar, juntar, converter, legendar queimado, conferir arquivo | FFmpeg | direto, rápido, verificável com `ffprobe` | U, T | nenhuma necessária |
| Filme de marca e motion a partir das formas da marca | motor próprio | controle total; já aprovado em motion da Ímã | U | HyperFrames, After Effects |
| Peça com muitos efeitos, transições, legendas ou gráficos prontos | HyperFrames | cerca de 450 blocos em código; verificação de layout, contraste e área segura de TikTok/Shorts | T (verificação), D (blocos) | Remotion |
| Séries com dados variáveis, componentes React, template reutilizável | Remotion | composição em React com parâmetros | D, H | HyperFrames com variáveis; motor próprio |
| Acabamento profissional, composição, tracking, entrega para outro editor abrir | After Effects / Premiere | formato nativo de mercado | H (não usados aqui) | — |
| Peças estáticas e editáveis | Illustrator / InDesign por script | método comprovado nos cases | U | fora do escopo de vídeo |
| Imagem ou clipe que não existe | geração (Flow) | única via de geração usada | U | `media-use`/HeyGen (pago), Runway (não autenticado) |
| Transcrever e legendar | Whisper local | sem envio para fora | U | `hyperframes transcribe` |
| Planejar ritmo e mapa de tempos | `motion-design` | antes de qualquer ferramenta | U, T | — |

## Cuidados que mudam a escolha
- Filme da Flex ON R01 reprovado por "parecer slides": ferramenta que anima caixas de HTML não resolve direção de arte.
- No HyperFrames, fonte de sistema é trocada por fonte aberta baixada da internet; fonte de marca precisa ser declarada como arquivo local.
- No Remotion, não expor o Studio à rede (biblioteca `ws`).
- Plugins pagos não autenticados (Runway, Creative Claw e outros) não foram avaliados.

## Como decidir de verdade (suíte E5, não executada)
Mesmo roteiro de 15 s, material fictício, três braços (motor próprio, HyperFrames, Remotion): tempo, tokens, intervenções humanas, fidelidade de marca, repetibilidade do render, editabilidade e nota criativa cega. Consome tokens; exige autorização.
