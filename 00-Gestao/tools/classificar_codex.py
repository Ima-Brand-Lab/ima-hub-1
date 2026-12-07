"""Triagem automatica do acervo para o OpenAI Codex.

Le os registros mestre do Hub (nao os altera) e grava em
07-Base-de-Conhecimento/Multiplataforma/: CLASSIFICACAO-CODEX.csv e CLASSIFICACAO-CODEX.md.

A classe indica o esforco de portar o FORMATO. Nenhuma classe equivale a homologacao no Codex.
"""
import collections
import csv
import json
import os
import re

HUB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAIDA = os.path.join(HUB, "07-Base-de-Conhecimento", "Multiplataforma")

DIRETA, ADAPTAVEL, EXCLUSIVA, REDUNDANTE, OBSOLETA, DEPENDE = (
    "diretamente-compativel", "adaptavel", "exclusiva-de-plataforma",
    "redundante", "obsoleta-ou-inativa", "depende-de-homologacao")

# Ja entregues pelo Codex instalado neste computador (plugins e skills de sistema vistos em 05/12/2026)
NATIVAS_CODEX = {"pdf", "pptx", "docx", "xlsx", "skill-creator", "skill-installer", "imagegen",
                 "openai-docs", "built-in-browser", "chrome-browser", "computer-use"}
MARCAS_CLAUDE = re.compile(
    r"mcp__|AskUserQuestion|CLAUDE_PLUGIN_ROOT|\$ARGUMENTS|allowed-tools:|disable-model-invocation|"
    r"subagent_type|ExitPlanMode|TodoWrite|\.claude/")


def ler(nome):
    with open(os.path.join(HUB, nome), encoding="utf-8") as f:
        return json.load(f)


def texto(caminho):
    try:
        with open(caminho, encoding="utf-8", errors="ignore") as f:
            return f.read(200_000)
    except OSError:
        return None


def skill(s):
    nome = s["nome"].lower()
    if s["status_instalacao"] != "instalada":
        return OBSOLETA, "nao instalada, desativada ou so em pacote"
    if s["origem"].startswith("codex"):
        return DIRETA, "ja esta no Codex"
    if nome in NATIVAS_CODEX:
        return REDUNDANTE, "o Codex instalado ja oferece equivalente (nao comparado em qualidade)"
    if s["origem"].startswith(("claude-chat", "claude-desktop")):
        return EXCLUSIVA, "sincronizada pela conta ou pelo aplicativo Claude"
    if "dependente-de-plataforma" in s["status_homologacao"]:
        return EXCLUSIVA, "registrada como dependente de plataforma"
    if s["riscos"] or s["dependencias"]:
        motivo = "; ".join(map(str, (s["riscos"] or s["dependencias"])[:3]))
        return DEPENDE, "revisar antes de portar: " + motivo
    corpo = texto(s["caminho_original"])
    if corpo is None:
        return DEPENDE, "arquivo nao lido nesta triagem"
    achado = MARCAS_CLAUDE.search(corpo)
    if achado:
        return ADAPTAVEL, f"cita recurso do Claude ({achado.group(0)})"
    if "revis" in s["portabilidade"].lower():
        return ADAPTAVEL, "scripts ou ferramentas especificas"
    return DIRETA, "SKILL.md padrao sem marca do Claude no arquivo principal"


def recurso(r):
    t = r["tipo"]
    regras = {
        "instrucoes-AGENTS.md": (DIRETA, "lido pelo Codex"),
        "instrucoes-CLAUDE.md": (ADAPTAVEL, "mover o conteudo comum para AGENTS.md"),
        "instrucoes-GEMINI.md": (ADAPTAVEL, "outra plataforma"),
        "metodologia": (DIRETA, "texto; citar no AGENTS.md ou em skill"),
        "base-de-conhecimento": (DIRETA, "arquivos; consultar sob demanda"),
        "referencia": (DIRETA, "arquivos"),
        "prompt": (ADAPTAVEL, "ajustar ao modelo e as ferramentas"),
        "memoria-de-projeto": (ADAPTAVEL, "converter fatos vigentes em arquivo versionado do projeto"),
        "agente": (ADAPTAVEL, "Codex usa TOML em .codex/agents"),
        "comando": (ADAPTAVEL, "converter em skill"),
        "mcp": (DEPENDE, "reconfigurar em config.toml e autenticar de novo"),
        "hooks": (DEPENDE, "executa codigo; revisar um a um"),
        "plugin": (DEPENDE, "instalacao propria por plataforma"),
        "marketplace": (DEPENDE, "fonte de terceiros"),
        "lockfile": (OBSOLETA, "registro tecnico da origem, nada a portar"),
    }
    return regras.get(t, (DEPENDE, "tipo sem regra"))


def mcp(m):
    nome = m["nome"]
    if str(m.get("tipo", "")).startswith("nativo do aplicativo Claude") or nome.startswith("ccd_"):
        return EXCLUSIVA, "ferramenta interna do aplicativo Claude"
    if nome in ("Navegador interno", "Controle do computador", "Claude in Chrome"):
        return REDUNDANTE, "o Codex tem navegador e controle do computador proprios (nao comparados)"
    return DEPENDE, "reconfigurar e autenticar no Codex; conferir permissoes"


def main():
    linhas = []
    for s in ler("SKILLS-REGISTRY.json")["skills"]:
        if s["escopo"] == "cache":
            continue
        c, m = skill(s)
        linhas.append(("skill", s["nome"], s["origem"], s["categoria"], c, m, s["caminho_original"]))
    for r in ler("SKILLS-REGISTRY.json")["recursos"]:
        c, m = recurso(r)
        linhas.append((r["tipo"], r["nome"], r["origem"], r["projeto"], c, m, r["caminho"]))
    for x in ler("MCP-REGISTRY.json")["servidores"]:
        c, m = mcp(x)
        linhas.append(("mcp-servidor", x["nome"], "registro de MCP", "", c, m, ""))
    os.makedirs(SAIDA, exist_ok=True)
    with open(os.path.join(SAIDA, "CLASSIFICACAO-CODEX.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["tipo", "nome", "origem", "categoria_ou_projeto", "classe", "motivo", "caminho"])
        w.writerows(linhas)
    classes = [DIRETA, ADAPTAVEL, EXCLUSIVA, REDUNDANTE, OBSOLETA, DEPENDE]
    tipos = collections.defaultdict(collections.Counter)
    for linha in linhas:
        tipos["skill" if linha[0] == "skill" else ("mcp" if linha[0].startswith("mcp") else linha[0])][linha[4]] += 1
    md = ["# Classificação do acervo para o Codex (triagem automática)", "",
          "Gerado por `00-Gestao/tools/classificar_codex.py`; não editar à mão. Lista completa: `CLASSIFICACAO-CODEX.csv`.", "",
          "A triagem usa metadados do registro e busca de marcas no SKILL.md principal. Fica de fora o cache de ferramentas. "
          "**Nenhuma classe significa homologado no Codex.**", "",
          "| Tipo | " + " | ".join(classes) + " | total |", "|---|" + "---|" * (len(classes) + 1)]
    for t, c in sorted(tipos.items(), key=lambda x: -sum(x[1].values())):
        md.append(f"| {t} | " + " | ".join(str(c[k]) for k in classes) + f" | {sum(c.values())} |")
    with open(os.path.join(SAIDA, "CLASSIFICACAO-CODEX.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print("\n".join(md[4:]))


if __name__ == "__main__":
    main()
