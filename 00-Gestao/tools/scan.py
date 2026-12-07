"""Varredura NAO destrutiva: localiza marcadores de competencias (somente leitura).

Uso:  python scan.py [--out ARQUIVO.json]
Nao segue links/juncoes (registra-os), nao abre credenciais, nao executa nada.
"""
import argparse, json, os, sys, time, threading
from pathlib import Path

HERE = Path(__file__).resolve().parent
HUB = HERE.parents[1]
CFG = json.loads((HERE / "scan_config.json").read_text(encoding="utf-8"))

PRUNE = {n.lower() for n in CFG["prune_dir_names"]}
PRUNE_PATHS = [os.path.normcase(os.path.expandvars(p)) for p in CFG["prune_paths"]]
MARK_FILES = {"skill.md", "claude.md", "agents.md", "gemini.md", ".mcp.json", "mcp.json",
              "plugin.json", "marketplace.json", "hooks.json", "skills.lock.json",
              ".skill-lock.json", "skills-lock.json", "chroma.sqlite3"}
ZIP_HINTS = ("skill", "agent", "prompt", "plugin", "claude", "codex", "metodolog", "conhecimento")
DIR_HINTS = ("skill", "agent", "rag", "knowledge", "conhecimento", "metodolog", "prompts")
SECRET_NAMES = ("credential", "token", "secret", "auth.json", "cookie", ".env")


def is_link(entry):
    try:
        if entry.is_symlink():
            return True
        return os.path.isjunction(entry.path)
    except OSError:
        return False


def classify_file(path, name):
    low = name.lower()
    parts = os.path.normcase(path).split(os.sep)
    if any(s in low for s in SECRET_NAMES):
        return None
    if low in MARK_FILES:
        return low
    if low.endswith(".skill"):
        return "skill-package"
    if low.endswith(".md"):
        if "agents" in parts[:-1] and (".claude" in parts or "plugins" in os.sep.join(parts)):
            return "agent-md"
        if "commands" in parts[:-1] and (".claude" in parts or "plugins" in os.sep.join(parts)):
            return "command-md"
    if low.endswith(".toml") and "agents" in parts[:-1] and ".codex" in parts:
        return "codex-agent"
    if low.endswith(".zip") and any(h in low for h in ZIP_HINTS):
        return "zip"
    if low.endswith(".faiss"):
        return "vector-index"
    return None


def walk(root, spec, res, deadline):
    stack = [(root, 0)]
    while stack:
        if time.time() > deadline:
            res["truncated"] = True
            res["pending"] = [s[0] for s in stack[-40:]]
            return
        cur, depth = stack.pop()
        try:
            with os.scandir(cur) as it:
                entries = list(it)
        except PermissionError:
            res["denied"].append(cur)
            continue
        except OSError as e:
            res["errors"].append(f"{cur}: {type(e).__name__}")
            continue
        res["dirs"] += 1
        for e in entries:
            try:
                if is_link(e):
                    if e.is_dir():
                        try:
                            tgt = os.path.realpath(e.path)
                        except OSError:
                            tgt = "?"
                        res["links"].append({"path": e.path, "target": tgt})
                    continue
                if e.is_dir(follow_symlinks=False):
                    low = e.name.lower()
                    if low in PRUNE or os.path.normcase(e.path) in PRUNE_PATHS:
                        continue
                    if any(h in low for h in DIR_HINTS):
                        res["hint_dirs"].append(e.path)
                    if low == ".git":
                        res["git"].append(cur)
                        continue
                    if depth + 1 <= spec.get("max_depth", 14):
                        stack.append((e.path, depth + 1))
                else:
                    kind = classify_file(e.path, e.name)
                    if kind:
                        st = e.stat(follow_symlinks=False)
                        res["hits"].append({"kind": kind, "path": e.path, "size": st.st_size,
                                            "mtime": int(st.st_mtime)})
            except OSError as ex:
                res["errors"].append(f"{e.path}: {type(ex).__name__}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(HUB / "00-Gestao" / "data" / "scan.json"))
    ap.add_argument("--only", help="rotulos separados por virgula")
    a = ap.parse_args()
    only = set(a.only.split(",")) if a.only else None
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    prev = {}
    if only and out.exists():
        prev = json.loads(out.read_text(encoding="utf-8"))["roots"]
    results = dict(prev)

    def run(spec):
        root = os.path.expandvars(spec["path"])
        res = {"root": root, "env": spec["env"], "dirs": 0, "hits": [], "links": [], "denied": [],
               "errors": [], "git": [], "hint_dirs": [], "truncated": False,
               "started": time.strftime("%Y-%m-%dT%H:%M:%S")}
        if not os.path.isdir(root):
            res["errors"].append("raiz inacessivel ou inexistente")
        else:
            walk(root, spec, res, time.time() + spec.get("budget_s", 300))
        results[spec["label"]] = res
        print(f"[{spec['label']}] dirs={res['dirs']} hits={len(res['hits'])} "
              f"links={len(res['links'])} denied={len(res['denied'])} truncated={res['truncated']}",
              flush=True)

    threads = [threading.Thread(target=run, args=(s,)) for s in CFG["roots"]
               if not only or s["label"] in only]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    out.write_text(json.dumps({"generated": time.strftime("%Y-%m-%dT%H:%M:%S"), "roots": results},
                              ensure_ascii=False, indent=1), encoding="utf-8")
    print("->", out)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
