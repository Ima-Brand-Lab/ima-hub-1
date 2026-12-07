#!/usr/bin/env python3
"""Resume LOG-EFICIENCIA.jsonl: recursos MEDIDOS por entrega aprovada. Estimado/desconhecido ficam separados."""
import json, sys
from collections import defaultdict
from pathlib import Path

p = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("LOG-EFICIENCIA.jsonl"))
rows = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
g = defaultdict(lambda: dict(etapas=0, aprovadas=0, tok_med=0, tok_est=0, tok_desc=0, retrab=0))
for r in rows:
    k = (r.get("plataforma"), r.get("modelo"))
    d = g[k]; d["etapas"] += 1
    d["aprovadas"] += 1 if r.get("aprovado_por") else 0
    d["retrab"] += r.get("retrabalho") or 0
    t, ty = r.get("tokens"), r.get("tokens_tipo")
    if t is None or ty == "desconhecido": d["tok_desc"] += 1
    elif ty == "medido": d["tok_med"] += t
    else: d["tok_est"] += t
for (pl, mo), d in g.items():
    por = (f"{d['tok_med'] / d['aprovadas']:.0f} tokens medidos por entrega aprovada"
           if d["aprovadas"] and d["tok_med"] and not d["tok_desc"] else "n/d (faltam medições ou entregas aprovadas)")
    print(f"{pl}/{mo}: etapas={d['etapas']} aprovadas={d['aprovadas']} medido={d['tok_med']} "
          f"estimado={d['tok_est']} sem_dado={d['tok_desc']} retrabalho={d['retrab']} -> {por}")
if not rows: print("log vazio: nenhuma medição registrada")
