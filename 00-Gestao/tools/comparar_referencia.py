"""Compara uma referencia nova com o conteudo das skills catalogadas (somente leitura).

  python comparar_referencia.py TERMOS.json SAIDA.json

TERMOS.json: {"termos": {"id": "expressao regular"}, "maiusculas": ["ids que diferenciam caixa"]}
Resultado e indicio textual: abrir as linhas citadas antes de classificar a cobertura (ha falsos positivos).
Skills que so existem em cache de ferramentas ficam fora; conferir com `hub.py buscar`.
"""
import collections, json, re, sys
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]
cfg = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
OUT = Path(sys.argv[2])
RX = {k: re.compile(v, 0 if k in cfg.get("maiusculas", []) else re.I) for k, v in cfg["termos"].items()}
reg = json.loads((HUB / "SKILLS-REGISTRY.json").read_text(encoding="utf-8"))
res = collections.defaultdict(list)
n = fail = 0
for s in reg["skills"]:
    md = Path(s["caminho_original"])
    if s["escopo"] == "cache":
        continue
    if not md.is_file():
        fail += 1
        continue
    n += 1
    files = [md]
    try:
        for f in md.parent.rglob("*"):
            if f != md and f.suffix.lower() in (".md", ".mdx", ".txt") and "node_modules" not in f.parts and len(files) < 150:
                files.append(f)
    except OSError:
        pass
    hits = collections.defaultdict(lambda: [0, ""])
    for f in files:
        try:
            if f.stat().st_size > 600_000:
                continue
            for i, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                for k, rx in RX.items():
                    if rx.search(line):
                        h = hits[k]
                        h[0] += 1
                        if not h[1]:
                            h[1] = f"{f}:{i}: {line.strip()[:170]}"
        except OSError:
            continue
    for k, (c, ex) in hits.items():
        res[k].append({"skill": s["nome"], "escopo": s["escopo"], "inst": s["status_instalacao"], "hom": s["status_homologacao"], "n": c, "ex": ex})
for k in res:
    res[k].sort(key=lambda r: (r["escopo"] != "global", -r["n"]))
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("skills lidas", n, "sem arquivo", fail)
for k in RX:
    r = res.get(k, [])
    print(f"{k}: {len(r)} skills |", ", ".join(x["skill"] for x in r[:8]))
