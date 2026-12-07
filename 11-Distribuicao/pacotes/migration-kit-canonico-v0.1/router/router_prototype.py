from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


GROUPS = [
    {
        "id": "web-visual-direction",
        "label": "Direção visual web",
        "aliases": ["landing page", "site premium", "direção visual", "interface bonita", "identidade visual web"],
        "terms": ["taste", "frontend-design", "impeccable", "high-end-visual", "minimalist-ui", "industrial-brutalist", "superdesign"],
        "stages": ["discovery", "direction", "refinement", "validation"],
        "capability_ids": ["cap-web-taste", "cap-web-impeccable", "cap-frontend-design", "cap-reference-contract"],
        "complements": ["web-implementation", "ui-animation", "web-guidelines", "web-performance", "ima-qa"],
        "competition": ["taste", "frontend-design", "high-end-visual", "minimalist-ui", "industrial-brutalist", "superdesign"],
    },
    {
        "id": "web-implementation",
        "label": "Implementação web",
        "aliases": ["programar site", "construir aplicação web", "frontend", "componentes", "integração web"],
        "terms": ["frontend", "shadcn", "web", "react", "component"],
        "stages": ["implementation", "validation"],
        "capability_ids": ["cap-ima-method", "cap-frontend-design", "cap-web-performance"],
        "complements": ["web-visual-direction", "web-guidelines", "web-performance", "ima-qa"],
        "competition": [],
    },
    {
        "id": "ui-animation",
        "label": "Animação de interface",
        "aliases": ["microinteração", "animação de interface", "movimento na página", "transições"],
        "terms": ["animation", "motion", "interaction", "transition"],
        "stages": ["implementation", "refinement"],
        "capability_ids": ["cap-ui-animation", "cap-motion-design"],
        "complements": ["web-visual-direction", "web-implementation", "web-performance", "ima-qa"],
        "competition": [],
    },
    {
        "id": "web-guidelines",
        "label": "Diretrizes web",
        "aliases": ["boas práticas web", "revisar interface", "padrões web", "acessibilidade"],
        "terms": ["web-design-guidelines", "accessibility", "guidelines", "a11y"],
        "stages": ["refinement", "validation"],
        "capability_ids": ["cap-ima-qa", "cap-reference-contract"],
        "complements": ["web-visual-direction", "web-performance", "ima-qa"],
        "competition": [],
    },
    {
        "id": "web-performance",
        "label": "Performance web",
        "aliases": ["site lento", "otimizar site", "web vitals", "performance"],
        "terms": ["performance", "lighthouse", "web-vitals", "optimiz", "harden"],
        "stages": ["validation", "refinement"],
        "capability_ids": ["cap-web-performance", "cap-ima-qa"],
        "complements": ["web-guidelines", "web-implementation", "ima-qa"],
        "competition": [],
    },
    {
        "id": "ima-qa",
        "label": "QA da metodologia IMA",
        "aliases": ["validar entrega", "revisão criativa", "qa visual", "conferir fidelidade ao briefing"],
        "terms": ["ima", "qa", "review", "audit", "auditar-entrega", "quality"],
        "stages": ["validation"],
        "capability_ids": ["cap-ima-qa", "cap-reference-contract"],
        "complements": ["web-visual-direction", "web-guidelines", "web-performance", "video-production"],
        "competition": [],
    },
    {
        "id": "video-production",
        "label": "Produção audiovisual",
        "aliases": ["criar vídeo", "motion design", "renderizar vídeo", "legendas", "vídeo vertical"],
        "terms": ["remotion", "hyperframes", "ffmpeg", "motion", "video", "media-use", "caption"],
        "stages": ["discovery", "implementation", "refinement", "validation"],
        "capability_ids": ["cap-motion-design", "cap-hyperframes", "cap-remotion", "cap-remotion-hyperframes", "cap-video-ffmpeg", "cap-adobe-production"],
        "complements": ["ima-qa"],
        "competition": ["remotion", "hyperframes", "editor-video", "motion-reel"],
    },
    {
        "id": "market-intelligence",
        "label": "Inteligência de mercado",
        "aliases": ["pesquisa de mercado", "inteligência de mercado", "análise de mercado", "pesquisa competitiva"],
        "terms": ["market", "competitor", "research", "seo", "geo", "ima.market"],
        "stages": ["discovery", "direction", "validation"],
        "capability_ids": ["cap-market-intelligence", "cap-reference-contract"],
        "complements": ["web-visual-direction", "web-implementation", "web-guidelines", "ima-qa"],
        "competition": [],
    },
    {
        "id": "software-engineering",
        "label": "Engenharia de software",
        "aliases": ["aplicação complexa", "debugging", "plano de desenvolvimento", "revisar código"],
        "terms": ["superpowers", "debug", "plan", "test", "agent", "orchestrat", "code-review", "tdd"],
        "stages": ["discovery", "implementation", "validation"],
        "capability_ids": ["cap-superpowers-procedures", "cap-ima-continuity"],
        "complements": ["web-implementation", "web-performance", "ima-qa"],
        "competition": [],
    },
]


def norm(value: str) -> str:
    return re.sub(r"[^a-z0-9áéíóúãõç ]+", " ", value.lower()).strip()


def infer_status(row: dict[str, str]) -> str:
    return row.get("homologacao", "") or "desconhecida"


def build_index(csv_path: Path, registry_path: Path | None = None) -> dict[str, Any]:
    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter=";"))

    registry_by_name: dict[str, dict[str, Any]] = {}
    registry_summary: dict[str, Any] | None = None
    if registry_path:
        registry = json.loads(registry_path.read_text(encoding="utf-8"))
        registry_summary = {
            "schema": registry.get("schema", ""),
            "gerado_em": registry.get("gerado_em", ""),
            "varredura_em": registry.get("varredura_em", ""),
            "skills_total": len(registry.get("skills", [])),
        }
        for item in registry.get("skills", []):
            registry_by_name[norm(item.get("nome", ""))] = item

    cards = []
    for group in GROUPS:
        matches = []
        for row in rows:
            searchable = norm(" ".join([row.get("nome", ""), row.get("finalidade", ""), row.get("categoria", "")]))
            if any(norm(term) in searchable for term in group["terms"]):
                registry_item = registry_by_name.get(norm(row.get("nome", "")), {})
                matches.append({
                    "name": row.get("nome", ""),
                    "type": row.get("tipo", ""),
                    "scope": row.get("escopo", ""),
                    "visibility": row.get("visibilidade_ao_claude", ""),
                    "status": infer_status(row),
                    "invocations": int(row.get("sessoes_que_invocaram") or 0),
                    "source": row.get("localizacao", ""),
                    "registry_id": registry_item.get("id", ""),
                    "registry_copies": registry_item.get("n_copias", 0),
                    "registry_variants": registry_item.get("n_variantes", 0),
                    "registry_activation": registry_item.get("ativacao", ""),
                })
        cards.append({**group, "matches": sorted(matches, key=lambda item: (-item["invocations"], item["name"]))})

    return {
        "schema": "capability-index-prototype/1",
        "source": str(csv_path),
        "registry": str(registry_path) if registry_path else None,
        "registry_summary": registry_summary,
        "read_only": True,
        "notes": [
            "Matches are candidates, not activation instructions.",
            "Complementary capabilities may be selected across workflow stages.",
            "The index does not modify Claude, Codex, plugins, or project files.",
        ],
        "groups": cards,
    }


def score_group(group: dict[str, Any], request: str, stage: str, complexity: str) -> int:
    text = norm(request)
    score = 0
    for alias in group["aliases"]:
        if norm(alias) in text:
            score += 5
    for term in group["terms"]:
        if norm(term) in text:
            score += 2
    if stage in group["stages"]:
        score += 2
    if complexity in ("N2", "N3") and group["id"] == "software-engineering":
        score += 2
    return score


def route(index: dict[str, Any], request: str, stage: str, complexity: str, project: str) -> dict[str, Any]:
    scored = []
    for group in index["groups"]:
        score = score_group(group, request, stage, complexity)
        if score:
            scored.append((score, group))

    scored.sort(key=lambda item: item[0], reverse=True)
    selected = [group for score, group in scored if score >= 4]
    if not selected and scored:
        selected = [scored[0][1]]

    selected_ids = {group["id"] for group in selected}
    complements = []
    for group in selected:
        complements.extend(group["complements"])
    complements = [item for item in dict.fromkeys(complements) if item not in selected_ids]

    return {
        "read_only": True,
        "request": request,
        "project": project or None,
        "stage": stage,
        "complexity": complexity,
        "selected": [
            {"id": group["id"], "label": group["label"], "capability_ids": group.get("capability_ids", []), "matches": group["matches"][:12]}
            for group in selected
        ],
        "complementary_later": complements,
        "deferred": [
            "Full SKILL.md content until a stage is confirmed",
            "Plugins, MCPs, hooks, installations, and configuration changes",
        ],
    }


def write_consultation(log_path: Path, result: dict[str, Any]) -> None:
    fingerprint = hashlib.sha256(result["request"].encode("utf-8")).hexdigest()[:16]
    record = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "request_fingerprint": fingerprint,
        "project": result["project"],
        "stage": result["stage"],
        "complexity": result["complexity"],
        "selected_capabilities": [item["id"] for item in result["selected"]],
        "complementary_later": result["complementary_later"],
        "read_only": True,
    }
    with log_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Read-only capability index and router prototype")
    sub = parser.add_subparsers(dest="command", required=True)

    index_parser = sub.add_parser("index")
    index_parser.add_argument("--csv", required=True, type=Path)
    index_parser.add_argument("--registry", type=Path)
    index_parser.add_argument("--out", required=True, type=Path)

    route_parser = sub.add_parser("route")
    route_parser.add_argument("--index", required=True, type=Path)
    route_parser.add_argument("--request", required=True)
    route_parser.add_argument("--project", default="")
    route_parser.add_argument("--log", type=Path, default=Path("router-usage.jsonl"))
    route_parser.add_argument("--stage", choices=["discovery", "direction", "implementation", "refinement", "validation"], default="discovery")
    route_parser.add_argument("--complexity", choices=["N0", "N1", "N2", "N3"], default="N1")

    args = parser.parse_args()
    if args.command == "index":
        index = build_index(args.csv, args.registry)
        args.out.write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Índice derivado criado em {args.out}")
    else:
        index = json.loads(args.index.read_text(encoding="utf-8"))
        result = route(index, args.request, args.stage, args.complexity, args.project)
        write_consultation(args.log, result)
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
