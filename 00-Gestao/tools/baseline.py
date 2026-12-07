"""Golden Baseline: retrato somente-leitura do ambiente que produz as entregas atuais.

  python baseline.py                gera um retrato novo em 10-Arquivo/baseline/
  python baseline.py --comparar     compara o ambiente de agora com o retrato mais recente

Grava nomes, versoes, caminhos e hashes. Nao grava valores de variaveis, credenciais, cabecalhos,
URLs completas de MCP nem texto de conversas.
"""
import argparse, collections, hashlib, json, os, re, shutil, stat, subprocess, sys, time
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]
H = Path(os.environ["USERPROFILE"])
DEST = HUB / "10-Arquivo" / "baseline"
SKIP = {"node_modules", "__pycache__", ".git", ".venv", "venv"}
SECRET = re.compile(r"(credential|secret|cookie|^\.env|auth\.json|\.pem$|\.key$)", re.I)


def fsha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def tree(d):
    files = {}
    for r, ds, fs in os.walk(d):
        ds[:] = [x for x in ds if x not in SKIP]
        for n in fs:
            if n != "desktop.ini" and not SECRET.search(n):
                p = Path(r) / n
                try:
                    files[p.relative_to(d).as_posix()] = fsha(p)
                except OSError:
                    files[p.relative_to(d).as_posix()] = "ilegivel"
    return {"arquivos": len(files), "hash": hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()}


def load(p, default=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return {} if default is None else default


def version(*cmd):
    exe = shutil.which(cmd[0])
    if not exe:
        return "não encontrado"
    try:
        r = subprocess.run([exe, *cmd[1:]], capture_output=True, text=True, timeout=60)
        return (r.stdout or r.stderr).strip().splitlines()[0]
    except (OSError, subprocess.TimeoutExpired, IndexError):
        return "sem resposta"


def skills_in(base):
    out = {}
    if base.is_dir():
        for r, ds, fs in os.walk(base):
            ds[:] = sorted(x for x in ds if x not in SKIP and not (base.name != "synced" and x == "synced"))
            if "SKILL.md" in fs:
                d = Path(r)
                out[d.relative_to(base).as_posix()] = dict(tree(d), junction=os.path.isjunction(d) or os.path.islink(d))
                ds[:] = []
    return out


def plugins():
    out = []
    for man in sorted((H / ".claude" / "plugins" / "synced").glob("*/manifest.json")):
        for p in load(man).get("plugins", []):
            d = man.parent / str(p.get("name", ""))
            meta = load(d / ".claude-plugin" / "plugin.json")
            if not d.is_dir():
                continue
            out.append({"nome": meta.get("name") or p.get("displayName"), "versao": meta.get("version", "não informada"),
                        "marketplace": p.get("marketplaceName", ""), "licenca": meta.get("license", "não informada"),
                        "skills": sorted(x.parent.name for x in d.glob("skills/*/SKILL.md")),
                        "agentes": sorted(x.stem for x in d.glob("agents/*.md")),
                        "comandos": len(list(d.glob("commands/*.md"))),
                        "hooks": bool(list(d.glob("hooks/*.json"))) or "hooks" in meta,
                        "mcp": [x.name for x in (d / ".mcp.json", d / "mcp.json") if x.is_file()], **tree(d)})
    return sorted(out, key=lambda x: str(x["nome"]).lower())


def sessions():
    """Modelos e ferramentas usados por pasta de sessao: apenas contagens."""
    out = {}
    for d in sorted((H / ".claude" / "projects").iterdir()):
        models, tools, dates = collections.Counter(), collections.Counter(), []
        for f in d.rglob("*.jsonl"):
            try:
                for line in f.open(encoding="utf-8", errors="replace"):
                    if '"assistant"' not in line:
                        continue
                    try:
                        j = json.loads(line)
                    except ValueError:
                        continue
                    if j.get("type") != "assistant":
                        continue
                    m = j.get("message") or {}
                    if m.get("model") and not m["model"].startswith("<"):
                        models[m["model"]] += 1
                    for c in m.get("content") or []:
                        if isinstance(c, dict) and c.get("type") == "tool_use":
                            tools[c.get("name", "?")] += 1
                    if j.get("timestamp"):
                        dates.append(j["timestamp"][:10])
            except OSError:
                continue
        if models:
            mcp = collections.Counter()
            for t, n in tools.items():
                if t.startswith("mcp__"):
                    mcp[t.split("__")[1]] += n
            out[d.name] = {"de": min(dates, default=""), "ate": max(dates, default=""), "modelos": dict(models),
                           "ferramentas": dict(tools.most_common(15)), "mcp_usados": dict(mcp),
                           "subagentes_disparados": tools["Agent"] + tools["Task"]}
    return out


def snapshot():
    st = load(H / ".claude" / "settings.json")
    cj = load(H / ".claude.json")
    codex = (H / ".codex" / "config.toml")
    adobe = Path(r"C:\Program Files\Adobe")
    reg = load(HUB / "SKILLS-REGISTRY.json")
    singles = {n: fsha(H / n) for n in (".claude/CLAUDE.md", ".claude/settings.json", ".claude/clickeria/INDICE-SKILLS.md", ".codex/AGENTS.md")
               if (H / n).is_file()}
    return {
        "schema": "golden-baseline/1", "gerado_em": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "natureza": "retrato do ambiente ATUAL; não reconstrói a configuração exata de sessões antigas",
        "configuracao": {"skillOverrides": st.get("skillOverrides", {}), "enabledPlugins": st.get("enabledPlugins", {}),
                         "variaveis_definidas_nomes": sorted(st.get("env", {})), "hooks_em_settings": sorted(st.get("hooks", {})),
                         "permissoes_em_settings": {k: len(v) if isinstance(v, list) else v for k, v in st.get("permissions", {}).items()},
                         "modelo_em_settings": st.get("model", "não fixado")},
        "arquivos_de_instrucao_sha256": singles,
        "skills_pessoais": skills_in(H / ".claude" / "skills"),
        "skills_da_conta": {k: v for d in (H / ".claude" / "skills" / "synced").glob("*") for k, v in skills_in(d).items()},
        "skills_agents_cli": skills_in(H / ".agents" / "skills"),
        "skills_codex": skills_in(H / ".codex" / "skills"),
        "plugins_da_conta": plugins(),
        "agentes_pessoais": sorted(p.name for p in (H / ".claude" / "agents").glob("*.md")),
        "mcp_claude_json_nomes": sorted(set(cj.get("mcpServers", {})) | {n for p in cj.get("projects", {}).values() for n in p.get("mcpServers", {})}),
        "mcp_codex_nomes": re.findall(r"^\[mcp_servers\.([^\].]+)\]", codex.read_text(encoding="utf-8", errors="replace"), re.M) if codex.is_file() else [],
        "mcp_declarados_no_inventario": load(HUB / "00-Gestao" / "data" / "mcp.json").get("mcp", []),
        "ferramentas": {"python": version("python", "--version"), "node": version("node", "--version"), "npm": version("npm", "--version"),
                        "git": version("git", "--version"), "ffmpeg": version("ffmpeg", "-version"), "ffprobe": version("ffprobe", "-version"),
                        "adobe_instalados": sorted(p.name for p in adobe.iterdir() if re.search(r"20\d\d|Acrobat", p.name)) if adobe.is_dir() else []},
        "homologacoes_do_hub": load(HUB / "08-Homologacao" / "HOMOLOGACOES.json"),
        "catalogo": reg.get("resumo", {}),
        "sessoes_por_pasta": sessions(),
    }


def flat(s):
    out = {}
    for k in ("skills_pessoais", "skills_da_conta", "skills_agents_cli", "skills_codex"):
        out.update({f"{k}:{n}": v["hash"] for n, v in s.get(k, {}).items()})
    out.update({f"plugin:{p['nome']}": p["hash"] for p in s.get("plugins_da_conta", [])})
    out.update({f"arquivo:{n}": h for n, h in s.get("arquivos_de_instrucao_sha256", {}).items()})
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--comparar", action="store_true")
    a = ap.parse_args()
    prev = sorted(DEST.glob("baseline-*.json"))
    now = snapshot()
    if a.comparar:
        if not prev:
            sys.exit("não há retrato anterior")
        old, new = flat(load(prev[-1])), flat(now)
        diff = ([f"removido: {k}" for k in old.keys() - new.keys()] + [f"novo: {k}" for k in new.keys() - old.keys()]
                + [f"alterado: {k}" for k in old.keys() & new.keys() if old[k] != new[k]])
        print("\n".join(sorted(diff)) or "sem diferenças em relação a " + prev[-1].name)
        sys.exit(1 if diff else 0)
    DEST.mkdir(parents=True, exist_ok=True)
    f = DEST / f"baseline-{time.strftime('%Y%m%d-%H%M%S')}.json"
    f.write_text(json.dumps(now, ensure_ascii=False, indent=1), encoding="utf-8")
    Path(str(f) + ".sha256").write_text(f"{fsha(f)}  {f.name}\n", encoding="utf-8")
    os.chmod(f, stat.S_IREAD)
    print(f.name, {k: len(now[k]) for k in ("skills_pessoais", "skills_da_conta", "skills_agents_cli", "skills_codex", "plugins_da_conta", "sessoes_por_pasta")})
    print(now["ferramentas"])
    print("mcp claude:", now["mcp_claude_json_nomes"], "| codex:", now["mcp_codex_nomes"], "| agentes:", now["agentes_pessoais"])
    tot = collections.Counter()
    for s in now["sessoes_por_pasta"].values():
        tot.update(s["modelos"])
    print("modelos:", dict(tot.most_common()))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
