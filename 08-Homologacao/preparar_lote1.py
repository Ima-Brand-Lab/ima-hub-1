"""Gera as fichas do lote 1 de homologacao (skills em uso). NAO homologa nem instala nada.

Argumentos: pasta do teste das skills de texto, pasta do teste do editor de video, json da leitura estatica.
Escreve somente dentro de 08-Homologacao.
"""
import json, shutil, sys
from pathlib import Path

HERE = Path(__file__).parent
HUB = HERE.parent
texto, video, scanf = (Path(a) for a in sys.argv[1:4])
reg = {s["nome"]: s for s in json.loads((HUB / "SKILLS-REGISTRY.json").read_text(encoding="utf-8"))["skills"]}
scan = {s["nome"]: s for s in json.loads(scanf.read_text(encoding="utf-8"))}

OK, RES, PEND, NAO = "sim", "com ressalva", "pendente", "não"
APROVAR, RESSALVA, TESTE, CONTA, BARRADA = ("proposta-aprovar", "proposta-aprovar-com-ressalva", "falta-teste",
                                             "gerenciada-pela-anthropic", "proposta-nao-aprovar")
TITULO = {APROVAR: "Recomendo homologar", RESSALVA: "Recomendo homologar com condição",
          TESTE: "Ainda falta teste", CONTA: "Só referenciar (a Anthropic controla a versão)",
          BARRADA: "Não homologar como está"}
CRIT = ["Procedência e licença; versão fixada", "Leitura de instruções e scripts", "Telemetria desligada",
        "Credenciais e permissões", "Sem auto-atualização / @latest", "Sem conflito com skill de projeto",
        "Teste com material fictício", "Aprovação do usuário e reversão"]
HASH = "versão fixada pela impressão digital da pasta (sem commit de origem)"

# nome: (decisao, escopo, [7 notas na ordem de CRIT], resumo, condicao, evidencias)
S = {
 "web-design-guidelines": (APROVAR, "global", [(OK, "Vercel; regras fixadas no commit 434b7f9; MIT no repositório de origem das regras"), (OK, "só texto"), (OK, "nenhuma"), (OK, "nenhuma"), (OK, "usa o arquivo local"), (OK, ""), (OK, "9 de 9 defeitos semeados apontados")],
   "Revisão de interface; atualizada e conferida hoje.", "Atualizar as regras só a pedido.", ["web-design-guidelines.md", "pagina-ficticia.html"]),
 "frontend-design": (APROVAR, "global", [(OK, "anthropics/skills (registrado em .agents/.skill-lock.json); Apache 2.0"), (OK, "só texto"), (OK, "nenhuma"), (OK, "nenhuma"), (OK, ""), (OK, ""), (OK, "página criada sem recursos externos; teclado e 375 px não verificados")],
   "Direção visual de interfaces.", "Usar uma direção de arte principal por trabalho (concorre com outras skills de design).", ["frontend-design.html", "frontend-design.md", "frontend-design.png", "frontend-design-estreito.png"]),
 "editor-video-claude": (APROVAR, "global", [(OK, "conteúdo próprio da skill, CC0 (README); " + HASH), (OK, "dois scripts Python lidos; chamam só FFmpeg/FFprobe locais"), (OK, "nenhuma"), (OK, "nenhuma"), (OK, ""), (OK, ""), (OK, "vídeo 360x640, 30 fps, 3,9 s, com som; recusou sobrescrever")],
   "Montagem de Reels com FFmpeg.", "Limite conhecido: descarta o áudio original dos clipes e não transcreve.", ["log.txt", "roteiro.json", "quadros.png", "resultado.mp4"]),
 "image-generation": (APROVAR, "especializada", [(OK, "github.com/ahmedraza28/image-generation-skill; MIT; plugin 1.0.0; " + HASH), (OK, "um único arquivo de texto"), (OK, "nenhuma"), (OK, "nenhuma"), (RES, "plugin gerenciado pela conta; a versão pode mudar pelo diretório"), (OK, ""), (OK, "prompt escrito; nenhuma imagem gerada, qualidade no modelo não testada")],
   "Escrita de prompts de imagem.", "Gerar imagem continua exigindo pedido explícito (é pago).", ["image-generation.md"]),
 "places-entregaveis-projeto": (APROVAR, "especializada (Places)", [(OK, "competência própria; " + HASH), (OK, "só texto"), (OK, "nenhuma"), (OK, "nenhuma"), (OK, ""), (OK, ""), (RES, "convenção e versionamento seguidos, v1 preservada; present_files indisponível; ClickUp não testado")],
   "Organização de entregáveis.", "Manda aplicar sem pedir confirmação: usar só em projetos da Places.", ["places-teste"]),
 "canvas-design": (RESSALVA, "especializada", [(OK, "Apache 2.0 (LICENSE.txt); " + HASH), (OK, "texto e fontes"), (OK, "nenhuma"), (OK, "nenhuma"), (OK, ""), (OK, ""), (RES, "pôster criado com Pillow e fontes incluídas")],
   "Peças gráficas estáticas.", "O texto manda baixar fontes quando precisar: só com autorização.", ["canvas-design.md", "canvas-design.png", "canvas-design.py"]),
 "motion-design": (RESSALVA, "especializada", [(RES, "SOURCES.md declara skill original do Open Design; a pasta não traz licença; " + HASH), (OK, "só texto"), (OK, "nenhuma"), (OK, "nenhuma"), (OK, ""), (OK, ""), (RES, "só o planejamento (beat map) foi testado")],
   "Planejamento de motion.", "Homologar apenas para planejamento e não redistribuir até confirmar a licença. Comandos do host Open Design não verificados.", ["motion-design.md"]),
 "remotion-best-practices": (TESTE, "global", [(OK, "remotion-dev/skills (registrado em .agents/.skill-lock.json); termos de licença do Remotion se aplicam ao uso"), (RES, "leitura por busca e amostragem"), (RES, "o render do Remotion documenta telemetria; não verificada"), (OK, "chaves de mapas só quando a técnica pede"), (RES, "criar projeto novo usa npx create-video@latest"), (OK, ""), (PEND, "exige instalar pacotes num projeto descartável")],
   "Vídeo em código.", "Confirmar se a licença do Remotion para empresas se aplica à agência.", []),
 "pptx": (CONTA, "global", [(OK, "usar a versão da conta como oficial (decisão da análise de divergências)"), (RES, "scripts locais; leitura por busca"), (OK, "nenhum sinal"), (OK, "nenhum sinal"), (RES, "a conta atualiza sozinha"), (OK, ""), (PEND, "não testada nesta rodada")],
   "Apresentações.", "A cópia pessoal fica como legado; não apagar.", []),
 "built-in-browser": (CONTA, "global", [(RES, "Anthropic, licença proprietária"), (OK, "só texto"), (OK, "nenhuma na skill"), (OK, ""), (NAO, "atualizada pela conta"), (OK, ""), (PEND, "não se aplica")],
   "Instruções do navegador interno.", "Não copiar nem redistribuir.", []),
 "chrome-browser": (CONTA, "global", [(RES, "Anthropic, licença proprietária"), (OK, "só texto"), (OK, "nenhuma na skill"), (OK, ""), (NAO, "atualizada pela conta"), (OK, ""), (PEND, "não se aplica")],
   "Instruções do Claude in Chrome.", "Não copiar nem redistribuir.", []),
 "computer-use": (CONTA, "global", [(RES, "Anthropic, licença proprietária"), (OK, "só texto"), (OK, "nenhuma na skill"), (OK, ""), (NAO, "atualizada pela conta"), (OK, ""), (PEND, "não se aplica")],
   "Instruções de controle do computador.", "Não copiar nem redistribuir.", []),
 "hyperframes": (BARRADA, "global", [(RES, "HeyGen; a pasta não traz licença"), (RES, "leitura por busca e amostragem"), (NAO, "manda enviar um aviso de uso a cada início (ligado à conta se houver login); variáveis de desligamento não definidas neste PC"), (RES, "ver media-use"), (NAO, "instalação avulsa executa a versão mais nova publicada no npm"), (OK, ""), (PEND, "")],
   "Vídeo a partir de HTML.", "Caminho para homologar: desligar a telemetria (HYPERFRAMES_NO_TELEMETRY=1) e fixar a versão (instalação como plugin).", []),
 "media-use": (BARRADA, "global", [(RES, "HeyGen; a pasta não traz licença"), (RES, "81 scripts; leitura por busca e amostragem"), (NAO, "mesmo aviso de uso do hyperframes"), (NAO, "lê a credencial salva da HeyGen e chaves de serviços; usa APIs que podem ser pagas"), (NAO, "mesma execução da versão mais nova do npm"), (OK, ""), (PEND, "")],
   "Mídia para vídeos.", "Mesmo caminho do hyperframes, mais regra explícita para geração paga.", []),
 "design-taste-frontend": (BARRADA, "global", [(NAO, "origem e licença não encontradas"), (RES, "153 scripts; leitura por busca e amostragem"), (RES, "nenhum envio identificado; não comprovado"), (RES, "registra um gancho que roda Node ao encerrar cada resposta (limite de 10 min) e pode impedir o encerramento"), (OK, "nenhum sinal"), (RES, "o gancho pode executar uma cópia do gate.mjs que esteja dentro da pasta do projeto"), (PEND, "")],
   "Construção de sites.", "Caminho para homologar: identificar origem e licença e decidir se o gancho é aceitável.", []),
}

assert set(S) == set(scan), set(S) ^ set(scan)
status, rows = {}, []
for nome, (dec, escopo, notas, resumo, cond, evid) in S.items():
    s, c = reg[nome], scan[nome]
    d = HERE / nome
    d.mkdir(exist_ok=True)
    src = video if nome == "editor-video-claude" else texto
    for e in evid:
        (d / "evidencia").mkdir(exist_ok=True)
        if (src / e).is_dir():
            shutil.copytree(src / e, d / "evidencia" / e, dirs_exist_ok=True)
        else:
            shutil.copyfile(src / e, d / "evidencia" / e)
    notas = notas + [(PEND, "reversão: backup instalacoes-globais-20261205-011207.zip" if "synced" not in c["dir"] and "plugins" not in c["dir"] else "reversão: desligar a skill nas configurações")]
    L = [f"# {nome}", "", f"**Estado: PREPARADA, aguardando aprovação. Não homologada.** Proposta: **{TITULO[dec]}**.", "",
         f"{resumo} Usos registrados: {c['usos']}. Escopo proposto: {escopo}.", "",
         f"Condição / observação: {cond}", "", "## Versão examinada",
         f"- Pasta: `{c['dir']}`", f"- Versão declarada: {c['versao']} · impressão digital: `{c['tree']}`",
         f"- {c['arquivos']} arquivos, {c['kb']} KB, {len(c['scripts'])} scripts", "", "## Critérios",
         "| # | Critério | Situação | Observação |", "|---|---|---|---|"]
    L += [f"| {i} | {k} | {v[0]} | {v[1]} |" for i, (k, v) in enumerate(zip(CRIT, notas), 1)]
    if evid:
        L += ["", "## Evidência", "Pasta `evidencia/`." + ("" if nome == "editor-video-claude" else " Teste feito por um agente separado; relatório em `../lote-1/RESULTADOS-TESTES.md`.")]
    (d / "HOMOLOGACAO.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    status[nome] = {"estado": dec, "evidencia": f"08-Homologacao/{nome}/HOMOLOGACAO.md"}
    rows.append((dec, nome, c["usos"], escopo, resumo, cond))

lote = HERE / "lote-1"
lote.mkdir(exist_ok=True)
shutil.copyfile(texto / "RESULTADOS.md", lote / "RESULTADOS-TESTES.md")
(HERE / "status.json").write_text(json.dumps(status, ensure_ascii=False, indent=1), encoding="utf-8")
P = ["# Lote 1: as 15 skills em uso", "", "**Estado: proposta preparada. Nada foi homologado, instalado ou alterado fora do Hub.**", "",
     "Base: leitura estática (nas skills grandes, por busca e amostragem) e testes com material fictício. Critérios em `SECURITY-POLICY.md`."]
for dec in (APROVAR, RESSALVA, TESTE, CONTA, BARRADA):
    g = [r for r in rows if r[0] == dec]
    P += ["", f"## {TITULO[dec]} ({len(g)})", "| Skill | Usos | Escopo | Para quê | Condição / observação |", "|---|---|---|---|---|"]
    P += [f"| [{n}](../{n}/HOMOLOGACAO.md) | {u} | {e} | {r} | {co} |" for _, n, u, e, r, co in g]
P += ["", "## O que a aprovação faz", "Marca como `homologada` apenas os dois primeiros grupos (7 skills), registrando versão e condições no Hub. Não altera nenhuma instalação.",
      "", "## O que fica para decisão separada", "Qualquer ajuste em `hyperframes`, `media-use` ou `design-taste-frontend` muda a configuração global e exige autorização própria. Elas continuam instaladas como estão."]
(lote / "PROPOSTA.md").write_text("\n".join(P) + "\n", encoding="utf-8")


def sub(f, old, new):
    p = HUB / f
    t = p.read_text(encoding="utf-8")
    assert old in t, (f, old)
    p.write_text(t.replace(old, new, 1), encoding="utf-8")


sub("00-Gestao/tools/build.py", "        fm = can[\"fm\"]\n        manual",
    "        if key in PROPOSTAS and installed:\n            hs, ev = PROPOSTAS[key][\"estado\"], PROPOSTAS[key][\"evidencia\"]\n        fm = can[\"fm\"]\n        manual")
sub("00-Gestao/tools/build.py", "    out = []\n    for key, cs in sorted(byname.items()):",
    "    sp = HUB / \"08-Homologacao\" / \"status.json\"\n    PROPOSTAS = json.loads(sp.read_text(encoding=\"utf-8\")) if sp.exists() else {}\n    out = []\n    for key, cs in sorted(byname.items()):")
sub("CHANGELOG.md", "## 0.4.0", "## 0.5.0 — 2026-12-05\n- Lote 1 de homologação preparado (15 skills em uso): fichas, evidências e proposta em `08-Homologacao/lote-1/`. Nada homologado ainda.\n\n## 0.4.0")
sub("HANDOFF.md", "Próximo: homologar as skills em uso.", "Lote 1 de homologação preparado (`08-Homologacao/lote-1/PROPOSTA.md`); aguardando aprovação das 7 recomendadas.")
sub("08-Homologacao/README.md", "Submissões de projetos", "Lote em análise: `lote-1/PROPOSTA.md`. Submissões de projetos")
for dec in (APROVAR, RESSALVA, TESTE, CONTA, BARRADA):
    print(dec, [r[1] for r in rows if r[0] == dec])
