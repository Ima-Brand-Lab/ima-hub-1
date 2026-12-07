"""Preservacao local, versionada e sanitizada do ecossistema pessoal de IA.

  python preservar.py                    SIMULACAO: lista o que entraria, por categoria
  python preservar.py gravar             grava uma versao nova (nunca apaga nem altera as anteriores)
  python preservar.py verificar          confere os objetos da versao mais nova
  python preservar.py ensaiar            restaura a versao mais nova numa pasta VAZIA de ensaio e confere
  python preservar.py restaurar PASTA    restaura numa pasta vazia (nunca por cima do ambiente em uso)
  python preservar.py portatil           SIMULA a futura versao portatil (nao grava pacote)

Destino e raizes: preservar_config.json. So le as origens. Credenciais, cookies, sessoes autenticadas,
bancos de estado e o ambiente Places OS ficam de fora. A remocao de segredos em texto e por padroes:
reduz o risco, nao o elimina. Trate a copia como material sensivel.
"""
import collections, fnmatch, gzip, hashlib, json, os, re, shutil, sqlite3, sys, time
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]
H = Path(os.environ["USERPROFILE"])
LOCAL = Path(os.environ["LOCALAPPDATA"])
CFG = json.loads((Path(__file__).with_name("preservar_config.json")).read_text(encoding="utf-8"))
DEST = Path(CFG["destino"])
REGRAS = "preservar/2"

PLACES = re.compile(r"PLACES[_\- ]?OS(?![A-Za-z])|PLACES[_\-]HOMOLOG|Places-OS-Integracao|places_os\.json", re.I)
SKIP_DIRS = {"node_modules", "__pycache__", ".git", ".venv", "venv", "site-packages", ".tmp", "tmp", "cache", ".cache"}
SEGREDO_NOME = re.compile(r"^(\.credentials\.json|auth\.json|\.env($|\..*)|id_rsa.*|id_ed25519.*|\.netrc|\.npmrc|\.pypirc)$|"
                          r"\.(pem|key|pfx|p12|kdbx|sqlite|sqlite3|db|sqlite-wal|sqlite-shm)$|"
                          r"(credential|secret|cookie|token)[^/]*\.(json|txt|ya?ml|ini|cfg|toml|xml)$|^(cookies?|tokens?)$", re.I)
NAO_SEGREDO = re.compile(r"design[-_. ]?tokens?|tokens?[-_. ]?design", re.I)
TEXTO = {".md", ".txt", ".json", ".jsonl", ".toml", ".yaml", ".yml", ".ini", ".cfg", ".py", ".js", ".mjs", ".cjs", ".ts", ".ps1",
         ".sh", ".bat", ".cmd", ".html", ".css", ".jsx", ".tsx", ".xml", ".csv", ".env", ""}

# formatos de segredo reconheciveis: aplicados a todo arquivo de texto
FORTES = [("anthropic", r"sk-ant-[A-Za-z0-9_\-]{20,}"), ("openai", r"\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_\-]{32,}"),
          ("github", r"\bgh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}"), ("google", r"AIza[0-9A-Za-z_\-]{35}|ya29\.[0-9A-Za-z_\-]{30,}"),
          ("slack", r"xox[baprs]-[0-9A-Za-z\-]{20,}"), ("aws", r"\bAKIA[0-9A-Z]{16}\b"), ("clickup", r"\bpk_[0-9]{5,}_[A-Z0-9]{25,}"),
          ("meta", r"\bEAA[A-Za-z0-9]{80,}"), ("huggingface", r"\bhf_[A-Za-z0-9]{30,}"), ("chave-hex", r"\bsk_[a-f0-9]{40,}"),
          ("jwt", r"eyJ[A-Za-z0-9_\-]{12,}\.eyJ[A-Za-z0-9_\-]{12,}\.[A-Za-z0-9_\-]{10,}"),
          ("chave-privada", r"-----BEGIN [A-Z ]{0,30}PRIVATE KEY-----[\s\S]{0,8000}?-----END [A-Z ]{0,30}PRIVATE KEY-----")]
# padroes de contexto: aplicados a historicos, memorias, configuracoes e documentos (nao a codigo de skills)
CONTEXTO = [("bearer", r"(?i)(bearer\s+)[A-Za-z0-9._~+/\-]{24,}=*"),
            ("url-com-senha", r"(?i)([a-z][a-z0-9+.\-]{2,12}://)[^/\s:@\"'\\]{1,80}:[^/\s@\"'\\]{3,80}(?=@)"),
            ("cookie", r"(?i)((?:set-)?cookie\\{0,4}[\"']?\s*:\s*\\{0,4}[\"']?)[^\"'\\\r\n]{20,}"),
            ("campo-segredo", r"(?i)((?:password|passwd|senha|client[_\-]?secret|api[_\-]?key|access[_\-]?token|refresh[_\-]?token|auth[_\-]?token|session[_\-]?(?:key|token)|authorization)"
                              r"\\{0,4}[\"']?\s*[:=]\s*\\{0,4}[\"']?)(?!(?:process|os|env|self|this|null|none|true|false|undefined|string)\b)[A-Za-z0-9+/_\-.!@#%^&*]{12,}")]
ISOLADO = {"google", "aws", "meta", "clickup", "huggingface", "chave-hex"}
RX_FORTES = [(n, re.compile(r"(?<![A-Za-z0-9+/])(?:" + p + r")(?![A-Za-z0-9+/])" if n in ISOLADO else p)) for n, p in FORTES]
RX_CONTEXTO = [(n, re.compile(p)) for n, p in CONTEXTO]
CHAVE_SEGREDO = re.compile(r"(pass|senha|secret|token|api[_\-]?key|authorization|cookie|credential)", re.I)


def limpar(texto, contexto, conta):
    for n, rx in RX_FORTES:
        texto, k = rx.subn(f"<REMOVIDO:{n}>", texto)
        if k:
            conta[n] += k
    if contexto:
        for n, rx in RX_CONTEXTO:
            texto, k = rx.subn(lambda m, n=n: m.group(1) + f"<REMOVIDO:{n}>", texto)
            if k:
                conta[n] += k
    return texto


def limpar_json(obj, conta, dentro=False):
    """Em configuracoes: apaga valores de env, headers e chaves com nome de segredo."""
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            sensivel = dentro or k.lower() in ("env", "headers")
            if isinstance(v, str) and (sensivel or CHAVE_SEGREDO.search(k)) and not re.fullmatch(r"\$\{[^}]+\}|0|1|true|false|", v, re.I):
                out[k] = "<REMOVIDO:valor-de-configuracao>"
                conta["valor-de-configuracao"] += 1
            else:
                out[k] = limpar_json(v, conta, sensivel)
        return out
    if isinstance(obj, list):
        return [limpar_json(x, conta, dentro) for x in obj]
    return limpar(obj, True, conta) if isinstance(obj, str) else obj


def eh_segredo(nome):
    return bool(SEGREDO_NOME.search(nome)) and not NAO_SEGREDO.search(nome)


def andar(base, filtro=None, prof=99, fora=None):
    if base.is_file():
        yield base
        return
    if not base.is_dir():
        return
    n0 = len(base.parts)
    for r, ds, fs in os.walk(base):
        d = Path(r)
        ds[:] = sorted(x for x in ds if x not in SKIP_DIRS and not PLACES.search(x) and len(d.parts) - n0 < prof
                       and not os.path.isjunction(d / x) and not os.path.islink(d / x))
        for n in sorted(fs):
            p = d / n
            if n == "desktop.ini" or (filtro and not filtro(p)):
                continue
            if PLACES.search(n):
                if fora is not None:
                    fora["places-os"] += 1
                continue
            if eh_segredo(n):
                if fora is not None:
                    fora["nome-de-segredo"] += 1
                continue
            yield p


def escreve_em_places(f):
    """Historico de sessao que GRAVOU no Places OS e historico de desenvolvimento dele: fica fora."""
    alvo = re.compile(r'"name"\s*:\s*"(?:Edit|Write|NotebookEdit)"\s*,\s*"input"\s*:\s*\{\s*"(?:file|notebook)_path"\s*:\s*"([^"]+)"')
    try:
        with open(f, encoding="utf-8", errors="replace") as h:
            for linha in h:
                if '"tool_use"' in linha and any(re.search(r"PLACES_OS|PLACES_HOMOLOG", m, re.I) for m in alvo.findall(linha)):
                    return True
    except OSError:
        return False
    return False


def raizes_de_projeto():
    """Pastas de trabalho reais, lidas do campo cwd das sessoes (sem presumir letras de unidade)."""
    out = {}
    for d in sorted((H / ".claude" / "projects").iterdir()):
        for f in sorted(d.glob("*.jsonl"))[:3]:
            cwd = None
            with open(f, encoding="utf-8", errors="replace") as h:
                for i, linha in enumerate(h):
                    m = re.search(r'"cwd":"((?:[^"\\]|\\.)*)"', linha)
                    if m:
                        cwd = json.loads('"' + m.group(1) + '"')
                        break
                    if i > 60:
                        break
            if cwd:
                out[cwd] = d.name
                break
    ok, motivo = [], []
    for c in out:
        p = Path(c)
        if PLACES.search(c):
            motivo.append((c, "Places OS"))
        elif len(p.parts) <= 2 or p == H or c.lower().startswith(str(H / "appdata").lower()) or "scratch" in c.lower() or "openbot" in c.lower():
            motivo.append((c, "temporaria, ampla ou de automacao"))
        elif p == HUB:
            motivo.append((c, "o proprio Hub (categoria hub)"))
        elif not p.is_dir():
            motivo.append((c, "inacessivel agora"))
        else:
            ok.append(p)
    ok = [p for p in ok if not any(q != p and q in p.parents for q in ok)]
    return ok, motivo


DOC_PROJETO = re.compile(r"^(CLAUDE|AGENTS|GEMINI|HANDOFF|SKILLS_USO|README|LEIA)[^/\\]*\.md$|(STATUS|DECIS|DECISION|GATES|QA|REGISTRO|PLAYBOOK|METODO|APRENDIZ|BRIEF)[^/\\]*\.md$|^\.mcp\.json$|^settings(\.local)?\.json$", re.I)


def doc_de_projeto(p):
    dot = any(x == ".claude" for x in p.parts)
    if dot and p.suffix == ".md" and any(x in ("agents", "commands") for x in p.parts):
        return True
    if p.name.lower().startswith("settings"):
        return dot
    return bool(DOC_PROJETO.search(p.name))


def fontes(fora):
    """Gera (categoria, rotulo_da_raiz, caminho_relativo, arquivo, modo)."""
    def de(cat, base, rot, modo, filtro=None, prof=99):
        for f in andar(base, filtro, prof, fora):
            yield cat, rot, (f.name if base.is_file() else f.relative_to(base).as_posix()), f, modo

    c, x = H / ".claude", H / ".codex"
    yield from de("instrucoes", c / "CLAUDE.md", "claude", "texto")
    yield from de("instrucoes", c / "clickeria", "claude/clickeria", "texto")
    yield from de("instrucoes", c / "design-systems", "claude/design-systems", "texto")
    yield from de("instrucoes", x / "AGENTS.md", "codex", "texto")
    yield from de("configuracoes", c / "settings.json", "claude", "json")
    yield from de("configuracoes", x / "config.toml", "codex", "texto")
    yield from de("configuracoes", LOCAL / "Claude-Data", "claude-app", "json", lambda p: p.name == "claude_desktop_config.json", 2)
    yield from de("skills", c / "skills", "claude/skills", "codigo")
    yield from de("skills", H / ".agents", "agents-cli", "codigo")
    yield from de("skills", x / "skills", "codex/skills", "codigo")
    yield from de("agentes", c / "agents", "claude/agents", "texto")
    yield from de("plugins", c / "plugins" / "synced", "claude/plugins-synced", "codigo")
    yield from de("plugins", x / "plugins", "codex/plugins", "codigo")
    yield from de("automacoes", x / "automations", "codex/automations", "texto")
    yield from de("automacoes", c / "scheduled-tasks", "claude/scheduled-tasks", "texto")
    pj = c / "projects"
    yield from de("memorias", pj, "claude/projects", "texto", lambda p: "memory" in p.parts and not PLACES.search(str(p)))
    for d in sorted(pj.iterdir()):
        if PLACES.search(d.name):
            fora["places-os"] += 1
            continue
        for cat, rot, rel, f, modo in de("historicos", d, f"claude/projects/{d.name}", "historico",
                                         lambda p: p.suffix in (".jsonl", ".json", ".txt", ".md") and "memory" not in p.parts):
            if f.suffix == ".jsonl" and escreve_em_places(f):
                fora["historico-que-gravou-no-places-os"] += 1
                continue
            yield cat, rot, rel, f, modo
    for sub in ("sessions", "archived_sessions"):
        for cat, rot, rel, f, modo in de("historicos", x / sub, f"codex/{sub}", "historico", lambda p: p.suffix == ".jsonl"):
            if escreve_em_places(f):
                fora["historico-que-gravou-no-places-os"] += 1
                continue
            yield cat, rot, rel, f, modo
    for p in raizes_de_projeto()[0] + [Path(r) for r in CFG.get("raizes_extras", []) if Path(r).is_dir()]:
        rot = "projetos/" + re.sub(r"[^A-Za-z0-9]+", "-", str(p)).strip("-")[-90:]
        yield from de("projetos", p, rot, "texto", doc_de_projeto, CFG.get("profundidade_projetos", 4))
    quarent = lambda p: not any(k in p.parts for k in ("09-Quarentena", "backups", "node_modules")) and p.stat().st_size < 20e6
    yield from de("hub", HUB, "hub", "texto", quarent)


def extratos(conta):
    """Conteudo derivado de arquivos que NAO podem ser copiados inteiros."""
    try:
        cj = json.loads((H / ".claude.json").read_text(encoding="utf-8"))
        ex = {"mcpServers": cj.get("mcpServers", {}),
              "projetos": {k: {c: v[c] for c in ("mcpServers", "enabledMcpjsonServers", "disabledMcpjsonServers") if v.get(c)}
                           for k, v in cj.get("projects", {}).items() if not PLACES.search(k)}}
        ex["projetos"] = {k: v for k, v in ex["projetos"].items() if v}
        yield "configuracoes", "extratos", "mcp-de-claude-json.json", json.dumps(limpar_json(ex, conta), ensure_ascii=False, indent=1).encode()
    except (OSError, ValueError):
        pass
    db = H / ".codex" / "memories_1.sqlite"
    if db.is_file():
        try:
            con = sqlite3.connect(db.as_uri() + "?mode=ro", uri=True)
            out = {}
            for (t,) in con.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%' and name not like '_sqlx%'"):
                cur = con.execute(f'select * from "{t}"')
                cols = [d[0] for d in cur.description]
                out[t] = [dict(zip(cols, (v if not isinstance(v, bytes) else "<binario>" for v in r))) for r in cur]
            con.close()
            yield "memorias", "extratos", "codex-memorias.json", limpar(json.dumps(out, ensure_ascii=False, default=str, indent=1), True, conta).encode()
        except sqlite3.Error as e:
            print("AVISO: memorias do Codex nao exportadas:", e)


def conteudo(f, modo, conta):
    b = f.read_bytes()
    if f.suffix.lower() not in TEXTO or b"\0" in b[:4096]:
        return b
    t = b.decode("utf-8", "surrogateescape")
    if modo == "json" or f.name in (".mcp.json", "mcp.json") or (modo == "texto" and f.name.startswith("settings") and f.suffix == ".json"):
        try:
            return json.dumps(limpar_json(json.loads(t.lstrip("\ufeff")), conta), ensure_ascii=False, indent=2).encode("utf-8", "surrogateescape")
        except ValueError:
            pass
    if f.suffix == ".toml":
        t = re.sub(r'(?im)^(\s*[\w."\-]*(?:token|secret|key|pass|authorization|cookie)[\w."\-]*\s*=\s*).+$', r'\1"<REMOVIDO:toml>"', t)
    antes = sum(conta.values())
    novo = limpar(t, modo in ("texto", "historico", "json"), conta)
    return b if sum(conta.values()) == antes and f.suffix != ".toml" else novo.encode("utf-8", "surrogateescape")


def destino_seguro():
    s = str(DEST.resolve())
    assert not PLACES.search(s), "destino nao pode ficar no ambiente Places OS"
    assert not s.lower().startswith(str(HUB.anchor).lower()), "destino nao pode ficar na mesma unidade sincronizada do Hub"
    assert DEST.is_dir(), f"crie e proteja a pasta de destino antes: {DEST}"


def versoes():
    return sorted(p for p in (DEST / "versoes").glob("*") if (p / "manifesto.json").is_file())


def objeto(h):
    return DEST / "objetos" / h[:2] / (h + ".gz")


def guardar(b):
    h = hashlib.sha256(b).hexdigest()
    o = objeto(h)
    if not o.exists():
        o.parent.mkdir(parents=True, exist_ok=True)
        tmp = o.with_suffix(".parcial")
        with gzip.open(tmp, "wb", compresslevel=5) as g:
            g.write(b)
        os.replace(tmp, o)
    return h


def gravar():
    destino_seguro()
    ant = {}
    if versoes():
        m = json.loads((versoes()[-1] / "manifesto.json").read_text(encoding="utf-8"))
        if m["regras"] == REGRAS:
            ant = {(i["raiz"], i["caminho"]): i for i in m["itens"]}
    itens, fora, conta, falhas = [], collections.Counter(), collections.Counter(), []
    for cat, rot, rel, f, modo in fontes(fora):
        try:
            st = f.stat()
            a = ant.get((rot, rel))
            if a and a.get("origem_tamanho") == st.st_size and a.get("origem_mtime") == int(st.st_mtime) and objeto(a["sha256"]).exists():
                itens.append(a)
                continue
            c = collections.Counter()
            b = conteudo(f, modo, c)
            conta.update(c)
            itens.append({"categoria": cat, "raiz": rot, "caminho": rel, "origem": str(f), "sha256": guardar(b), "tamanho": len(b),
                          "origem_tamanho": st.st_size, "origem_mtime": int(st.st_mtime), "removidos": dict(c)})
        except (OSError, MemoryError) as e:
            falhas.append(f"{f}: {type(e).__name__}")
    for cat, rot, rel, b in extratos(conta):
        itens.append({"categoria": cat, "raiz": rot, "caminho": rel, "origem": "(extrato)", "sha256": guardar(b), "tamanho": len(b), "removidos": {}})
    nome = time.strftime("%Y%m%d-%H%M%S")
    v = DEST / "versoes" / nome
    v.mkdir(parents=True)
    removidos = collections.Counter()
    for i in itens:
        removidos.update(i.get("removidos", {}))
    res = resumo(itens)
    man = {"regras": REGRAS, "versao": nome, "computador": os.environ.get("COMPUTERNAME"), "resumo": res, "fora": dict(fora),
           "segredos_removidos": dict(removidos), "falhas": falhas, "raizes_nao_lidas": raizes_de_projeto()[1], "itens": itens}
    (v / "manifesto.json").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    (v / "manifesto.sha256").write_text(hashlib.sha256((v / "manifesto.json").read_bytes()).hexdigest(), encoding="utf-8")
    print(json.dumps({k: man[k] for k in ("versao", "resumo", "fora", "segredos_removidos")}, ensure_ascii=False, indent=1))
    print("falhas:", len(falhas), falhas[:8])


def resumo(itens):
    r = {}
    for i in itens:
        x = r.setdefault(i["categoria"], {"arquivos": 0, "MB": 0})
        x["arquivos"] += 1
        x["MB"] += i["tamanho"] / 1e6
    for x in r.values():
        x["MB"] = round(x["MB"], 1)
    return r


def ultima():
    destino_seguro()
    assert versoes(), "nenhuma versao gravada"
    v = versoes()[-1]
    assert hashlib.sha256((v / "manifesto.json").read_bytes()).hexdigest() == (v / "manifesto.sha256").read_text().strip(), "manifesto alterado"
    return json.loads((v / "manifesto.json").read_text(encoding="utf-8"))


def verificar():
    m = ultima()
    ruins, vistos = [], set()
    for i in m["itens"]:
        h = i["sha256"]
        if h in vistos:
            continue
        vistos.add(h)
        try:
            with gzip.open(objeto(h), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != h:
                    ruins.append(i["caminho"])
        except OSError:
            ruins.append(i["caminho"])
    print(f"versao {m['versao']}: {len(m['itens'])} arquivos, {len(vistos)} objetos, {len(ruins)} com problema", ruins[:5])
    return not ruins


def restaurar(alvo):
    m = ultima()
    alvo = Path(alvo).resolve()
    assert not alvo.exists() or not any(alvo.iterdir()), "a pasta de restauracao precisa estar vazia"
    assert not str(alvo).lower().startswith(str(H / ".claude").lower()) and not PLACES.search(str(alvo)), "nunca restaurar sobre o ambiente em uso"
    nomes, ok, ruins = {}, 0, []
    for n, i in enumerate(m["itens"]):
        # caminho curto na restauracao, para nao estourar o limite do Windows; o mapa guarda a origem
        rel = Path(i["categoria"]) / i["raiz"] / i["caminho"]
        p = alvo / rel
        if len(str(p)) > 240:
            p = alvo / "caminhos-longos" / f"{n}{Path(i['caminho']).suffix}"
            nomes[p.name] = rel.as_posix()
        try:
            p.parent.mkdir(parents=True, exist_ok=True)
            with gzip.open(objeto(i["sha256"]), "rb") as g:
                p.write_bytes(g.read())
            if hashlib.sha256(p.read_bytes()).hexdigest() == i["sha256"]:
                ok += 1
            else:
                ruins.append(str(rel))
        except OSError as e:
            ruins.append(f"{rel}: {type(e).__name__}")
    (alvo / "mapa-caminhos-longos.json").write_text(json.dumps(nomes, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"restaurados e conferidos: {ok} de {len(m['itens'])}; problemas: {len(ruins)}", ruins[:5])
    return alvo, ok, ruins


def ensaiar():
    alvo = DEST / "ensaio" / time.strftime("%Y%m%d-%H%M%S")
    alvo, ok, ruins = restaurar(alvo)
    # confere se as skills restauradas tem o mesmo retrato do Golden Baseline
    sys.path.insert(0, str(Path(__file__).parent))
    import baseline
    bases = sorted((HUB / "10-Arquivo" / "baseline").glob("baseline-*.json"))
    b = json.loads(bases[-1].read_text(encoding="utf-8"))
    r = baseline.skills_in(alvo / "skills" / "claude" / "skills")
    iguais = [n for n, v in b["skills_pessoais"].items() if r.get(n, {}).get("hash") == v["hash"]]
    difer = sorted(set(b["skills_pessoais"]) - set(iguais))
    # configuracoes restauradas continuam legiveis
    legiveis = {}
    for p in (alvo / "configuracoes").rglob("*.json"):
        try:
            json.loads(p.read_text(encoding="utf-8-sig"))
            legiveis[p.name] = True
        except ValueError:
            legiveis[p.name] = False
    out = {"versao": ultima()["versao"], "arquivos_conferidos": ok, "problemas": ruins[:20],
           "skills_pessoais_identicas_ao_baseline": f"{len(iguais)} de {len(b['skills_pessoais'])}", "skills_diferentes": difer,
           "configuracoes_json_legiveis": legiveis, "pasta": str(alvo),
           "nao_comprovado": "funcionamento do Claude, plugins, skills ou conectores a partir desta copia"}
    (DEST / "ensaio" / (alvo.name + ".json")).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))


def portatil():
    """Simulacao da versao portatil: somente metodo proprio, sem historico, memoria, cliente nem terceiros."""
    permitido = CFG["portatil_incluir"]
    clientes = re.compile("|".join(map(re.escape, CFG["portatil_marcas_de_confidencial"])), re.I)
    caminho = re.compile(r"(?<![A-Za-z])[A-Z]:\\")
    limpos, revisar, conta = [], collections.defaultdict(list), collections.Counter()
    for f in andar(HUB, None, 99, conta):
        rel = f.relative_to(HUB).as_posix()
        if not any(fnmatch.fnmatch(rel, g) for g in permitido):
            continue
        t = f.read_text(encoding="utf-8", errors="replace")
        c = collections.Counter()
        limpar(t, True, c)
        motivos = [n for n, cond in (("possivel-segredo", c), ("cliente-ou-projeto", clientes.search(t)),
                                     ("caminho-deste-computador", caminho.search(t))) if cond]
        if motivos:
            for m in motivos:
                revisar[m].append(rel)
        else:
            limpos.append(rel)
    nrev = len({x for v in revisar.values() for x in v})
    print(f"candidatos: {len(limpos) + nrev} | prontos como estao: {len(limpos)} | precisam de sanitizacao: {nrev}")
    for m, v in revisar.items():
        print(f"  {m}: {len(v)}", v[:6])
    print("prontos:", limpos)
    print("SIMULACAO: nenhum pacote gravado.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cmd = sys.argv[1] if len(sys.argv) > 1 else "simular"
    if cmd == "simular":
        fora = collections.Counter()
        itens = [{"categoria": c, "tamanho": f.stat().st_size} for c, _, _, f, _ in fontes(fora)]
        print(json.dumps(resumo(itens), ensure_ascii=False, indent=1))
        print("fora:", dict(fora))
        ok, motivo = raizes_de_projeto()
        print("raizes de projeto:", *ok, sep="\n  ")
        print("raizes nao lidas:", *motivo, sep="\n  ")
        print("destino:", DEST, "| SIMULACAO: nada foi gravado.")
    elif cmd == "restaurar":
        restaurar(sys.argv[2])
    else:
        {"gravar": gravar, "verificar": verificar, "ensaiar": ensaiar, "portatil": portatil}[cmd]()
