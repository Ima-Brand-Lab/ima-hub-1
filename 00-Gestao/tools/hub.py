"""Consulta somente-leitura ao catalogo mestre, para uso por qualquer projeto.

  python hub.py buscar <termo> [--homologadas]
  python hub.py ficha <nome-ou-id>
  python hub.py compat <pasta-do-projeto>
  python hub.py verificar <skills.lock do projeto (hub-lock.json)>
"""
import argparse, json, re, sys
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]


def registry():
    return json.loads((HUB / "SKILLS-REGISTRY.json").read_text(encoding="utf-8"))


def find(reg, key):
    k = key.lower().removeprefix("skill-")
    # nome exato primeiro: o id de uma skill pode coincidir com o nome exibido de outra
    exact = next((s for s in reg["skills"] if s["nome"].lower() == key.lower()), None)
    return exact or next((s for s in reg["skills"] if s["id"] == "skill-" + k), None)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("buscar"); b.add_argument("termo"); b.add_argument("--homologadas", action="store_true")
    f = sub.add_parser("ficha"); f.add_argument("nome")
    c = sub.add_parser("compat"); c.add_argument("projeto")
    v = sub.add_parser("verificar"); v.add_argument("lock")
    a = ap.parse_args()
    reg = registry()
    if a.cmd == "buscar":
        t = a.termo.lower()
        for s in reg["skills"]:
            if t in (s["nome"] + " " + s["descricao"] + " " + s["categoria"]).lower():
                if a.homologadas and not s["status_homologacao"].startswith("homologada"):
                    continue
                print(f"{s['id']:45} {s['escopo']:22} {s['status_homologacao']:34} {s['finalidade'][:70]}")
    elif a.cmd == "ficha":
        s = find(reg, a.nome)
        if not s:
            sys.exit("não encontrada")
        print(json.dumps(s, ensure_ascii=False, indent=1))
    elif a.cmd == "compat":
        root = Path(a.projeto)
        local = []
        for base in (".claude/skills", ".agents/skills", ".codex/skills"):
            for p in (root / base).glob("*/SKILL.md"):
                m = re.search(r"^name:\s*[\"']?([^\"'\n]+)", p.read_text(encoding="utf-8-sig", errors="replace"), re.M)
                local.append(((m.group(1) if m else p.parent.name).strip(), str(p)))
        print(f"{len(local)} skill(s) de projeto em {root}")
        for name, path in local:
            s = find(reg, name)
            if s and s["escopo"] == "global":
                print(f"CONFLITO: '{name}' também existe como global ({s['caminho_original']}). "
                      "No Claude Code a pessoal tem precedência sobre a de projeto.")
            else:
                print(f"ok: {name}  ({path})")
    elif a.cmd == "verificar":
        lock = json.loads(Path(a.lock).read_text(encoding="utf-8-sig"))
        bad = 0
        for name, want in lock.get("skills", {}).items():
            s = find(reg, name)
            hashes = [x["tree_hash"] for x in s["copias"]] if s else []
            state = "ausente" if not s else ("ok" if want.get("tree_hash") in hashes else "DIVERGENTE")
            bad += state != "ok"
            print(f"{state:10} {name}")
        sys.exit(1 if bad else 0)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
