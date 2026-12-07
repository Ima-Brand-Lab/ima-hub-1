# Golden Baseline — configuração de referência

**O que é:** retrato, tirado em 05/12/2026, do ambiente que hoje produz as entregas. Dados em `10-Arquivo/baseline/` (o arquivo mais recente, com `.sha256`, marcado como somente leitura).
**O que não é:** a configuração exata de cada sessão antiga. O que se sabe das sessões vem das transcrições e está em `07-Base-de-Conhecimento/Cases/`.

## 1. Configuração atual (comprovada)
| Grupo | Conteúdo |
|---|---|
| Skills pessoais | 70 em `%USERPROFILE%\.claude\skills` |
| Skills da conta (sincronizadas) | 18 |
| Skills do Codex | 6 de sistema |
| Plugins da conta | 24, com versão e hash de cada um; `superpowers` e `remotion` desligados |
| Agentes pessoais do Claude | nenhum; os subagentes usados são os genéricos do aplicativo e os de plugins |
| MCPs | nenhum em `.claude.json`; 3 no Codex; os demais vêm de conectores da conta e de plugins (`MCP-REGISTRY.json`) |
| Instruções | `CLAUDE.md` global, `clickeria\INDICE-SKILLS.md` (hashes no retrato) |
| Ajustes | `skillOverrides` (24), plugins desligados, 1 variável de ambiente; modelo não fixado em `settings.json` |
| Ferramentas | Python 3.13.17, Node 26.13.1, npm 11.20.0, Git 2.56.0, FFmpeg 9.0.2, Photoshop, Illustrator, InDesign, After Effects, Premiere, Media Encoder (2026), Acrobat |
| Modelos vistos nas sessões deste PC | Opus 5.5, Sonnet 5.5, Haiku 5.5 |

## 2. O que mudou hoje em relação ao ambiente que fez os cases
Os cases foram feitos **antes** destas mudanças, todas autorizadas:
- `superpowers` desligado por padrão (a Ímã o teve disponível);
- plugin `remotion` 4.0.528 desligado (as skills pessoais 4.0.547 continuam);
- `web-design-guidelines` 1.0.0 → 1.1.0 (a revisão do site da Ímã usou a anterior).

Para reproduzir o ambiente anterior numa cópia isolada: `settings.antes-*.json` em `08-Homologacao/superpowers/` e `remotion/`, e `antes-1.0.0-*.zip` em `08-Homologacao/web-design-guidelines/`.

## 3. Combinações observadas nas entregas
| Case | Modelo | Competências com uso comprovado | Ferramentas | Agentes |
|---|---|---|---|---|
| Ímã (03–05/12) | Sonnet 5.5 (antes: Opus 5.5) | Taste (como critério), motion-design, frontend-design, web-design-guidelines, pptx; HyperFrames consultado | Python, Chrome sem janela, Node, FFmpeg, Illustrator, InDesign, Photoshop, Flow | sessões paralelas e subagentes |
| Toca do Leão (04/12) | Sonnet 5.5 | motion-design; método herdado da Ímã | mesmas | 1 subagente de pesquisa |
| Urban Garden (23/11–03/12) | Opus 5.5 | nenhuma skill na sessão principal; 1 uso de canvas-design em sessão auxiliar | Illustrator por JSX, Python, ChatGPT e Flow | 2 subagentes genéricos |
| Flex ON (05/12, ativo) | Sonnet 5.5 | frontend-design, motion-design, hyperframes | render local, Chrome | coordenador + subagentes |

Leitura: no Urban Garden a qualidade foi construída praticamente sem skills. O ativo a preservar é **método + ferramentas + direção humana**, tanto quanto as skills. Instalado não é usado; usado não prova causa.

## 4. Preservação
| Item | Estado |
|---|---|
| Backup das instalações globais | 2 ZIPs verificados em `10-Arquivo/backups/` (o mais novo: 05/12 02:15, somente leitura) |
| Manifesto com hashes (skills, plugins, instruções) | feito |
| Detectar alteração | `python 00-Gestao/tools/baseline.py --comparar` |
| **Fora desses ZIPs** | memórias, transcrições, projetos, fontes (correção de 05/12: as skills da conta **estão** nos ZIPs e o conteúdo dos plugins existe em `.claude\plugins\synced`) |
| Preservação permanente | `preservar.py`, ver `MIGRATION-PLAN.md` |
| Proteção | atributo somente leitura e SHA-256; no Drive isso evita acidente, não impede quem tem acesso |

## 5. Reprodução experimental
Só em cópia, em pasta ou perfil separado, com material fictício ou autorizado. Nunca no projeto original. Passos em `MIGRATION-PLAN.md`; comparação em `EVALS-PLAN.md`.
