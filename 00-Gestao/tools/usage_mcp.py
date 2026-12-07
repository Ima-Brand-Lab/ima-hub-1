"""Extrai SOMENTE agregados: skills invocadas por pasta de projeto e nomes de MCP/hooks.

Nenhum texto de conversa, argumento, env, header ou segredo e lido para a saida.
"""
import glob, json, os, re, sys, tomllib
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse

HUB = Path(__file__).resolve().parents[2]
H = Path(os.path.expandvars("%USERPROFILE%"))


def usage():
    agg = defaultdict(lambda: defaultdict(int))
    files = glob.glob(str(H / ".claude" / "projects" / "**" / "*.jsonl"), recursive=True)
    for f in files:
        cwd = None
        try:
            with open(f, encoding="utf-8", errors="replace") as fh:
                for line in fh:
                    if cwd is None and '"cwd"' in line:
                        m = re.search(r'"cwd":("(?:[^"\\]|\\.)*")', line)
                        if m:
                            cwd = json.loads(m.group(1))
                    if '"name":"Skill"' not in line:
                        continue
                    try:
                        d = json.loads(line)
                    except ValueError:
                        continue
                    content = (d.get("message") or {}).get("content")
                    for c in content if isinstance(content, list) else []:
                        if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("name") == "Skill":
                            s = str((c.get("input") or {}).get("skill", "")).lstrip("/")
                            if re.fullmatch(r"[\w.:\-/]{1,80}", s):
                                agg[s][d.get("cwd") or cwd or "desconhecido"] += 1
        except OSError:
            continue
    return {"sessoes_lidas": len(files), "skills": {k: dict(v) for k, v in sorted(agg.items())}}


def safe_server(name, cfg, origin):
    cfg = cfg if isinstance(cfg, dict) else {}
    url = cfg.get("url") or ""
    cmd = cfg.get("command") or ""
    return {"nome": name, "origem": origin,
            "transporte": "http" if url else ("stdio" if cmd else "?"),
            "comando": os.path.basename(cmd) if cmd else "",
            "host": urlparse(url).hostname or "" if url else ""}


def load(path):
    try:
        if str(path).endswith(".toml"):
            return tomllib.loads(Path(path).read_text(encoding="utf-8-sig"))
        return json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return None


def mcps(extra_files):
    out, hooks, notes = [], [], []
    cands = [H / ".claude.json", H / ".claude" / "settings.json", H / ".codex" / "config.toml",
             Path(os.path.expandvars("%APPDATA%")) / "Claude" / "claude_desktop_config.json",
             *map(Path, extra_files)]
    cands += map(Path, glob.glob(os.path.expandvars(
        r"%LOCALAPPDATA%\Claude-Data\*\claude_desktop_config.json")))
    for p in cands:
        d = load(p)
        if not isinstance(d, dict):
            if p.exists():
                notes.append(f"nao interpretado: {p}")
            continue
        servers = d.get("mcpServers") or d.get("mcp_servers") or {}
        if p.name in (".mcp.json", "mcp.json") and not servers:
            servers = {k: v for k, v in d.items() if isinstance(v, dict) and ("command" in v or "url" in v)}
        if isinstance(servers, dict):
            out += [safe_server(n, c, str(p)) for n, c in servers.items()]
        for proj, pc in (d.get("projects") or {}).items():
            if isinstance(pc, dict):
                for n, c in (pc.get("mcpServers") or {}).items():
                    out.append(safe_server(n, c, f"{p} :: {proj}"))
        h = d.get("hooks")
        if isinstance(h, dict):
            hooks.append({"origem": str(p), "eventos": sorted(h)})
        if p.name == "settings.json":
            notes.append(f"{p}: chaves={sorted(d)}")
            if "skillOverrides" in d:
                notes.append("skillOverrides: " + json.dumps(d["skillOverrides"], ensure_ascii=False))
    return {"mcp": out, "hooks": hooks, "notas": notes}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    data = HUB / "00-Gestao" / "data"
    scan = load(data / "scan.json") or {"roots": {}}
    extra = [h["path"] for r in scan["roots"].values() for h in r["hits"]
             if h["kind"] in (".mcp.json", "mcp.json", "hooks.json")]
    (data / "usage.json").write_text(json.dumps(usage(), ensure_ascii=False, indent=1), encoding="utf-8")
    (data / "mcp.json").write_text(json.dumps(mcps(extra), ensure_ascii=False, indent=1), encoding="utf-8")
    print("ok")
