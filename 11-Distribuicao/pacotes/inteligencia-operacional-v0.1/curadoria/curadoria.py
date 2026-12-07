#!/usr/bin/env python3
"""Fila de curadoria: valida candidatos e calcula pontuação sem inventar notas. Leitura apenas."""
import json, sys
from pathlib import Path

ESTADOS = {"descoberto", "em_investigacao", "em_homologacao", "experimental", "aprovado_com_restricoes",
           "aprovado", "suspenso", "rejeitado", "obsoleto", "substituido"}
OBRIG = ["id", "nome", "descricao", "origem", "data_avaliacao", "versao", "licenca", "dependencias", "plataformas",
         "relacionadas", "casos_de_uso", "restricoes", "evidencias", "criterios", "estado", "decisao", "historico", "eixos"]
BLOQ = {"seguranca", "integridade", "privacidade", "licenca"}
J = Path(__file__).with_name("candidates.json")


def faixa(s):
    return ("85-100: candidato à aprovação após homologação" if s >= 85 else
            "70-84: uso condicionado" if s >= 70 else "50-69: experimental" if s >= 50 else "<50: não incorporar")


def pontuar(c, pesos):
    notas = c["criterios"]
    tot = sum(pesos.values())
    aval = sum(w for k, w in pesos.items() if notas.get(k) is not None)
    if c.get("bloqueios") and set(c["bloqueios"]) & BLOQ:
        return f"REPROVADO por bloqueio crítico {c['bloqueios']} (independe da nota)"
    if aval == 0:
        return "sem notas: tudo pendente"
    s = sum(notas[k] * w for k, w in pesos.items() if notas.get(k) is not None) / aval
    if aval < tot:
        return f"PARCIAL: {aval}% do peso avaliado, média {s:.0f} nesse trecho; sem faixa até completar"
    return f"{s:.0f} -> {faixa(s)}"


def main():
    d = json.loads(J.read_text(encoding="utf-8"))
    cmd = sys.argv[1] if len(sys.argv) > 1 else "listar"
    pesos = d["pesos"]
    if sum(pesos.values()) != 100:
        print("FALHA: pesos não somam 100"); return 1
    bad = 0
    ids = set()
    for c in d["candidatos"]:
        miss = [k for k in OBRIG if k not in c]
        if miss or c.get("estado") not in ESTADOS or c["id"] in ids:
            bad += 1; print(f"FALHA {c.get('id')}: faltam {miss} estado={c.get('estado')}")
        ids.add(c["id"])
        for k, v in c.get("criterios", {}).items():
            if k not in pesos or (v is not None and not 0 <= v <= 100):
                bad += 1; print(f"FALHA {c['id']}: critério inválido {k}={v}")
        if c["estado"] in ("aprovado", "aprovado_com_restricoes") and not c["decisao"].get("aprovado_por"):
            bad += 1; print(f"FALHA {c['id']}: aprovado sem aprovação humana registrada")
        if c["estado"] in ("aprovado", "aprovado_com_restricoes") and any(v is None for v in c["criterios"].values()):
            bad += 1; print(f"FALHA {c['id']}: aprovado com critério pendente")
    if cmd == "validar":
        print("OK" if not bad else f"{bad} falha(s)"); return 1 if bad else 0
    for c in d["candidatos"]:
        if len(sys.argv) > 2 and sys.argv[2] not in (c["id"],) and not sys.argv[2].startswith("--"):
            continue
        print(f"{c['id']} [{c['estado']}] {c['nome']}\n   pontuação: {pontuar(c, pesos)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
