"""Acrescenta commit, tag, zip, SHA-256 e nomes de skills a auditoria (le apenas os ZIPs inertes).

Uso:  python quarantine_meta.py
"""
import hashlib, json, re, sys, zipfile
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]
DATA = HUB / "00-Gestao" / "data"
ZIPS = HUB / "09-Quarentena" / "_originais"

base = json.loads((DATA / "repos_audit_base.json").read_text(encoding="utf-8"))
meta = json.loads((DATA / "repos_origem.json").read_text(encoding="utf-8"))
for r in base:
    key = r["repo"].replace("/", "__")
    z = next(ZIPS.glob(key + "@*.zip"))
    m = meta.get(r["repo"], {})
    r.update({"url": "https://github.com/" + r["repo"], "zip": "09-Quarentena/_originais/" + z.name,
              "sha256": hashlib.sha256(z.read_bytes()).hexdigest(), **m, "status": "quarentena"})
    names = set()
    with zipfile.ZipFile(z) as zf:
        for i in zf.infolist():
            if i.filename.rsplit("/", 1)[-1] == "SKILL.md":
                t = zf.read(i).decode("utf-8", "replace")
                n = re.search(r"^name:\s*[\"']?([^\"'\r\n]+)", t, re.M)
                names.add(n.group(1).strip() if n else (i.filename.split("/")[-2] if "/" in i.filename else key.split("__")[1]))
    r["nomes_skills"] = sorted(names)
(DATA / "repos_audit.json").write_text(json.dumps(base, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(base), "repositorios")
