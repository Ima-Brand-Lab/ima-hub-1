"""Gera o catalogo mestre a partir de scan.json + regras. Somente leitura nas origens.

Escreve apenas dentro do Hub: SKILLS-REGISTRY.json, skills.lock.json,
PAINEL.html, 00-Gestao/data/history.json e os INDEX.md das categorias.

Uso:  python build.py
"""
import fnmatch, glob, hashlib, json, os, re, sys, time, zipfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
HUB = TOOLS.parents[1]
DATA = HUB / "00-Gestao" / "data"
RULES = json.loads((TOOLS / "rules.json").read_text(encoding="utf-8"))
HOME = os.path.expandvars("%USERPROFILE%")
SKIP = {".git", "node_modules", "__pycache__", ".venv", "venv"}
SECRET = re.compile(r"(credential|secret|token|cookie|^\.env|auth\.json|\.pem$|\.key$)", re.I)
TEXT_EXT = {".md", ".py", ".js", ".mjs", ".ts", ".sh", ".ps1", ".json", ".yaml", ".yml", ".toml", ".cjs"}
RISK = {
    "acesso-de-rede": r"\b(curl|wget|Invoke-WebRequest|Invoke-RestMethod|requests\.(get|post)|fetch\()",
    "execucao-de-processos": r"\b(subprocess\.|os\.system|child_process|execSync|spawn\(|Start-Process)",
    "usa-chave-de-api": r"\b[A-Z][A-Z0-9_]*(API_KEY|_TOKEN|_SECRET)\b",
    "comando-destrutivo": r"(rm\s+-rf\b|Remove-Item\b[^\n]*-Recurse|shutil\.rmtree)",
    "instala-pacotes": r"\b(pip install|npm install|npm i -g|npx -y|winget install)\b",
}


def read(path, limit=400_000):
    if SECRET.search(os.path.basename(path)):
        return ""
    try:
        with open(path, "rb") as f:
            return f.read(limit).decode("utf-8-sig", "replace")
    except OSError:
        return ""


def sha(b):
    return hashlib.sha256(b).hexdigest()


def norm_hash(text):
    return sha("\n".join(l.rstrip() for l in text.replace("\r\n", "\n").strip().split("\n")).encode())[:16]


def frontmatter(text):
    m = re.match(r"\s*---\s*\n(.*?)\n---\s*(\n|$)", text, re.S)
    out = {}
    if not m:
        return out
    key = None
    for line in m.group(1).split("\n"):
        k = re.match(r"^([A-Za-z_][\w\-]*):\s*(.*)$", line)
        if k:
            key, v = k.group(1).lower(), k.group(2).strip()
            out[key] = "" if v in (">", "|", ">-", "|-", ">+", "|+") else v.strip("\"'")
        elif key and line.startswith((" ", "\t")):
            s = line.strip()
            sub = re.match(r"^(version|author):\s*(.*)$", s)
            if key == "metadata" and sub:
                out.setdefault(sub.group(1), sub.group(2).strip("\"'"))
            else:
                out[key] = (out[key] + " " + s).strip().strip("\"'")
    return out


def first_paragraph(text):
    body = re.sub(r"\A\s*---.*?\n---", "", text, flags=re.S)
    title = ""
    for line in body.split("\n"):
        s = line.strip()
        if s.startswith("#"):
            title = title or s.lstrip("# ").strip()
        elif s and not s.startswith(("|", "<", "```", "!", "---", ">")):
            return (title + " — " if title else "") + s[:280]
    return title


def tree_info(d):
    """Hash do diretorio da skill + sinais de risco/dependencia (limitado)."""
    h, files, size, flags, deps, truncated = [], 0, 0, set(), [], False
    for root, dirs, names in os.walk(d):
        dirs[:] = sorted(x for x in dirs if x not in SKIP)
        for n in sorted(names):
            if n == "desktop.ini":
                continue
            p = os.path.join(root, n)
            rel = os.path.relpath(p, d).replace("\\", "/")
            if SECRET.search(n):
                flags.add("contem-arquivo-sensivel-nao-lido")
                continue
            try:
                st = os.stat(p)
            except OSError:
                truncated = True
                continue
            files += 1
            size += st.st_size
            if files > 600 or size > 40_000_000:
                truncated = True
                break
            ext = os.path.splitext(n)[1].lower()
            if st.st_size > 3_000_000:
                h.append(f"{rel}:size{st.st_size}")
                continue
            try:
                raw = Path(p).read_bytes()
            except OSError:
                truncated = True
                continue
            if ext in TEXT_EXT:
                raw = raw.replace(b"\r\n", b"\n")
                t = raw.decode("utf-8", "replace")
                for flag, rx in RISK.items():
                    if re.search(rx, t):
                        flags.add(flag)
            if ext in (".py", ".sh", ".ps1", ".js", ".mjs", ".cjs", ".ts"):
                flags.add("contem-scripts")
            if n.lower() in ("requirements.txt", "package.json", "pyproject.toml"):
                deps.append(rel)
            h.append(f"{rel}:{sha(raw)}")
        if truncated:
            break
    return {"tree_hash": sha("\n".join(sorted(h)).encode())[:16], "arquivos": files,
            "bytes": size, "flags": flags, "deps": deps, "parcial": truncated}


def git_commit(path):
    cur = os.path.dirname(path)
    for _ in range(8):
        g = os.path.join(cur, ".git")
        if os.path.isdir(g):
            head = read(os.path.join(g, "HEAD")).strip()
            if head.startswith("ref: "):
                ref = head[5:]
                c = read(os.path.join(g, *ref.split("/"))).strip()
                if not c:
                    m = re.search(r"^([0-9a-f]{40}) " + re.escape(ref) + "$", read(os.path.join(g, "packed-refs")), re.M)
                    c = m.group(1) if m else ""
                return c[:12]
            return head[:12]
        up = os.path.dirname(cur)
        if up == cur:
            break
        cur = up
    return ""


def license_of(d, fm):
    if fm.get("license"):
        return fm["license"][:120]
    cur = d
    for _ in range(3):
        for n in ("LICENSE", "LICENSE.txt", "LICENSE.md", "license.txt"):
            p = os.path.join(cur, n)
            if os.path.isfile(p):
                t = read(p, 3000)
                for tag, rx in (("MIT", "MIT License|Permission is hereby granted, free of charge"),
                                ("Apache-2.0", "Apache License"), ("BSD", "Redistribution and use in source"),
                                ("Proprietaria/restrita", "All rights reserved|Proprietary"),
                                ("OFL", "Open Font License")):
                    if re.search(rx, t, re.I):
                        return tag
                return "ver arquivo " + n
        cur = os.path.dirname(cur)
    return "não informada"


def project_of(path):
    up = path.upper()
    for key, name in RULES["projects"]:
        if key.upper() in up:
            return name
    m = re.search(r"CRIAÇÃO\\([^\\]+)", path)
    if m:
        return "Cliente: " + m.group(1).title()
    m = re.search(r"@NEWW\\([^\\]+)", path)
    if m:
        return m.group(1).lstrip("@").title()
    m = re.search(r"(?:Meu Drive|^D:)\\([^\\]+)", path)
    if m and "." not in m.group(1):
        return m.group(1)
    return "Global"


def locate(path):
    """-> (origem, status_instalacao, escopo)"""
    p = path.replace("/", "\\")
    low = p.lower()
    h = HOME.lower()
    if "::" in p:
        return "pacote-compactado", "em-pacote-zip", "referencia"
    if "backup" in low:
        return "backup", "arquivada-backup", "arquivo"
    if low.startswith(h + r"\.claude\skills\synced"):
        return "claude-chat-sincronizada", "instalada", "global"
    if low.startswith(h + r"\.claude\skills" + "\\"):
        return "claude-pessoal", "instalada", "global"
    if low.startswith(h + r"\.claude\plugins\synced"):
        return "claude-plugin-sincronizado", "instalada-via-plugin", "global"
    if low.startswith(h + r"\.claude\plugins"):
        return "claude-plugin", "instalada-via-plugin", "global"
    if "\\claude-data\\" in low:
        if "\\rpm\\" in low or "plugin" in low:
            return "claude-desktop-plugin", "instalada-via-plugin", "global"
        if "skills" in low:
            return "claude-desktop-embutida", "instalada", "global"
        return "claude-desktop-dados", "referencia", "sessao"
    if "\\appdata\\roaming\\claude" in low:
        return "claude-desktop-dados", "referencia", "sessao"
    if low.startswith(h + r"\.agents\skills"):
        return "agents-cli-canonico", "instalada", "global"
    if low.startswith(h + r"\.codex"):
        if "\\.tmp\\" in low or "\\tmp\\" in low or "vendor_imports" in low:
            return "codex-cache", "cache", "cache"
        return ("codex-plugin" if "plugins" in low else "codex-pessoal"), "instalada-codex", "global-codex"
    if low.startswith(h + "\\."):
        agent = p[len(HOME) + 1:].split("\\")[0]
        if "\\brain\\" in low or "\\tmp\\" in low or "\\.tmp\\" in low or "\\scratch\\" in low:
            return "cache-de-sessao:" + agent, "cache", "cache"
        return "outro-agente:" + agent, "instalada-outro-agente", "global-outro-agente"
    if "\\.claude\\skills\\" in low or "\\.agents\\skills\\" in low or "\\.codex\\skills\\" in low:
        return "projeto-instalada", "instalada-no-projeto", "projeto"
    if "\\.claude\\plugins\\" in low:
        return "projeto-plugin", "instalada-no-projeto", "projeto"
    return "arquivo-de-projeto", "nao-instalada", "projeto"


ORIGIN_RANK = ["claude-pessoal", "agents-cli-canonico", "claude-chat-sincronizada", "claude-desktop-embutida",
               "claude-plugin-sincronizado", "claude-plugin", "claude-desktop-plugin", "codex-pessoal",
               "codex-plugin", "projeto-instalada", "projeto-plugin", "arquivo-de-projeto", "outro-agente",
               "claude-desktop-dados", "codex-cache", "pacote-compactado", "backup"]


def rank(c):
    o = c["origem"].split(":")[0]
    return (ORIGIN_RANK.index(o) if o in ORIGIN_RANK else 99, len(c["caminho"]))


def category(name, desc):
    if name in RULES["category_overrides"]:
        return RULES["category_overrides"][name]
    best, score = "Outros", 0
    for cat, rx in RULES["categories"]:
        s = 4 * len(re.findall(rx, name, re.I)) + len(re.findall(rx, desc[:400], re.I))
        if s > score:
            best, score = cat, s
    return best


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "sem-nome"


def content_class(origin, project, path):
    if "Drives compartilhados" in path or project.startswith("Cliente:") or project in ("Flex ON", "IMA", "Heitor Lima"):
        return "confidencial-cliente"
    if project in ("Places OS", "Places OS (homologação)", "Agency OS", "Renzo Operador Criativo (Codex)", "Clickeria", "OpenBot"):
        return "proprietario"
    if origin.startswith(("claude-plugin", "claude-desktop", "codex", "agents-cli", "claude-chat", "outro-agente")):
        return "externo"
    return "a-classificar"


def skill_copy(path, text, info, mtime):
    fm = frontmatter(text)
    d = os.path.dirname(path)
    folder = os.path.basename(d)
    name = fm.get("name") or folder
    origin, status, scope = locate(path)
    return {"nome": name.strip(), "pasta": folder, "descricao": fm.get("description", "") or first_paragraph(text),
            "caminho": path, "origem": origin, "status_instalacao": status, "escopo": scope,
            "projeto": project_of(path), "md_hash": norm_hash(text), "tree_hash": info["tree_hash"],
            "arquivos": info["arquivos"], "versao": fm.get("version", ""), "flags": sorted(info["flags"]),
            "deps": info["deps"], "fm": fm, "parcial": info["parcial"], "mtime": mtime}


OFF = set()


def one_skill(h):
    p = h["path"]
    text = read(p)
    if not text:
        return None
    d = os.path.dirname(p)
    if os.path.isdir(os.path.join(d, ".git")):
        info = {"tree_hash": norm_hash(text), "arquivos": 1, "flags": set(), "deps": [], "parcial": True}
    else:
        info = tree_info(d)
    c = skill_copy(p, text, info, h["mtime"])
    c["licenca"] = license_of(d, c["fm"])
    c["commit"] = git_commit(p)
    if c["origem"].startswith(("claude-plugin", "claude-desktop-plugin")) and plugin_of(p) in OFF:
        c["status_instalacao"], c["escopo"] = "plugin-desativado", "desativado"
    return c


def disabled_plugins():
    """Plugins marcados como false nas configuracoes globais do Claude Code."""
    try:
        cfg = json.loads(read(os.path.join(HOME, ".claude", "settings.json")))
    except ValueError:
        return set()
    return {k.split("@")[0] for k, v in cfg.get("enabledPlugins", {}).items() if v is False}


def plugin_of(path):
    cur = os.path.dirname(path)
    for _ in range(8):
        mf = os.path.join(cur, ".claude-plugin", "plugin.json")
        if os.path.isfile(mf):
            try:
                return str(json.loads(read(mf)).get("name", ""))
            except ValueError:
                return ""
        cur = os.path.dirname(cur)
    return ""


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, file=sys.stderr, flush=True)


def collect_skills(scan):
    copies, zips, seen, todo = [], set(), set(), []
    for r in scan["roots"].values():
        for h in r["hits"]:
            p = h["path"]
            if str(HUB).lower() in p.lower() or p.lower() in seen:
                continue
            seen.add(p.lower())
            if h["kind"] == "skill.md":
                todo.append(h)
            elif h["kind"] in ("zip", "skill-package"):
                zips.add(p)
    for pat in RULES["extra_zips"]:
        zips.update(glob.glob(os.path.expandvars(pat)))
    log(f"lendo {len(todo)} SKILL.md em paralelo")
    OFF.update(disabled_plugins())
    pool = ThreadPoolExecutor(32)
    futures = [pool.submit(one_skill, h) for h in todo]
    for n, f in enumerate(as_completed(futures), 1):
        if f.result():
            copies.append(f.result())
        if n % 200 == 0 or n == len(todo):
            log(f"  {n}/{len(todo)}")
    pool.shutdown()
    copies.sort(key=lambda c: c["caminho"].lower())
    log(f"abrindo {len(zips)} pacotes ZIP")
    zip_report = []
    for z in sorted(zips):
        entry = {"caminho": z, "skills": 0, "erro": ""}
        log("  zip", os.path.basename(z))
        try:
            if os.path.getsize(z) > 150_000_000:
                entry["erro"] = "maior que 150 MB, não aberto"
            else:
                with zipfile.ZipFile(z) as zf:
                    entry["entradas"] = len(zf.namelist())
                    for i in zf.infolist():
                        if i.filename.rsplit("/", 1)[-1].lower() != "skill.md" or i.file_size > 400_000:
                            continue
                        text = zf.read(i).decode("utf-8-sig", "replace")
                        prefix = i.filename[:-len("SKILL.md")]
                        parts = sorted(f"{x.filename[len(prefix):]}:{x.CRC}" for x in zf.infolist()
                                       if x.filename.startswith(prefix) and not x.is_dir()) if prefix else [i.filename]
                        info = {"tree_hash": "zip-" + sha("\n".join(parts).encode())[:12], "arquivos": len(parts),
                                "flags": set(), "deps": [], "parcial": True}
                        fake = z + "::" + i.filename
                        c = skill_copy(fake.replace("/", "\\"), text, info, int(os.path.getmtime(z)))
                        c["projeto"] = project_of(z)
                        c["licenca"], c["commit"] = c["fm"].get("license", "não informada"), ""
                        copies.append(c)
                        entry["skills"] += 1
        except (OSError, zipfile.BadZipFile, RuntimeError, NotImplementedError) as e:
            entry["erro"] = type(e).__name__
        zip_report.append(entry)
    return copies, zip_report


def collect_resources(scan, mcp):
    res, seen = [], set()

    def add(tipo, path, projeto=None, nome=None, desc=None, mtime=None):
        k = path.lower() + "|" + (nome or "")
        if k in seen or str(HUB).lower() in path.lower():
            return
        seen.add(k)
        text = read(path, 60_000) if path.lower().endswith(".md") and "::" not in path else ""
        fm = frontmatter(text)
        origin, status, scope = locate(path)
        pj = projeto or project_of(path)
        res.append({"id": f"{slug(tipo)}-{sha(k.encode())[:10]}",
                    "nome": nome or fm.get("name") or os.path.basename(path),
                    "tipo": tipo, "descricao": (desc or fm.get("description") or first_paragraph(text))[:600],
                    "caminho": path, "origem": origin, "projeto": pj, "escopo": scope,
                    "status_instalacao": status, "classe_conteudo": content_class(origin, pj, path),
                    "hash": norm_hash(text) if text else ""})

    for col in RULES["collections"]:
        base = os.path.expandvars(col["path"])
        for p in glob.glob(os.path.join(glob.escape(base), col["glob"]), recursive=True):
            if os.path.isfile(p) and os.path.basename(p).lower() != "skill.md":
                nome = os.path.basename(p)
                if col["tipo"] == "memoria-de-projeto":
                    if nome == "MEMORY.md":
                        continue
                    add(col["tipo"], p, "Memória Claude Code", nome, "Memória persistente de sessão (conteúdo não copiado)")
                else:
                    add(col["tipo"], p, col["projeto"], nome)
    types = {"claude.md": "instrucoes-CLAUDE.md", "agents.md": "instrucoes-AGENTS.md", "gemini.md": "instrucoes-GEMINI.md",
             "agent-md": "agente", "command-md": "comando", "codex-agent": "agente", "hooks.json": "hooks",
             "plugin.json": "plugin", "marketplace.json": "marketplace", "chroma.sqlite3": "base-RAG",
             "vector-index": "base-RAG", ".skill-lock.json": "lockfile", "skills-lock.json": "lockfile",
             "skills.lock.json": "lockfile"}
    for r in scan["roots"].values():
        for h in r["hits"]:
            t = types.get(h["kind"])
            if not t:
                continue
            p = h["path"]
            if t == "plugin":
                try:
                    d = json.loads(read(p))
                except ValueError:
                    d = {}
                if not isinstance(d, dict):
                    d = {}
                add(t, p, None, str(d.get("name") or os.path.basename(os.path.dirname(os.path.dirname(p)))),
                    f"{d.get('description', '')} (versão {d.get('version', '?')})")
            elif t in ("hooks", "marketplace", "lockfile", "base-RAG"):
                add(t, p, None, os.path.basename(os.path.dirname(p)) + "/" + os.path.basename(p), t)
            else:
                add(t, p)
    for s in mcp.get("mcp", []):
        origem = s["origem"].split(" :: ")[0]
        detail = f"transporte {s['transporte']}" + (f", comando {s['comando']}" if s["comando"] else "") + (f", host {s['host']}" if s["host"] else "")
        add("mcp", origem, project_of(s["origem"]), s["nome"], detail)
    return res


def group(copies, usage, previous):
    byname = defaultdict(list)
    for c in copies:
        byname[slug(c["nome"])].append(c)
    uses = defaultdict(lambda: defaultdict(int))
    for k, v in usage.get("skills", {}).items():
        for cwd, n in v.items():
            pj = "Sessão sem pasta" if "scratch-workspaces" in cwd else project_of(cwd)
            uses[slug(k.split(":")[-1])][pj] += n
    homolog = {}
    hp = Path(os.environ["PLACES_OS_HOMOLOG_JSON"]) if os.environ.get("PLACES_OS_HOMOLOG_JSON") else None
    if hp and hp.exists():
        homolog = json.loads(read(str(hp))).get("homologated", {})
    sp = HUB / "08-Homologacao" / "status.json"
    PROPOSTAS = json.loads(sp.read_text(encoding="utf-8")) if sp.exists() else {}
    out = []
    for key, cs in sorted(byname.items()):
        cs.sort(key=rank)
        can = cs[0]
        variants = defaultdict(list)
        for c in cs:
            variants[c["md_hash"]].append(c["caminho"])
        trees = defaultdict(set)
        for c in cs:
            if not c["parcial"]:
                trees[c["md_hash"]].add(c["tree_hash"])
        scopes = sorted({c["escopo"] for c in cs})
        if "global" in scopes:
            scope = "global"
        elif "global-codex" in scopes or "global-outro-agente" in scopes:
            scope = "global-fora-do-claude"
        elif "projeto" in scopes:
            scope = "projeto"
        elif "arquivo" in scopes:
            scope = "arquivo"
        else:
            scope = scopes[0]
        projects = sorted({c["projeto"] for c in cs if c["escopo"] in ("projeto", "referencia", "arquivo")} - {"Global"})
        installed = any(c["status_instalacao"].startswith("instalada") for c in cs)
        cache_only = all(c["escopo"] == "cache" for c in cs)
        off = any(c["escopo"] == "desativado" for c in cs)
        if off and not installed:
            scope = "desativado"
        status = "instalada" if installed else "plugin-desativado" if off else "somente-em-cache-de-ferramenta" if cache_only else ("somente-em-pacote-ou-backup" if all(c["status_instalacao"] in ("em-pacote-zip", "arquivada-backup") for c in cs) else "dispersa-nao-instalada")
        pj = can["projeto"]
        cls = content_class(can["origem"], pj, can["caminho"])
        if cls == "a-classificar" and any(content_class(c["origem"], c["projeto"], c["caminho"]) == "externo" for c in cs):
            cls = "externo"
        flags = sorted({f for c in cs[:3] for f in c["flags"]})
        conflicts = []
        origins = {c["origem"] for c in cs if c["status_instalacao"].startswith("instalada")}
        if len(variants) > 1:
            conflicts.append(f"nominal: {len(variants)} versões divergentes com o mesmo nome")
        if any("plugin" in o for o in origins) and any(o in ("claude-pessoal", "claude-chat-sincronizada") for o in origins):
            conflicts.append("nominal: existe como skill pessoal e também em plugin")
        if any(len(v) > 1 for v in trees.values()):
            conflicts.append("mesmo SKILL.md com arquivos auxiliares diferentes")
        for g in RULES["behaviour_conflicts"]:
            if key in g["membros"]:
                conflicts.append(f"comportamental: {g['grupo']} — {g['nota']}")
        hs, ev = "nao-avaliada", ""
        if "PLACES_OS" in " ".join(c["caminho"] for c in cs) and can["pasta"] in homolog:
            hs, ev = "homologada-no-places-os", str(homolog[can["pasta"]].get("status", ""))
        elif uses.get(key) and installed:
            hs = "em-uso-sem-homologacao-formal"
        if key in PROPOSTAS and installed:
            hs, ev = PROPOSTAS[key]["estado"], PROPOSTAS[key]["evidencia"]
        fm = can["fm"]
        manual = str(fm.get("disable-model-invocation", "")).lower() == "true"
        activation = "somente manual (/nome)" if manual else ("automática por descrição ou /nome" if installed else "não ativável (não instalada)")
        portable = "Claude Code e Codex (SKILL.md padrão)"
        if "allowed-tools" in fm or "contem-scripts" in flags:
            portable = "Portável com revisão (scripts ou ferramentas específicas)"
        desc = re.sub(r"\s+", " ", can["descricao"])[:900]
        prev = previous.get(key)
        out.append({
            "id": "skill-" + key, "nome": can["nome"], "tipo": "skill", "descricao": desc,
            "finalidade": desc.split(". ")[0][:220], "categoria": category(key, desc),
            "origem": can["origem"], "caminho_original": can["caminho"], "projeto": pj,
            "projetos": projects, "escopo": scope, "classe_conteudo": cls,
            "versao": can["versao"] or "não informada", "commit": can["commit"], "licenca": can["licenca"],
            "dependencias": sorted({d for c in cs[:3] for d in c["deps"]}),
            "consumidores": dict(sorted(uses.get(key, {}).items(), key=lambda x: -x[1])),
            "status_instalacao": status, "status_homologacao": hs, "evidencia_homologacao": ev,
            "riscos": flags, "conflitos": conflicts, "ativacao": activation, "portabilidade": portable,
            "duplicada": len(cs) > 1, "n_copias": len(cs), "n_variantes": len(variants),
            "tree_hash": can["tree_hash"], "md_hash": can["md_hash"],
            "variantes": [{"md_hash": h, "caminhos": p} for h, p in variants.items()],
            "copias": [{k: c[k] for k in ("caminho", "origem", "status_instalacao", "projeto", "md_hash", "tree_hash", "arquivos", "versao")} for c in cs],
            "alterada_desde_ultimo_lock": bool(prev and prev.get("tree_hash") != can["tree_hash"]),
        })
    same = defaultdict(set)
    for s in out:
        for v in s["variantes"]:
            same[v["md_hash"]].add(s["nome"])
    for s in out:
        other = sorted({n for v in s["variantes"] for n in same[v["md_hash"]]} - {s["nome"]})
        if other:
            s["conflitos"].append("mesmo conteúdo sob outro nome: " + ", ".join(other))
    return out


def folder_for(s):
    if s["status_instalacao"] == "plugin-desativado":
        return "05-Skills-Externas"
    if s["status_instalacao"] == "somente-em-cache-de-ferramenta":
        return "cache (fora da biblioteca)"
    if s["status_instalacao"] == "somente-em-pacote-ou-backup":
        return "10-Arquivo"
    if s["classe_conteudo"] == "confidencial-cliente" or (s["escopo"] == "projeto" and s["classe_conteudo"] != "proprietario"):
        return "03-Skills-de-Projetos"
    if s["classe_conteudo"] == "proprietario":
        return "06-Skills-Proprietarias"
    if s["origem"] in ("claude-chat-sincronizada", "claude-desktop-embutida"):
        return "04-Skills-de-Chat"
    if s["escopo"] == "global" and s["origem"] in ("claude-pessoal", "agents-cli-canonico"):
        return "01-Skills-Mestre" if s["consumidores"] else "02-Skills-Especializadas"
    return "05-Skills-Externas"


def write_indexes(skills, resources, repos):
    folders = defaultdict(list)
    for s in skills:
        folders[s["pasta_biblioteca"]].append(s)
    titles = {"01-Skills-Mestre": "Instaladas globalmente (pessoais) e com uso registrado em sessões",
              "02-Skills-Especializadas": "Instaladas globalmente (pessoais) sem uso registrado: ativar por contexto",
              "03-Skills-de-Projetos": "Exclusivas de projetos ou clientes",
              "04-Skills-de-Chat": "Sincronizadas da conta claude.ai ou embutidas no app",
              "05-Skills-Externas": "Plugins, Codex, outros agentes e fontes de terceiros",
              "06-Skills-Proprietarias": "Autoria própria (Places OS, Agency OS, Renzo, Clickeria, OpenBot)",
              "10-Arquivo": "Encontradas somente em pacotes ZIP ou backups"}
    esc = lambda t: str(t).replace("|", "\\|")
    for f, title in titles.items():
        items = folders.get(f, [])
        lines = [f"# {f}", "", title + ".", "", "> Gerado por `00-Gestao/tools/build.py`. Ponteiros para a fonte canônica; nenhum original foi copiado.", "",
                 f"Total: {len(items)}", "", "| Skill | Categoria | Homologação | Cópias / versões | Fonte canônica |", "|---|---|---|---|---|"]
        lines += [f"| {esc(s['nome'])} | {s['categoria']} | {s['status_homologacao']} | {s['n_copias']} / {s['n_variantes']} | `{esc(s['caminho_original'])}` |" for s in items]
        (HUB / f).mkdir(exist_ok=True)
        (HUB / f / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    kb = [r for r in resources if r["tipo"] in ("base-de-conhecimento", "base-RAG", "metodologia", "referencia", "memoria-de-projeto")]
    lines = ["# 07-Base-de-Conhecimento", "", "Bases, metodologias, referências e memórias (ponteiros; não são skills).", "", f"Total: {len(kb)}", "",
             "| Recurso | Tipo | Projeto | Caminho |", "|---|---|---|---|"]
    lines += [f"| {esc(r['nome'])} | {r['tipo']} | {esc(r['projeto'])} | `{esc(r['caminho'])}` |" for r in kb]
    (HUB / "07-Base-de-Conhecimento").mkdir(exist_ok=True)
    (HUB / "07-Base-de-Conhecimento" / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def v4_data():
    """Registros mestre e documentos do direcionamento V4, para o painel."""
    def j(p, d):
        try:
            return json.loads((HUB / p).read_text(encoding="utf-8-sig"))
        except (OSError, ValueError):
            return d
    bases = sorted((HUB / "10-Arquivo" / "baseline").glob("baseline-*.json"))
    base = json.loads(bases[-1].read_text(encoding="utf-8")) if bases else {}
    ag = j("AGENT-REGISTRY.json", {})
    docs = ["GOLDEN-BASELINE.md", "QUALITY-GATES.md", "EVALS-PLAN.md", "MIGRATION-PLAN.md", "COMPATIBILITY.md", "DECISIONS.md",
            "SECURITY-POLICY.md", "07-Base-de-Conhecimento/Playbooks/PLAYBOOKS-CANDIDATOS.md"]
    return {"tecnologias": j("TECHNOLOGY-REGISTRY.json", {}).get("tecnologias", []), "mcp": j("MCP-REGISTRY.json", {}).get("servidores", []),
            "agentes": ag.get("agentes", []), "subagentes": ag.get("subagentes_disparados_por_pasta_de_sessao", {}),
            "cases": j("CASE-REGISTRY.json", {}).get("cases", []), "places": j("00-Gestao/data/places_os.json", {}),
            "backlog": j("00-Gestao/data/backlog.json", []), "homologacoes": j("08-Homologacao/HOMOLOGACOES.json", {}),
            "tres": j("00-Gestao/data/tres_skills.json", {}).get("skills", []),
            "baseline": {k: base.get(k) for k in ("gerado_em", "ferramentas", "plugins_da_conta")},
            "documentos": {Path(d).name: (HUB / d).read_text(encoding="utf-8") for d in docs if (HUB / d).is_file()}}


def write_panel(registry, painel):
    """PAINEL.html autocontido: dados embutidos, versao enxuta das copias."""
    slim = []
    for sk in registry["skills"]:
        limit = 3 if sk["escopo"] == "cache" else 12
        item = {k: v for k, v in sk.items() if k != "variantes"}
        item["copias"] = [{k: c[k] for k in ("caminho", "origem", "projeto", "md_hash")} for c in sk["copias"][:limit]]
        item["descricao"] = sk["descricao"][:200 if sk["escopo"] == "cache" else 700]
        slim.append(item)
    data = dict(registry, v4=v4_data(), skills=slim, recursos=[dict(r, descricao=r["descricao"][:180]) for r in registry["recursos"]])
    compact = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    template = (painel / "template.html").read_text(encoding="utf-8")
    (HUB / "PAINEL.html").write_text(template.replace("<!--CATALOGO-->", "<script>window.CATALOG=" + compact + ";</script><script>" + (painel / "v4.js").read_text(encoding="utf-8") + "</script>"), encoding="utf-8")


def main():
    scan = json.loads((DATA / "scan.json").read_text(encoding="utf-8"))
    load = lambda n, d: json.loads((DATA / n).read_text(encoding="utf-8")) if (DATA / n).exists() else d
    usage, mcp, repos = load("usage.json", {}), load("mcp.json", {}), load("repos_audit.json", [])
    lock_path = HUB / "skills.lock.json"
    previous = {}
    if lock_path.exists():
        previous = json.loads(lock_path.read_text(encoding="utf-8")).get("skills", {})
    copies, zips = collect_skills(scan)
    skills = group(copies, usage, previous)
    for s in skills:
        s["pasta_biblioteca"] = folder_for(s)
    log("coletando outros recursos")
    resources = collect_resources(scan, mcp)
    names = {s["id"][6:] for s in skills}
    for r in repos:
        r["ja_existentes_com_mesmo_nome"] = sorted(n for n in r.get("nomes_skills", []) if slug(n) in names)
    now = time.strftime("%Y-%m-%dT%H:%M:%S")

    history = load("history.json", [])
    cur = {s["id"][6:]: {"tree_hash": s["tree_hash"], "versao": s["versao"], "caminho": s["caminho_original"]} for s in skills}
    changes = []
    for k in sorted(set(cur) | set(previous)):
        a, b = previous.get(k), cur.get(k)
        if not previous:
            break
        if a is None or b is None or a["tree_hash"] != b["tree_hash"]:
            changes.append({"skill": k, "evento": "adicionada" if a is None else ("removida" if b is None else "alterada"),
                            "de": (a or {}).get("tree_hash", ""), "para": (b or {}).get("tree_hash", "")})
    if not history or changes:
        history.append({"data": now, "total": len(cur), "evento": "linha de base" if not history else "atualização", "mudancas": changes})

    links = [l for r in scan["roots"].values() for l in r["links"]]
    summary = {
        "skills_unicas": len(skills), "copias_skill_md": len(copies),
        "acervo": sum(s["escopo"] != "cache" for s in skills),
        "somente_cache": sum(s["escopo"] == "cache" for s in skills),
        "instaladas": sum(s["status_instalacao"] == "instalada" for s in skills),
        "disponiveis_global_claude": sum(s["status_instalacao"] == "instalada" and s["escopo"] == "global" for s in skills),
        "desativadas": sum(s["status_instalacao"] == "plugin-desativado" for s in skills),
        "somente_projeto": sum(s["escopo"] == "projeto" for s in skills),
        "outros_agentes": sum(s["escopo"] == "global-fora-do-claude" for s in skills),
        "dispersas": sum(s["status_instalacao"] in ("dispersa-nao-instalada", "somente-em-pacote-ou-backup") for s in skills),
        "duplicadas": sum(s["duplicada"] and s["escopo"] != "cache" for s in skills),
        "divergentes": sum(s["n_variantes"] > 1 and s["escopo"] != "cache" for s in skills),
        "outros_recursos": len(resources), "links_de_instalacao": len(links),
        "zips_analisados": len(zips), "sessoes_lidas_para_uso": usage.get("sessoes_lidas", 0),
    }
    cobertura = [{"raiz": r["root"], "ambiente": r["env"], "diretorios": r["dirs"], "achados": len(r["hits"]),
                  "negados": r["denied"][:60], "n_negados": len(r["denied"]), "erros": r["errors"][:20],
                  "n_erros": len(r["errors"]), "truncado": r["truncated"]} for r in scan["roots"].values()]
    registry = {"schema": "skills-hub/1", "gerado_em": now, "varredura_em": scan["generated"], "resumo": summary,
                "skills": skills, "recursos": resources, "repositorios_candidatos": repos, "pacotes_zip": zips,
                "links": links, "mcp_e_hooks": mcp, "cobertura": cobertura,
                "conflitos_comportamentais": RULES["behaviour_conflicts"], "historico": history}
    blob = json.dumps(registry, ensure_ascii=False, indent=1)
    (HUB / "SKILLS-REGISTRY.json").write_text(blob, encoding="utf-8")
    lock_path.write_text(json.dumps({"schema": "skills-lock/1", "gerado_em": now, "skills": cur,
                                     "candidatos_em_quarentena": [{k: r.get(k) for k in ("repo", "commit", "tag", "zip", "sha256")} for r in repos]},
                                    ensure_ascii=False, indent=1), encoding="utf-8")
    (DATA / "history.json").write_text(json.dumps(history, ensure_ascii=False, indent=1), encoding="utf-8")
    painel = HUB / "00-Gestao" / "painel"
    painel.mkdir(parents=True, exist_ok=True)
    write_panel(registry, painel)
    write_indexes(skills, resources, repos)
    print(json.dumps(summary, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
