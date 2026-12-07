"""Backup somente-leitura das instalacoes globais antes de qualquer mudanca.

  python backup.py            lista o que seria copiado (simulacao)
  python backup.py --executar grava ZIP + SHA-256 em 10-Arquivo/backups
Nunca restaura nem apaga. Arquivos sensiveis sao excluidos.
"""
import argparse, hashlib, os, re, sys, time, zipfile
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]
H = Path(os.path.expandvars("%USERPROFILE%"))
SOURCES = [H / ".claude" / "skills", H / ".agents", H / ".codex" / "skills", H / ".claude" / "clickeria",
           H / ".claude" / "CLAUDE.md", H / ".claude" / "settings.json"]
SKIP = {"node_modules", "__pycache__", ".git", ".venv", "venv", "Scripts", "Lib"}
SECRET = re.compile(r"(credential|secret|token|cookie|^\.env|auth\.json|\.pem$|\.key$)", re.I)
DESIGN_TOKENS = re.compile(r"(design.*token.*|token.*design.*)\.(md|py|css)$|design_system_tokens", re.I)


def sensitive(n):
    return bool(SECRET.search(n)) and not DESIGN_TOKENS.search(n)


def files():
    for s in SOURCES:
        if s.is_file():
            yield s
        elif s.is_dir():
            for root, dirs, names in os.walk(s):
                dirs[:] = [d for d in dirs if d not in SKIP]
                for n in names:
                    if not sensitive(n):
                        yield Path(root) / n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--executar", action="store_true")
    a = ap.parse_args()
    lst = list(files())
    size = sum(f.stat().st_size for f in lst if f.exists())
    print(f"{len(lst)} arquivos, {size / 1e6:.1f} MB")
    if not a.executar:
        print("simulação: use --executar para gravar")
        return
    dest = HUB / "10-Arquivo" / "backups"
    dest.mkdir(parents=True, exist_ok=True)
    z = dest / f"instalacoes-globais-{time.strftime('%Y%m%d-%H%M%S')}.zip"
    with zipfile.ZipFile(z, "x", zipfile.ZIP_DEFLATED) as zf:
        for f in lst:
            try:
                zf.write(f, str(f.relative_to(H)))
            except OSError as e:
                print("não copiado:", f, type(e).__name__)
    digest = hashlib.sha256(z.read_bytes()).hexdigest()
    Path(str(z) + ".sha256").write_text(f"{digest}  {z.name}\n", encoding="utf-8")
    print(z, digest)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
