"""Prepara uma pasta de projeto web IMA para Codex (e Claude). Nao instala nada globalmente.

Uso:
  python instalar.py --destino D:\\caminho\\projeto                 (simula)
  python instalar.py --destino D:\\caminho\\projeto --aplicar
  ... [--portar web-design-guidelines,ui-animation]  copia skills ja instaladas no Claude desta maquina
  ... [--craft-floor]                              copia a referencia de acabamento da Impeccable
  ... [--plataformas codex,claude]                 padrao: codex

Arquivos existentes nunca sao sobrescritos: sao relatados e mantidos.
"""
import argparse
import hashlib
import json
import os
import shutil
import sys
from datetime import date

PACOTE = os.path.dirname(os.path.abspath(__file__))
HUB = os.path.dirname(os.path.dirname(os.path.dirname(PACOTE)))
PASTAS = {"codex": ".agents", "claude": ".claude"}
# disputam a direcao de arte com ima-metodo-web: no Codex entram so por chamada $nome
SO_EXPLICITAS = {"frontend-design", "design-taste-frontend", "impeccable", "ui-ux-pro-max",
                 "high-end-visual-design", "minimalist-ui", "industrial-brutalist-ui",
                 "web-prototype-taste-brutalist", "apple-design", "kami-landing", "open-design-landing"}


def digest(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:16]


def planejar(destino, plataformas, portar, craft):
    plano = []

    def arvore(origem, alvo):
        for raiz, dirs, arquivos in os.walk(origem):
            dirs[:] = [d for d in dirs if d not in ("__pycache__", "node_modules", ".git")]
            for nome in arquivos:
                if nome == "desktop.ini":
                    continue
                rel = os.path.relpath(os.path.join(raiz, nome), origem)
                partes = rel.split(os.sep)
                if partes[-1] == "SKILL.modelo.md":
                    partes[-1] = "SKILL.md"
                if partes[-1] == "gitignore":
                    partes[-1] = ".gitignore"
                plano.append((os.path.join(raiz, nome), os.path.join(alvo, *partes)))

    arvore(os.path.join(PACOTE, "modelos"), destino)
    arvore(os.path.join(PACOTE, "ferramentas"), os.path.join(destino, "ferramentas"))
    for p in plataformas:
        base = os.path.join(destino, PASTAS[p], "skills")
        arvore(os.path.join(PACOTE, "skills"), base)
        for nome in portar:
            origem = os.path.join(os.path.expanduser("~"), ".claude", "skills", nome)
            if not os.path.isfile(os.path.join(origem, "SKILL.md")):
                sys.exit(f"Skill nao encontrada nesta maquina: {nome}")
            arvore(origem, os.path.join(base, nome))
            # uma so direcao de arte: skill concorrente portada so entra quando chamada por $nome
            if p == "codex" and nome in SO_EXPLICITAS:
                alvo = os.path.join(base, nome, "agents", "openai.yaml")
                plano[:] = [item for item in plano if item[1] != alvo]
                plano.append((os.path.join(PACOTE, "adaptadores", "so-chamada-explicita.yaml"), alvo))
        if craft:
            origem = os.path.join(os.path.expanduser("~"), ".claude", "skills", "impeccable", "reference", "craft-floor.md")
            if not os.path.isfile(origem):
                sys.exit("craft-floor.md nao encontrado nesta maquina")
            plano.append((origem, os.path.join(base, "ima-metodo-web", "references", "craft-floor.md")))
    return plano


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--destino", required=True)
    ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--plataformas", default="codex")
    ap.add_argument("--portar", default="")
    ap.add_argument("--craft-floor", action="store_true")
    a = ap.parse_args()
    destino = os.path.abspath(a.destino)
    if os.path.normcase(destino).startswith(os.path.normcase(HUB)):
        sys.exit("Destino dentro do Hub recusado: criaria skills carregaveis sem homologacao.")
    if os.path.normcase(destino) == os.path.normcase(os.path.expanduser("~")):
        sys.exit("A pasta do usuario seria instalacao global: recusado.")
    plataformas = [p for p in a.plataformas.split(",") if p]
    plano = planejar(destino, plataformas, [p for p in a.portar.split(",") if p], a.craft_floor)
    novos = [(o, d) for o, d in plano if not os.path.exists(d)]
    mantidos = [d for o, d in plano if os.path.exists(d)]
    print(f"{'APLICANDO' if a.aplicar else 'SIMULACAO'} em {destino}")
    print(f"{len(novos)} arquivo(s) novo(s); {len(mantidos)} ja existente(s) mantido(s)")
    for d in mantidos:
        print("  mantido:", os.path.relpath(d, destino))
    if not a.aplicar:
        for _, d in novos:
            print("  criaria:", os.path.relpath(d, destino))
        return
    trava = os.path.join(destino, ".skills-hub", "hub-lock.json")
    registro = {"hub": "skills-hub/1", "pacote": "codex-web-v0.1", "arquivos": {}}
    if os.path.exists(trava):
        with open(trava, encoding="utf-8") as f:
            registro = json.load(f)
    for origem, alvo in novos:
        os.makedirs(os.path.dirname(alvo), exist_ok=True)
        shutil.copyfile(origem, alvo)
        if digest(origem) != digest(alvo):
            sys.exit(f"Copia divergente: {alvo}")
        rel = os.path.relpath(alvo, destino).replace(os.sep, "/")
        registro["arquivos"][rel] = {"sha256_16": digest(alvo), "origem": origem, "em": str(date.today())}
    os.makedirs(os.path.dirname(trava), exist_ok=True)
    with open(trava, "w", encoding="utf-8") as f:
        json.dump(registro, f, ensure_ascii=False, indent=1)
    print("Concluido. Registro em .skills-hub/hub-lock.json")


if __name__ == "__main__":
    main()
