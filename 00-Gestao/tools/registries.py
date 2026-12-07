"""Consolida os registros mestre (tecnologias, MCP, agentes, cases) e o backlog.

Fontes canonicas (editar nelas, nunca nos arquivos gerados):
  00-Gestao/data/tecnologias_*.json   tecnologias e capacidades
  00-Gestao/data/cases/*.json         cases
  00-Gestao/data/places_os.json       agentes e capacidades do Places OS
  00-Gestao/data/tres_skills.json     investigacao das tres skills
  00-Gestao/data/backlog.json         backlog tecnologico
  10-Arquivo/baseline/*.json          retrato do ambiente (baseline.py)
Das sessoes so saem nomes de ferramentas e contagens.
"""
import collections, json, os, re, sys, time
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]
DATA = HUB / "00-Gestao" / "data"
H = Path(os.environ["USERPROFILE"])
NOW = time.strftime("%Y-%m-%dT%H:%M:%S")
ORDEM = ["descoberta", "documentada", "em-investigacao", "disponivel", "instalada", "utilizada-com-evidencias",
         "testada", "funcionalmente-homologada", "aprovada-para-distribuicao", "em-revisao", "arquivada"]
ALIAS = {"skill-frontend-design": "frontend-design", "skill-motion-design": "motion-design", "skill-hyperframes": "hyperframes",
         "skill-canvas-design": "canvas-design", "render-local-node-chrome-ffmpeg": "chrome-headless",
         "design-taste-frontend": "taste-skill"}
PROJETOS = {"flex-on": "Flex ON", "urban-garden": "Urban Garden", "ima": "Ímã Brand Lab", "toque-leao": "Toca do Leão"}
SERVIDORES = {"c7eac455-7eb4-46e0-ac71-7424656b95fc": "Google Drive", "e0816908-7d4c-477a-85c7-45db14eb6e19": "ClickUp",
              "208a0d6f-690c-447c-8c94-6e900ac2a16c": "Gmail", "dd0514da-c780-4d7a-bd4c-4924a5d874a0": "Meta Ads",
              "1a59c906-04da-521d-bda7-7f71b9f9e01c": "Claude Docs", "Claude_Browser": "Navegador interno",
              "claude-in-chrome": "Claude in Chrome", "computer-use": "Controle do computador"}


def load(p, default):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as e:
        if Path(p).exists():
            print("AVISO: nao li", p, e, file=sys.stderr)
        return default


def dump(name, obj):
    (HUB / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")


def estado(e):
    e = str(e).replace("utilizadas-com", "utilizada-com").replace("utilizada-com", "utilizada-com")
    e = {"utilizada-com-evidencias": "utilizada-com-evidencias"}.get(e, e)
    return e if e in ORDEM else "descoberta"


def technologies():
    homolog = load(HUB / "08-Homologacao" / "HOMOLOGACOES.json", {})
    hom = {h["nome"]: h for h in homolog.get("homologadas", [])}
    out = {}
    for f in sorted(DATA.glob("tecnologias_*.json")):
        for t in load(f, []):
            k = ALIAS.get(t["id"], t["id"])
            t = dict(t, id=k, estado=estado(t.get("estado")), fontes_do_registro=[f.name])
            if k not in out:
                out[k] = t
                continue
            o = out[k]
            for c in ("referencias", "dependencias", "evidencias", "aplicacoes", "projetos_beneficiados"):
                o[c] = list(dict.fromkeys((o.get(c) or []) + (t.get(c) or [])))
            o["fontes_do_registro"] += t["fontes_do_registro"]
            if ORDEM.index(t["estado"]) > ORDEM.index(o["estado"]) and t["estado"] not in ("em-revisao", "arquivada"):
                o["estado"] = t["estado"]
            if t.get("avaliacao_seguranca") == "risco-identificado":
                o["avaliacao_seguranca"] = "risco-identificado"
    for k, t in out.items():
        if k in hom:
            h = hom[k]
            t.update(estado="funcionalmente-homologada", homologacao=h["evidencia"], condicao=h["condicao"])
    for k, h in hom.items():
        if k not in out:
            out[k] = {"id": k, "nome": k, "categoria": "2-competencias", "definicao": "Skill", "finalidade": h["comportamento_avaliado"],
                      "estado": "funcionalmente-homologada", "evidencias": [h["evidencia"]], "escopo": h["escopo"], "restricoes": h["condicao"],
                      "projetos_beneficiados": [], "avaliacao_seguranca": "leitura-por-amostragem", "fontes_do_registro": ["HOMOLOGACOES.json"]}
    for s in load(DATA / "tres_skills.json", {}).get("skills", []):
        k = ALIAS.get(s["nome"], s["nome"])
        t = out.setdefault(k, {"id": k, "nome": s["nome"], "categoria": "2-competencias", "estado": "instalada", "fontes_do_registro": []})
        t["avaliacao_seguranca"] = "risco-identificado" if s.get("riscos") else t.get("avaliacao_seguranca", "nao-avaliada")
        t["investigacao"] = "08-Homologacao/investigacao-3-skills/RELATORIO.md"
        t["recomendacao"] = s.get("recomendacao", "")
    for t in out.values():
        t["projetos_beneficiados"] = list(dict.fromkeys(PROJETOS.get(p, p) for p in t.get("projetos_beneficiados") or []))
    return sorted(out.values(), key=lambda t: (str(t.get("categoria")), t["nome"].lower()))


def tool_use():
    use = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for d in (H / ".claude" / "projects").iterdir():
        for f in d.rglob("*.jsonl"):
            for line in f.open(encoding="utf-8", errors="replace"):
                if '"tool_use"' not in line or "mcp__" not in line:
                    continue
                try:
                    j = json.loads(line)
                except ValueError:
                    continue
                if j.get("type") != "assistant":
                    continue
                for c in (j.get("message") or {}).get("content") or []:
                    if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("name", "").startswith("mcp__"):
                        _, srv, tool = (c["name"].split("__", 2) + [""])[:3]
                        use[srv][tool][d.name] += 1
    return use


def mcps(base):
    out = {}
    for m in base.get("mcp_declarados_no_inventario", []):
        e = out.setdefault(m["nome"], {"nome": m["nome"], "declarado_em": [], "transporte": m.get("transporte"), "hosts": [], "comandos": []})
        e["declarado_em"].append(m.get("origem"))
        for k, v in (("hosts", m.get("host")), ("comandos", m.get("comando"))):
            if v and v not in e[k]:
                e[k].append(v)
    for srv, tools in tool_use().items():
        if srv.startswith("ccd_") or srv in ("visualize", "terminal"):
            tipo = "nativo do aplicativo Claude"
        else:
            tipo = "conector ou extensão"
        nome = SERVIDORES.get(srv, srv)
        e = out.setdefault(nome, {"nome": nome, "declarado_em": [], "transporte": "gerido pela conta/aplicativo", "hosts": [], "comandos": []})
        pastas = collections.Counter()
        for c in tools.values():
            pastas.update(c)
        e.update(id_na_sessao=srv, tipo=tipo, chamadas=sum(pastas.values()),
                 ferramentas_usadas={t: sum(c.values()) for t, c in sorted(tools.items())},
                 sessoes_por_pasta=dict(pastas.most_common(12)))
    for e in out.values():
        e["estado"] = "utilizada-com-evidencias" if e.get("chamadas") else "disponivel"
        e["autenticacao"] = "não inspecionada; refazer o login em outra conta ou computador"
        e["permissoes"] = "controladas pelo modo de permissão do aplicativo e do serviço; não inspecionadas"
    for t in out.values():
        t["projetos_beneficiados"] = list(dict.fromkeys(PROJETOS.get(p, p) for p in t.get("projetos_beneficiados") or []))
    return sorted(out.values(), key=lambda e: (-e.get("chamadas", 0), e["nome"]))


def agents(base, reg):
    out = []
    p = load(DATA / "places_os.json", {})
    for a in p.get("agentes", []):
        out.append({"nome": a["nome"], "sistema": "Places OS", "funcao": a.get("funcao", ""), "evidencia": a.get("evidencia", ""),
                    "competencias_recomendadas_pelo_hub": a.get("competencias_recomendadas", []), "autoridade": "Places OS; o Hub só recomenda"})
    for pl in base.get("plugins_da_conta", []):
        desligado = any(k.split("@")[0] == pl["nome"] and v is False for k, v in base["configuracao"]["enabledPlugins"].items())
        for a in pl.get("agentes", []):
            out.append({"nome": f"{pl['nome']}:{a}", "sistema": "plugin da conta Claude", "funcao": "", "evidencia": "manifesto do plugin",
                        "estado": "plugin desligado" if desligado else "disponível"})
    for r in reg.get("recursos", []):
        if r["tipo"] == "agente" and r.get("projeto") not in ("Global", "Places OS", None):
            out.append({"nome": r["nome"], "sistema": r["projeto"], "funcao": r.get("descricao", "")[:200], "evidencia": r["caminho"],
                        "estado": "definição encontrada; execução não comprovada"})
    uso = {k: v["subagentes_disparados"] for k, v in base.get("sessoes_por_pasta", {}).items() if v["subagentes_disparados"]}
    return {"agentes": out, "subagentes_disparados_por_pasta_de_sessao": dict(sorted(uso.items(), key=lambda x: -x[1])),
            "agentes_pessoais_do_claude": base.get("agentes_pessoais", [])}


def backlog_md(items):
    L = ["# Backlog tecnológico", "", "Gerado de `00-Gestao/data/backlog.json` (editar lá). Estar aqui **não** autoriza instalar.", ""]
    for pr in ("P1", "P2", "P3"):
        g = [i for i in items if i["prioridade"] == pr]
        L += [f"## {pr} ({len(g)})", "| Item | Impacto | Maturidade | Próximo passo | Precisa de autorização |", "|---|---|---|---|---|"]
        L += [f"| {i['item']} | {i['impacto']} | {i['maturidade']} | {i['proximo']} | {i['autorizacao']} |" for i in g]
        L.append("")
    (HUB / "TECHNOLOGY-BACKLOG.md").write_text("\n".join(L), encoding="utf-8")


def main():
    bases = sorted((HUB / "10-Arquivo" / "baseline").glob("baseline-*.json"))
    base = load(bases[-1], {}) if bases else {}
    reg = load(HUB / "SKILLS-REGISTRY.json", {})
    tec = technologies()
    cases = [load(f, {}) for f in sorted((DATA / "cases").glob("*.json"))]
    cases.sort(key=lambda c: str(c.get("prioridade")))
    mc, ag = mcps(base), agents(base, reg)
    head = {"gerado_em": NOW, "gerado_por": "00-Gestao/tools/registries.py (não editar à mão)"}
    dump("TECHNOLOGY-REGISTRY.json", dict(head, estados_possiveis=ORDEM, tecnologias=tec))
    dump("MCP-REGISTRY.json", dict(head, servidores=mc))
    dump("AGENT-REGISTRY.json", dict(head, **ag))
    dump("CASE-REGISTRY.json", dict(head, cases=cases))
    backlog_md(load(DATA / "backlog.json", []))
    print("tecnologias", len(tec), dict(collections.Counter(t["estado"] for t in tec)))
    print("risco identificado:", [t["id"] for t in tec if t.get("avaliacao_seguranca") == "risco-identificado"])
    print("mcp", len(mc), "usados", sum(bool(m.get("chamadas")) for m in mc))
    print("agentes", len(ag["agentes"]), collections.Counter(a["sistema"] for a in ag["agentes"]).most_common(6))
    print("cases", [c.get("id") for c in cases])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
