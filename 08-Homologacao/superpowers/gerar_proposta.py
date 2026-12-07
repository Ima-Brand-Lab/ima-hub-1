"""Gera settings.proposto.json a partir das configurações atuais. NÃO aplica nada."""
import json, os
from pathlib import Path
cur = json.loads((Path(os.path.expandvars("%USERPROFILE%")) / ".claude" / "settings.json").read_text(encoding="utf-8-sig"))
new = dict(cur)
new["enabledPlugins"] = {**cur.get("enabledPlugins", {}), "superpowers@inline": False, "superpowers@synced": False}
new["env"] = {**cur.get("env", {}), "SUPERPOWERS_DISABLE_TELEMETRY": "1"}
here = Path(__file__).parent
(here / "settings.proposto.json").write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
assert {k: v for k, v in new.items() if k not in ("enabledPlugins", "env")} == {k: v for k, v in cur.items() if k not in ("enabledPlugins", "env")}
print("chaves atuais:", list(cur), "| propostas:", list(new))
