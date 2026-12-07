"""Registra a homologacao funcional preliminar do lote 1, autorizada pelo usuario (direcionamento V4, secao 09).

Escreve somente no Hub. Nao instala, nao atualiza e nao altera nenhuma skill.
"""
import json, re
from pathlib import Path

HERE = Path(__file__).parent
HUB = HERE.parent
DATA = "2026-12-05"
reg = {s["nome"]: s for s in json.loads((HUB / "SKILLS-REGISTRY.json").read_text(encoding="utf-8"))["skills"]}
status = json.loads((HERE / "status.json").read_text(encoding="utf-8"))
AUTH = "Direcionamento V4 do usuário (CLAUDE-SKILLS-HUB-V4.md, seção 09)"
LIMITE = "Homologação funcional preliminar: não é certificação de segurança; auditoria estática, em skills grandes por busca e amostragem."
NAO_AUTORIZA = "instalação global automática, atualização, substituição, transferência entre projetos"

HOMOLOG = {
 "web-design-guidelines": ("global", "revisão de interface com o snapshot local de regras", "Atualizar regras só a pedido."),
 "frontend-design": ("global", "direção visual e HTML estático; animação, teclado e 375 px não verificados", "Uma direção de arte principal por trabalho."),
 "editor-video-claude": ("global", "montagem de imagens e clipes com FFmpeg local", "Não preserva áudio dos clipes; não transcreve."),
 "image-generation": ("especializada", "redação de prompts de imagem; geração não testada", "Geração paga exige pedido explícito."),
 "places-entregaveis-projeto": ("especializada (Places)", "organização e versionamento de entregáveis; ClickUp e apresentação de arquivos não testados", "Usar só em projetos da Places."),
 "canvas-design": ("especializada", "peça estática com fontes incluídas", "Download de fontes exige autorização."),
 "motion-design": ("especializada", "somente planejamento (beat map)", "Sem redistribuição até esclarecer a licença; produção de HTML/MP4 não homologada."),
}
PLATAFORMA = {
 "pptx": ("versão da conta Claude é a oficial; a cópia pessoal fica como legado", "conta Claude; Python e bibliotecas de documento no ambiente que executar", "recriar via conta; a cópia pessoal pode divergir"),
 "built-in-browser": ("instruções do navegador interno", "aplicativo Claude para desktop (aba Code)", "não existe fora do aplicativo; não copiar"),
 "chrome-browser": ("instruções do Claude in Chrome", "extensão Claude in Chrome, navegador e sessão do usuário", "exige instalar a extensão e entrar de novo"),
 "computer-use": ("instruções de controle do computador", "aplicativo desktop, permissões do sistema e aprovação por aplicativo", "aprovações não são transportáveis"),
}

registro = {"schema": "homologacoes/1", "data": DATA, "autorizacao": AUTH, "limitacao_geral": LIMITE,
            "nao_autoriza": NAO_AUTORIZA, "homologadas": [], "registradas_dependentes_de_plataforma": []}
for nome, (escopo, comportamento, cond) in HOMOLOG.items():
    s = reg[nome]
    registro["homologadas"].append({"nome": nome, "estado": "homologada-funcional-preliminar", "escopo": escopo,
        "comportamento_avaliado": comportamento, "condicao": cond, "versao": s["versao"], "tree_hash": s["tree_hash"],
        "caminho": s["caminho_original"], "evidencia": f"08-Homologacao/{nome}/HOMOLOGACAO.md", "seguranca": "leitura estática; não certificada"})
    status[nome] = {"estado": "homologada-funcional-preliminar", "evidencia": f"08-Homologacao/{nome}/HOMOLOGACAO.md"}
    p = HERE / nome / "HOMOLOGACAO.md"
    t = p.read_text(encoding="utf-8")
    novo = (f"**Estado: HOMOLOGADA (funcional preliminar) em {DATA}.** Autorização: {AUTH}. Escopo: {escopo}. "
            f"Comportamento coberto: {comportamento}. Condição: {cond} {LIMITE} Não autoriza {NAO_AUTORIZA}.")
    t, n = re.subn(r"\*\*Estado: PREPARADA, aguardando aprovação\. Não homologada\.\*\*[^\n]*", lambda m: novo, t)
    assert n == 1, nome
    t = re.sub(r"\| 8 \| Aprovação do usuário e reversão \| pendente \|", "| 8 | Aprovação do usuário e reversão | sim |", t)
    p.write_text(t, encoding="utf-8")
for nome, (o_que, dep, port) in PLATAFORMA.items():
    s = reg[nome]
    registro["registradas_dependentes_de_plataforma"].append({"nome": nome, "o_que": o_que, "depende_de": dep, "portabilidade": port,
        "versao": s["versao"], "tree_hash": s["tree_hash"], "caminho": s["caminho_original"]})
    status[nome] = {"estado": "registrada-dependente-de-plataforma", "evidencia": "08-Homologacao/HOMOLOGACOES.json"}
    p = HERE / nome / "HOMOLOGACAO.md"
    t = p.read_text(encoding="utf-8")
    novo = f"**Estado: REGISTRADA em {DATA}, dependente de plataforma (não homologada pelo Hub).** Depende de: {dep}. Portabilidade: {port}."
    t, n = re.subn(r"\*\*Estado: PREPARADA, aguardando aprovação\. Não homologada\.\*\*[^\n]*", lambda m: novo, t)
    assert n == 1, nome
    p.write_text(t, encoding="utf-8")
(HERE / "HOMOLOGACOES.json").write_text(json.dumps(registro, ensure_ascii=False, indent=1), encoding="utf-8")
(HERE / "status.json").write_text(json.dumps(status, ensure_ascii=False, indent=1), encoding="utf-8")
lote = HERE / "lote-1" / "PROPOSTA.md"
lote.write_text(lote.read_text(encoding="utf-8").replace("**Estado: proposta preparada. Nada foi homologado, instalado ou alterado fora do Hub.**",
    f"**Estado: em {DATA} as 7 recomendadas foram homologadas (funcional preliminar) e as 4 de plataforma registradas. Ver `../HOMOLOGACOES.json`. Nada instalado nem alterado fora do Hub.**"), encoding="utf-8")
print(len(registro["homologadas"]), "homologadas;", len(registro["registradas_dependentes_de_plataforma"]), "registradas")
