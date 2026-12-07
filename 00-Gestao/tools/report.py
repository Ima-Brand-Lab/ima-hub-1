"""Gera INVENTORY-REPORT.md a partir do registro. Uso: python report.py"""
import collections, hashlib, json, re, sys, zipfile
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]
r = json.loads((HUB / "SKILLS-REGISTRY.json").read_text(encoding="utf-8"))
S, res, sm = r["skills"], r["recursos"], r["resumo"]
A = [s for s in S if s["escopo"] != "cache"]
C = collections.Counter
L = []
w = L.append


def table(head, rows):
    w("| " + " | ".join(head) + " |")
    w("|" + "---|" * len(head))
    for row in rows:
        w("| " + " | ".join(str(x).replace("|", "\\|") for x in row) + " |")
    w("")


def norm(t):
    return hashlib.sha256("\n".join(l.rstrip() for l in t.replace("\r\n", "\n").strip().split("\n")).encode()).hexdigest()[:16]


w("# Relatório de inventário — primeira entrega\n")
w(f"Gerado a partir de `SKILLS-REGISTRY.json` de {r['gerado_em']} (varredura {r['varredura_em']}). Somente leitura nas origens.\n")
w("## 1. Quantidades\n")
table(["Medida", "Valor"], [
    ["Arquivos SKILL.md encontrados (inclui ZIPs)", sm["copias_skill_md"]],
    ["Nomes únicos de skill", sm["skills_unicas"]],
    ["— só em cache/pasta de sessão de ferramentas (Antigravity, Codex tmp)", sm["somente_cache"]],
    ["**Acervo (sem cache)**", f"**{sm['acervo']}**"],
    ["Disponíveis globalmente no Claude", sm["disponiveis_global_claude"]],
    ["Instaladas só no Codex ou em outros agentes", sm["outros_agentes"]],
    ["Exclusivas de projetos", sm["somente_projeto"]],
    ["Dispersas (não instaladas)", sm["dispersas"]],
    ["Acervo com mais de uma cópia", sm["duplicadas"]],
    ["Acervo com versões divergentes", sm["divergentes"]],
    ["Outros recursos (não são skills)", sm["outros_recursos"]],
])
w("Contagem por nome normalizado. Muitas cópias duplicadas são espelhos do próprio app (o mesmo plugin em duas pastas).\n")
w("## 2. Localização\n")
loc = C()
for s in S:
    for c in s["copias"]:
        loc[c["origem"].split(":")[0]] += 1
table(["Origem", "Arquivos SKILL.md"], loc.most_common())
w("Principais lugares: `%USERPROFILE%\\.claude\\skills` (pessoais), `.claude\\plugins\\synced` e `AppData\\Local\\Claude-Data` (plugins), `.claude\\skills\\synced` (conta), `.agents\\skills`, `.codex`, `.gemini` (cache Antigravity), `H:\\Meu Drive\\@NEWW\\@AGÊNCIA DO RENZO\\PLACES_OS\\02_SKILLS`, `H:\\Meu Drive\\@NEWW\\AGENCY_OS` (ZIPs) e `I:\\Drives compartilhados\\…\\CRIAÇÃO`.\n")
w("## 3. Classificação (acervo)\n")
table(["Escopo", "Qtde"], C(s["escopo"] for s in A).most_common())
table(["Categoria (automática)", "Qtde"], C(s["categoria"] for s in A).most_common())
table(["Projeto", "Skills"], C(p for s in A for p in (s["projetos"] or [s["projeto"]])).most_common())
table(["Homologação", "Qtde"], C(s["status_homologacao"] for s in A).most_common())
w("Branding Lab: nenhum caminho com esse nome foi identificado nas raízes varridas.\n")
table(["Outros recursos", "Qtde"], C(x["tipo"] for x in res).most_common())
w("Parte de plugins, AGENTS.md e lockfiles vem de caches de ferramentas.\n")
w("## 4. Uso registrado (sessões locais do Claude Code)\n")
used = sorted([s for s in S if s["consumidores"]], key=lambda s: -sum(s["consumidores"].values()))
w(f"{r['resumo']['sessoes_lidas_para_uso']} arquivos de sessão lidos só para contar chamadas de skill. Uso fora dessas sessões não aparece.\n")
table(["Skill", "Chamadas", "Onde"], [[s["nome"], sum(s["consumidores"].values()), ", ".join(s["consumidores"])] for s in used])
w("## 5. Duplicidades e conflitos\n")
mine = [s for s in A if s["n_variantes"] > 1 and any(c["origem"] in ("claude-pessoal", "claude-chat-sincronizada", "projeto-instalada", "arquivo-de-projeto", "agents-cli-canonico") for c in s["copias"])]
w(f"### Divergências que envolvem skills suas ou de projeto ({len(mine)})\n")
table(["Skill", "Cópias", "Versões", "Fonte canônica provisória"], [[s["nome"], s["n_copias"], s["n_variantes"], "`" + s["caminho_original"] + "`"] for s in sorted(mine, key=lambda s: -s["n_variantes"])])
both = [s["nome"] for s in A if any("também em plugin" in c for c in s["conflitos"])]
w(f"### Mesmo nome como pessoal/conta e como plugin ({len(both)})\n")
w(", ".join(both) or "nenhum")
w("\n### Conflitos comportamentais\n")
table(["Grupo", "Membros presentes", "Nota"], [[g["grupo"], ", ".join(m for m in g["membros"] if any(s["id"] == "skill-" + m for s in A)), g["nota"]] for g in r["conflitos_comportamentais"]])
w("### Precedência\n\nNo Claude Code a skill pessoal prevalece sobre a de projeto com o mesmo nome (ver `COMPATIBILITY.md`).\n")
w("## 6. Potencialmente perdidas ou dispersas\n")
lost = [s for s in A if s["status_instalacao"] in ("dispersa-nao-instalada", "somente-em-pacote-ou-backup")]
table(["Skill", "Projeto", "Situação", "Onde"], [[s["nome"], s["projeto"], s["status_instalacao"], "`" + s["caminho_original"] + "`"] for s in sorted(lost, key=lambda s: (s["projeto"], s["nome"]))])
w("Também merecem decisão:\n")
w("- `PLACES_OS\\02_SKILLS`: playbooks fora de pasta carregada (não ativam sozinhos, por desenho: `autoload: false`).")
w("- `AGENCY_OS_CONSOLIDADO_V2_v0_1.zip`: 275 SKILL.md compactados; conferir o que só existe ali.")
w("- Metodologias que não são skills (Renzo Operador Criativo, Agency OS, Places OS): listadas em `07-Base-de-Conhecimento/INDEX.md`.")
w("- ZIPs maiores que 150 MB não foram abertos: " + ", ".join("`" + z["caminho"] + "`" for z in r["pacotes_zip"] if "150 MB" in z["erro"]) + ".")
w("\n## 7. Dez repositórios candidatos (quarentena, análise estática por amostragem)\n")
table(["Repositório", "Commit", "Tag", "Licença", "Risco", "Recomendação"], [[x["repo"], x["commit"][:12], x.get("tag") or "—", x["licenca"], x["nivel_risco"], x["recomendacao"]] for x in r["repositorios_candidatos"]])
for x in r["repositorios_candidatos"]:
    w(f"### {x['repo']}\n{x['resumo']}\n")
    w("- Riscos: " + "; ".join(x["riscos"]))
    w("- Hooks: " + ("; ".join(x["hooks"]) or "nenhum encontrado"))
    w("- Telemetria: " + x["telemetria"] + " · Credenciais: " + x["credenciais"])
    w("- Decisão sugerida: " + x["justificativa"])
    cmpl = []
    with zipfile.ZipFile(HUB / x["zip"]) as zf:
        for i in zf.infolist():
            if i.filename.rsplit("/", 1)[-1] != "SKILL.md":
                continue
            t = zf.read(i).decode("utf-8-sig", "replace")
            n = re.search(r"^name:\s*[\"']?([^\"'\r\n]+)", t, re.M)
            if not n:
                continue
            key = re.sub(r"[^a-z0-9]+", "-", n.group(1).strip().lower()).strip("-")
            s = next((s for s in A if s["id"] == "skill-" + key), None)
            if s:
                same = norm(t) in {v["md_hash"] for v in s["variantes"]}
                cmpl.append((n.group(1).strip(), same))
    if cmpl:
        eq = sorted({n for n, same in cmpl if same})
        df = sorted({n for n, same in cmpl if not same} - set(eq))
        w(f"- Comparação por hash do SKILL.md com o acervo — idênticas: {', '.join(eq) or 'nenhuma'}; diferentes: {', '.join(df) or 'nenhuma'}")
    w("- Relação com o acervo: " + x["comparacao"] + "\n")
w("## 8–10. Estrutura, catálogo, painel e planos\n")
w("Estrutura 00–11 criada; catálogo em `SKILLS-REGISTRY.json` e `INDEX.md` por pasta; painel em `PAINEL.html`; ver `DEPLOYMENT-PLAN.md`.\n")
w("## 11. Limitações\n")
table(["Raiz", "Ambiente", "Pastas", "Achados", "Negadas", "Parcial"], [[c["raiz"], c["ambiente"], c["diretorios"], c["achados"], c["n_negados"], "sim" if c["truncado"] else "não"] for c in r["cobertura"]])
for t in [
    "Perfil `Yara Ayumi`: acesso negado; não contornado.",
    "Servidor `Z:` (`\\\\192.168.18.4\\2025`): não acessível a partir desta sessão; não inventariado.",
    "`D:\\Recovery`: acesso negado.",
    "`D:\\PLACES_HOMOLOG` e perfil `places_homolog`: só listagem/varredura de marcadores; nenhum SKILL.md encontrado; nada alterado. A varredura do perfil não entra em AppData.",
    "`C:\\` não foi varrido por inteiro: só perfil do usuário, dados do Claude e `C:\\lp_work`. Em AppData, apenas as pastas do Claude.",
    "Drives G:, H:, I: até 9 níveis de profundidade; arquivos fora disso não aparecem.",
    "Ignorados: node_modules, venvs, caches de sistema, pastas de jogos, `sessions` e `scratch-workspaces`.",
    "Skills que existem só na conta claude.ai ou em conversas de chat, sem arquivo local, não são visíveis.",
    "Licença, categoria, sinais de risco e projeto são inferidos automaticamente; revisar antes de decidir.",
    "Repositórios grandes foram auditados por amostragem; Go, Rust e TypeScript não foram revisados linha a linha.",
]:
    w("- " + t)
w("\n## 12. Backup e rollback\n\nVer `ROLLBACK-PLAN.md`. Backup das instalações globais gravado em 2026-12-05: `10-Arquivo/backups/instalacoes-globais-20261205-011207.zip`.\n")
(HUB / "INVENTORY-REPORT.md").write_text("\n".join(L), encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")
print("divergentes suas:", len(mine), [s["nome"] for s in mine][:40])
print("ambos:", len(both), both[:40])
print("dispersas:", [(s["nome"], s["projeto"]) for s in lost])
txt = "\n".join(L)
for x in r["repositorios_candidatos"]:
    seg = txt.split("### " + x["repo"] + "\n")[1].split("\n### ")[0]
    print(x["repo"], [l[:300] for l in seg.split("\n") if l.startswith("- Comparação")])
