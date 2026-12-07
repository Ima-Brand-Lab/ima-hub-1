#!/usr/bin/env python3
"""Validador e conferência de retomada de handoff (schema 1). Somente leitura.

  python handoff_check.py validar <handoff.md> --projeto <raiz>
  python handoff_check.py retomar <handoff.md> --projeto <raiz>
  python handoff_check.py gerar-tabela <raiz> <arq1> [<arq2> ...]   (imprime linhas da tabela de arquivos)

Saída 0 = ok, 1 = falhas. Não grava nada; não executa comandos além de `git rev-parse`.
"""
import argparse, hashlib, re, subprocess, sys
from pathlib import Path

KEYS = ["handoff_schema", "id_demanda", "projeto", "data", "agente", "modelo", "ambiente",
        "versao_handoff", "substitui", "dono_de_escrita", "git_commit", "git_branch"]
SECTIONS = ["1. Objetivo", "2. Decisões", "3. Estado operacional", "4. Aprendizados",
            "5. Capacidades utilizadas", "6. Continuidade", "7. Registro de eficiência", "8. Não fazer"]
LABELS = ("[CONFIRMADO]", "[HIPOTESE]", "[PENDENTE]", "[NAO-EXECUTADO]")
CLAIM_SECTIONS = ("2. Decisões", "3. Estado operacional", "4. Aprendizados")
SECRETS = [r"sk-[A-Za-z0-9_\-]{20,}", r"ghp_[A-Za-z0-9]{30,}", r"AKIA[0-9A-Z]{16}",
           r"(?i)\b(password|senha|passwd|api[_-]?key|secret|token)\s*[:=]\s*\S{6,}",
           r"(?i)bearer\s+[A-Za-z0-9._\-]{20,}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
           r"(?i)(cookie|set-cookie)\s*:\s*\S{10,}"]


def parse(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fm = {}
    if m:
        for ln in m.group(1).splitlines():
            if ":" in ln:
                k, v = ln.split(":", 1)
                fm[k.strip()] = v.strip()
    return fm, text[m.end():] if m else text


def sections(body):
    out, cur = {}, None
    for ln in body.splitlines():
        h = re.match(r"##\s+(.*)", ln)
        if h and not ln.startswith("###"):
            cur = h.group(1).strip(); out[cur] = []
        elif cur is not None:
            out[cur].append(ln)
    return out


def sha12(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:12]


def check_files(body, root, errs):
    n = 0
    for ln in body.splitlines():
        if not ln.startswith("|") or set(ln.replace("|", "").strip()) <= set("-: "):
            continue
        c = [x.strip() for x in ln.strip().strip("|").split("|")]
        if len(c) < 4 or c[0] in ("caminho", ""):
            continue
        n += 1
        p = Path(c[0])
        if p.is_absolute() or ".." in p.parts:
            errs.append(f"caminho não relativo: {c[0]}"); continue
        f = Path(root) / p
        if not f.is_file():
            errs.append(f"arquivo citado não existe: {c[0]}"); continue
        if c[2] and c[2] not in ("-", "n/a") and not sha12(f).startswith(c[2][:12]):
            errs.append(f"hash diverge: {c[0]} (handoff {c[2]} ≠ atual {sha12(f)})")
    return n


def check_git(fm, root, errs, notes):
    want = fm.get("git_commit", "")
    if want in ("", "sem-git"):
        notes.append("git: handoff declara sem-git"); return
    try:
        cur = subprocess.run(["git", "-C", str(root), "rev-parse", "--short", "HEAD"],
                             capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception as e:
        errs.append(f"git indisponível: {e}"); return
    if not cur:
        errs.append("handoff cita commit, mas a raiz não é repositório Git")
    elif not (cur.startswith(want) or want.startswith(cur)):
        errs.append(f"commit diverge: handoff {want} ≠ atual {cur}")


def validar(path, root, modo):
    text = Path(path).read_text(encoding="utf-8")
    fm, body = parse(text)
    errs, notes = [], []
    if modo == "validar":
        for k in KEYS:
            if not fm.get(k):
                errs.append(f"campo de identificação ausente/vazio: {k}")
        if fm.get("handoff_schema") not in (None, "1"):
            errs.append("handoff_schema desconhecido")
        sec = sections(body)
        for s in SECTIONS:
            if not any(h.startswith(s) for h in sec):
                errs.append(f"seção ausente: {s}")
        for h, lines in sec.items():
            if h.startswith(CLAIM_SECTIONS):
                for ln in lines:
                    t = ln.strip()
                    if not t.startswith("- "):
                        continue
                    rest = t[2:]
                    val = rest.split(":", 1)[1].strip() if ":" in rest else rest
                    if not val:
                        continue
                    if not any(l in t for l in LABELS):
                        errs.append(f"afirmação sem rótulo em '{h}': {t[:70]}")
        for pat in SECRETS:
            if re.search(pat, text):
                errs.append(f"possível segredo detectado (padrão {pat[:25]}…)")
        nxt = [l for l in sections(body).get("6. Continuidade", []) if "Próxima ação exata" in l]
        if not nxt or not nxt[0].split(":", 1)[-1].replace("**", "").strip():
            errs.append("'Próxima ação exata' vazia")
    n = check_files(body, root, errs)
    notes.append(f"arquivos conferidos: {n}")
    check_git(fm, root, errs, notes)
    return errs, notes, fm, body


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["validar", "retomar", "gerar-tabela"])
    ap.add_argument("alvo")
    ap.add_argument("extras", nargs="*")
    ap.add_argument("--projeto", default=".")
    a = ap.parse_args()
    if a.cmd == "gerar-tabela":
        for f in a.extras:
            p = Path(a.alvo) / f
            print(f"| {f} | produzido | {sha12(p)} | 1 |")
        return 0
    errs, notes, fm, body = validar(a.alvo, a.projeto, a.cmd)
    for n in notes:
        print("·", n)
    for e in errs:
        print("FALHA:", e)
    if a.cmd == "retomar" and not errs:
        for l in sections(body).get("6. Continuidade", []):
            if "Próxima ação exata" in l:
                print("PRÓXIMA AÇÃO:", l.split(":", 1)[-1].replace("**", "").strip())
    print("RESULTADO:", "OK" if not errs else f"{len(errs)} falha(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
