"""Compara as versoes divergentes (somente leitura nas origens).

Grava 00-Gestao/data/divergencias.json (metricas) e, fora do Hub, os diffs na pasta
indicada em --diffs (nao sao guardados no Hub: podem conter conteudo de projeto).
"""
import argparse, collections, difflib, hashlib, json, os, re, sys, time, zipfile
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]
MINE = ("claude-pessoal", "claude-chat-sincronizada", "projeto-instalada", "arquivo-de-projeto", "agents-cli-canonico")
OLD = ("pacote-compactado", "backup")


def read_md(p):
    try:
        if "::" in p:
            z, inner = p.split("::", 1)
            with zipfile.ZipFile(z) as zf:
                names = {n.replace("/", "\\"): n for n in zf.namelist()}
                return zf.read(names[inner]).decode("utf-8-sig", "replace")
        return Path(p).read_text(encoding="utf-8-sig", errors="replace")
    except (OSError, KeyError, zipfile.BadZipFile):
        return None


def split(t):
    t = t.replace("\r\n", "\n")
    m = re.match(r"\s*---\n(.*?)\n---\s*\n?", t, re.S)
    return (m.group(1), t[m.end():]) if m else ("", t)


def squash(t):
    return re.sub(r"\s+", " ", t).strip()


def lines(t):
    return [l.rstrip() for l in t.strip().split("\n") if l.strip()]


def meta(copy):
    p = copy["caminho"].split("::")[0]
    try:
        d = time.strftime("%Y-%m-%d", time.localtime(os.path.getmtime(p)))
    except OSError:
        d = "?"
    return {"origem": copy["origem"], "projeto": copy["projeto"], "caminho": copy["caminho"], "data": d,
            "versao": copy.get("versao", ""), "arquivos": copy.get("arquivos", 0)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--diffs", required=True)
    a = ap.parse_args()
    out_diffs = Path(a.diffs)
    out_diffs.mkdir(parents=True, exist_ok=True)
    reg = json.loads((HUB / "SKILLS-REGISTRY.json").read_text(encoding="utf-8"))
    result = []
    for s in reg["skills"]:
        if s["escopo"] == "cache" or s["n_variantes"] < 2 or not any(c["origem"] in MINE for c in s["copias"]):
            continue
        groups = collections.OrderedDict()
        for c in s["copias"]:
            if c["origem"].startswith("cache-de-sessao") or c["origem"] == "codex-cache":
                continue
            groups.setdefault(c["md_hash"], []).append(c)
        vs = []
        for h, cs in groups.items():
            t = read_md(cs[0]["caminho"])
            if t is None:
                continue
            vs.append({"hash": h, "texto": t, "copias": [meta(c) for c in cs],
                       "vivas": [c for c in cs if c["origem"] not in OLD]})
        if not vs:
            continue
        base = next((v for v in vs if v["vivas"]), vs[0])
        bfm, bbody = split(base["texto"])
        comps = []
        diff_text = []
        for v in vs:
            if v is base:
                continue
            fm, body = split(v["texto"])
            x, y = lines(bbody), lines(body)
            sm = difflib.SequenceMatcher(None, x, y, autojunk=False)
            add = sum(j2 - j1 for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal")
            rem = sum(i2 - i1 for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal")
            ratio = sm.ratio()
            if squash(body) == squash(bbody):
                kind = "formatacao" if squash(fm) == squash(bfm) else "metadados"
            elif ratio >= 0.9:
                kind = "pequena"
            elif ratio < 0.25:
                kind = "homonima"
            else:
                kind = "real"
            comps.append({"hash": v["hash"], "tipo": kind, "semelhanca": round(ratio, 3), "linhas_so_na_outra": add,
                          "linhas_so_na_base": rem, "so_em_backup_ou_zip": not v["vivas"], "copias": v["copias"]})
            diff_text.append("\n".join(difflib.unified_diff(
                base["texto"].replace("\r\n", "\n").split("\n"), v["texto"].replace("\r\n", "\n").split("\n"),
                base["copias"][0]["caminho"], v["copias"][0]["caminho"], n=1, lineterm="")))
        live = [c for c in comps if not c["so_em_backup_ou_zip"]]
        order = ["formatacao", "metadados", "pequena", "real", "homonima"]
        worst = max((c["tipo"] for c in live), key=order.index, default=None)
        situation = ("so-versoes-antigas" if comps else "so-difere-de-cache") if worst is None else worst
        result.append({"nome": s["nome"], "id": s["id"], "situacao": situation,
                       "classe": s["classe_conteudo"], "base": {"hash": base["hash"], "copias": base["copias"]},
                       "outras": comps})
        (out_diffs / (s["id"] + ".diff")).write_text("\n\n".join(diff_text), encoding="utf-8")
    (HUB / "00-Gestao" / "data" / "divergencias.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print(len(result), collections.Counter(r["situacao"] for r in result))

    def short(c):
        o = c["origem"]
        return o + (":" + c["projeto"] if c["projeto"] != "Global" else "")

    for r in sorted(result, key=lambda r: (r["situacao"], r["nome"])):
        print(f"\n## {r['nome']} [{r['situacao']}] base={'+'.join(short(c) for c in r['base']['copias'])} "
              f"({r['base']['copias'][0]['data']} v{r['base']['copias'][0]['versao']})")
        for c in r["outras"]:
            print(f"   {c['tipo']:10} sim={c['semelhanca']} +{c['linhas_so_na_outra']}/-{c['linhas_so_na_base']} "
                  f"{'(antiga) ' if c['so_em_backup_ou_zip'] else ''}{'+'.join(short(x) for x in c['copias'])[:160]} "
                  f"{c['copias'][0]['data']} v{c['copias'][0]['versao']}")


if __name__ == "__main__":
    main()
