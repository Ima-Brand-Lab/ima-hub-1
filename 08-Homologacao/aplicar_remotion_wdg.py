"""Aplica as duas propostas autorizadas em 2026-12-05, com copia previa de tudo que muda.

Argumento: caminho do command.md oficial baixado para conferencia.
"""
import hashlib, json, os, shutil, sys, time, zipfile
from pathlib import Path

HERE = Path(__file__).parent
HUB = HERE.parent
home = Path(os.environ["USERPROFILE"])
settings = home / ".claude" / "settings.json"
skill = home / ".claude" / "skills" / "web-design-guidelines"
stamp = time.strftime("%Y%m%d-%H%M%S")
sha = lambda b: hashlib.sha256(b).hexdigest()

# ---- verificacoes antes de qualquer escrita
cur = json.loads(settings.read_text(encoding="utf-8-sig"))
new = json.loads((HERE / "remotion" / "settings.proposto.json").read_text(encoding="utf-8"))
expected = dict(cur)
expected["enabledPlugins"] = {**cur["enabledPlugins"], "remotion@inline": False, "remotion@synced": False}
assert new == expected, "settings.json mudou desde a proposta"
wz = HERE / "web-design-guidelines" / "web-design-guidelines-1.1.0.zip"
assert sha(wz.read_bytes()) == Path(str(wz) + ".sha256").read_text(encoding="utf-8").split()[0], "pacote alterado"
with zipfile.ZipFile(wz) as z:
    payload = {n: z.read(n) for n in z.namelist()}
assert sorted(payload) == ["SKILL.md", "lock.json", "references/command.md"]
assert payload["references/command.md"] == Path(sys.argv[1]).read_bytes(), "difere do oficial"
assert not os.path.islink(skill) and not os.path.isjunction(skill)
existing = sorted(p.relative_to(skill).as_posix() for p in skill.rglob("*") if p.is_file())
assert existing == ["SKILL.md"], f"pasta atual inesperada: {existing}"

# ---- copias previas
s_copy = HERE / "remotion" / f"settings.antes-{stamp}.json"
shutil.copy2(settings, s_copy)
k_copy = HERE / "web-design-guidelines" / f"antes-1.0.0-{stamp}.zip"
with zipfile.ZipFile(k_copy, "x") as z:
    z.write(skill / "SKILL.md", "SKILL.md")
with zipfile.ZipFile(k_copy) as z:
    assert z.read("SKILL.md") == (skill / "SKILL.md").read_bytes()

# ---- aplicacao
settings.write_bytes((HERE / "remotion" / "settings.proposto.json").read_bytes())
(skill / "references").mkdir(exist_ok=True)
for name, data in payload.items():
    (skill / name).write_bytes(data)
assert json.loads(settings.read_text(encoding="utf-8")) == expected
assert all((skill / n).read_bytes() == d for n, d in payload.items())


def sub(path, old, text):
    s = path.read_text(encoding="utf-8")
    assert old in s, (path.name, old)
    path.write_text(s.replace(old, text, 1), encoding="utf-8")


sub(HERE / "remotion" / "PROPOSTA.md", "**Estado: preparada em 2026-12-05. NÃO aplicada.**",
    f"**Estado: APLICADA em 2026-12-05 com autorização. Teste em sessão nova: pendente.** Cópia anterior: `{s_copy.name}`.")
w = HERE / "web-design-guidelines" / "PROPOSTA.md"
sub(w, "**Estado: preparada em 2026-12-05. NÃO aplicada.**",
    f"**Estado: APLICADA em 2026-12-05 com autorização.** Cópia anterior: `{k_copy.name}`.")
sub(w, "**pendente**: exige baixar `command.md` (cerca de 8 KB) de raw.githubusercontent.com; fazer antes de aplicar",
    "**feita em 2026-12-05**: idêntico (8055 bytes, SHA-256 d246b026…0234)")
sub(HUB / "PROJECT-STATUS.md", "falta decidir: plugin `remotion` e `web-design-guidelines` 1.1.0.",
    "aplicado: plugin `remotion` desligado (teste pendente) e `web-design-guidelines` 1.1.0.")
sub(HUB / "PROJECT-STATUS.md", "única mudança: `~/.claude/settings.json` (superpowers desligado, autorizado); projetos intocados",
    "mudanças autorizadas: `~/.claude/settings.json` (superpowers e remotion desligados) e skill `web-design-guidelines`; projetos intocados")
sub(HUB / "HANDOFF.md", "aguardando decisão sobre as duas ações sugeridas.",
    "as duas ações foram aplicadas; confirmar em sessão nova que as skills `remotion:` não carregam. Depois: homologar as skills em uso.")
sub(HUB / "ROLLBACK-PLAN.md", "## Mudanças aplicadas\n",
    f"## Mudanças aplicadas\n- 2026-12-05, plugin `remotion` desligado: restaurar `08-Homologacao/remotion/{s_copy.name}` sobre `settings.json` ou remover as chaves `remotion@*`.\n- 2026-12-05, `web-design-guidelines` 1.1.0: voltar extraindo `08-Homologacao/web-design-guidelines/{k_copy.name}` sobre a pasta da skill (e renomear `references` e `lock.json`).\n")
sub(HUB / "CHANGELOG.md", "## 0.3.1",
    "## 0.4.0 — 2026-12-05\n- Aplicado com autorização: plugin `remotion` desligado; `web-design-guidelines` global atualizada para 1.1.0 (regras conferidas byte a byte com o oficial).\n\n## 0.3.1")
print("copias:", s_copy.name, k_copy.name)
print("enabledPlugins:", json.dumps(expected["enabledPlugins"]))
print("skill:", sorted(p.relative_to(skill).as_posix() for p in skill.rglob("*") if p.is_file()))
