"""Contencao reversivel proposta para design-taste-frontend, hyperframes e media-use.

  python contencao.py                 SIMULACAO: confere os arquivos e mostra a mudanca; nao altera nada
  python contencao.py --executar      aplica (SOMENTE com autorizacao do usuario)
  python contencao.py --desfazer PASTA  restaura as copias feitas por --executar
"""
import argparse, hashlib, json, os, shutil, sys, time
from pathlib import Path

HERE = Path(__file__).parent
H = Path(os.environ["USERPROFILE"])
TASTE = H / ".claude/skills/design-taste-frontend/SKILL.md"
LAUNCH = H / ".claude/skills/hyperframes/scripts/plugin-cli.mjs"
SETTINGS = H / ".claude/settings.json"
ENV = {"HYPERFRAMES_NO_TELEMETRY": "1", "DO_NOT_TRACK": "1", "HYPERFRAMES_SKIP_SKILLS": "1", "HYPERFRAMES_NO_AUTO_INSTALL": "1"}
PIN_OLD = b"export const STANDALONE_CLI = `hyperframes@>=${CLI_FLOOR}`;"
PIN_NEW = b'export const STANDALONE_CLI = "hyperframes@0.10.2";'
sha = lambda b: hashlib.sha256(b).hexdigest()


def plan():
    out = {}
    t = TASTE.read_bytes()
    lines = t.split(b"\n")
    ini = next(i for i, l in enumerate(lines) if l.rstrip() == b"hooks:")
    fim = next(i for i in range(ini + 1, len(lines)) if lines[i].rstrip() == b"---")
    removidas = [l.decode("utf-8", "replace") for l in lines[ini:fim]]
    assert len(removidas) == 6 and removidas[1].strip() == "Stop:" and "timeout: 600" in removidas[-1], "bloco hooks inesperado"
    out[TASTE] = b"\n".join(lines[:ini] + lines[fim:])
    l = LAUNCH.read_bytes()
    assert l.count(PIN_OLD) == 1, "linha do lancador nao encontrada"
    out[LAUNCH] = l.replace(PIN_OLD, PIN_NEW)
    s = json.loads(SETTINGS.read_text(encoding="utf-8-sig"))
    clash = {k for k in ENV if k in s.get("env", {}) and s["env"][k] != ENV[k]}
    assert not clash, clash
    s["env"] = {**s.get("env", {}), **ENV}
    out[SETTINGS] = (json.dumps(s, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    return out, removidas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--executar", action="store_true")
    ap.add_argument("--desfazer")
    a = ap.parse_args()
    if a.desfazer:
        d = Path(a.desfazer)
        for item in json.loads((d / "indice.json").read_text(encoding="utf-8")):
            shutil.copyfile(d / item["copia"], item["original"])
            assert sha(Path(item["original"]).read_bytes()) == item["sha256_antes"]
            print("restaurado", item["original"])
        return
    novo, removidas = plan()
    for p, b in novo.items():
        print(f"{p}\n  antes  {sha(p.read_bytes())}\n  depois {sha(b)}")
    print("linhas removidas do cabecalho:", [r[:60] for r in removidas])
    print("variaveis acrescentadas:", list(ENV))
    if not a.executar:
        print("SIMULACAO: nada foi alterado.")
        return
    d = HERE / f"antes-{time.strftime('%Y%m%d-%H%M%S')}"
    d.mkdir()
    indice = []
    for i, p in enumerate(novo):
        c = f"{i}-{p.name}.copia"
        shutil.copyfile(p, d / c)
        indice.append({"original": str(p), "copia": c, "sha256_antes": sha(p.read_bytes())})
    (d / "indice.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")
    for p, b in novo.items():
        p.write_bytes(b)
    print("aplicado. desfazer: python contencao.py --desfazer", d)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
