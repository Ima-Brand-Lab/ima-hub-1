"""Aplica a proposta autorizada (2026-12-05) em ~/.claude/settings.json, com copia previa.

Aborta se o arquivo atual divergir do que a proposta pressupunha.
"""
import hashlib, json, os, shutil, time
from pathlib import Path

here = Path(__file__).parent
target = Path(os.path.expandvars("%USERPROFILE%")) / ".claude" / "settings.json"
cur = json.loads(target.read_text(encoding="utf-8-sig"))
new = json.loads((here / "settings.proposto.json").read_text(encoding="utf-8"))
keys = ("enabledPlugins", "env")
if {k: v for k, v in new.items() if k not in keys} != cur or any(k in cur for k in keys):
    raise SystemExit("settings.json mudou desde a proposta: nada aplicado")
copy = here / f"settings.antes-{time.strftime('%Y%m%d-%H%M%S')}.json"
shutil.copy2(target, copy)
target.write_bytes((here / "settings.proposto.json").read_bytes())
after = json.loads(target.read_text(encoding="utf-8"))
assert after == new and after["skillOverrides"] == cur["skillOverrides"]
print("copia:", copy.name, hashlib.sha256(copy.read_bytes()).hexdigest()[:16])
print("aplicado; skillOverrides preservado:", len(after["skillOverrides"]))
print(json.dumps({k: after[k] for k in keys}, indent=1))

hub = here.parents[1]


def sub(name, old, new_text):
    p = hub / name
    s = p.read_text(encoding="utf-8")
    assert old in s, (name, old)
    p.write_text(s.replace(old, new_text, 1), encoding="utf-8")


sub("08-Homologacao/superpowers/PROPOSTA.md", "**Estado: preparada em 2026-12-05. NÃO aplicada.**",
    f"**Estado: APLICADA em 2026-12-05, com autorização do usuário. Teste em sessão nova: pendente.** Cópia anterior: `{copy.name}`.")
sub("PROJECT-STATUS.md", "Proposta pronta, não aplicada: `08-Homologacao/superpowers/PROPOSTA.md`.",
    "Restrição aplicada em 2026-12-05; falta testar em sessão nova (`08-Homologacao/superpowers/PROPOSTA.md`).")
sub("PROJECT-STATUS.md", "| Instalações globais / projetos | intocados |",
    "| Instalações globais / projetos | única mudança: `~/.claude/settings.json` (superpowers desligado, autorizado); projetos intocados |")
sub("HANDOFF.md", "## Sugestão de ordem", "## Primeiro a fazer\nConfirmar em sessão nova que as skills `superpowers:*` não carregam; registrar em `08-Homologacao/superpowers/PROPOSTA.md`.\n\n## Sugestão de ordem")
sub("CHANGELOG.md", "## 0.1.2", f"## 0.2.0 — 2026-12-05\n- Primeira mudança fora do Hub (autorizada): `superpowers` desligado por padrão e telemetria do companion desativada em `~/.claude/settings.json`. Cópia anterior em `08-Homologacao/superpowers/{copy.name}`.\n\n## 0.1.2")
sub("ROLLBACK-PLAN.md", "## Backup\n", f"## Mudanças aplicadas\n- 2026-12-05, `~/.claude/settings.json` (superpowers). Reverter: copiar `08-Homologacao/superpowers/{copy.name}` de volta sobre o arquivo, ou remover as chaves `enabledPlugins` e `env`.\n\n## Backup\n")
