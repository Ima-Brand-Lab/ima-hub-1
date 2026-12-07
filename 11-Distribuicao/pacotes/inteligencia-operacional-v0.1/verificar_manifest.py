import hashlib, json, sys
from pathlib import Path
R = Path(__file__).parent
m = json.loads((R / "MANIFEST.json").read_text(encoding="utf-8"))
bad = [f for f, h in m["files"].items() if not (R / f).is_file() or hashlib.sha256((R / f).read_bytes()).hexdigest() != h]
print("OK" if not bad else f"DIVERGE: {bad}"); sys.exit(1 if bad else 0)
