"""Inspeciona um PSD/PSB (somente leitura) e gera inventario.json + inventario.md.

Uso: python psd_inspecionar.py <arquivo.psd> <pasta_de_saida>
Requer: psd-tools (testado com 1.27.0).
"""
import collections
import hashlib
import io
import json
import os
import sys

from PIL import Image, ImageCms
from psd_tools import PSDImage
from psd_tools.constants import Resource


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def plano(v):
    """Converte valores do psd-tools em tipos simples."""
    if hasattr(v, "value"):
        return plano(v.value)
    return v


class Cor:
    """Converte cores do espaco do documento para sRGB (o que vale no CSS)."""

    def __init__(self, psd):
        self.nome, self.transformacao = "nao incorporado", None
        icc = psd.image_resources.get_data(Resource.ICC_PROFILE)
        if icc and psd.color_mode.name == "RGB":
            origem = ImageCms.ImageCmsProfile(io.BytesIO(icc))
            self.nome = ImageCms.getProfileDescription(origem).strip()
            if "srgb" not in self.nome.lower():
                self.transformacao = ImageCms.buildTransform(
                    origem, ImageCms.createProfile("sRGB"), "RGB", "RGB")

    def srgb(self, rgb):
        if self.transformacao is None:
            return rgb
        return ImageCms.applyTransform(Image.new("RGB", (1, 1), rgb), self.transformacao).getpixel((0, 0))


def estilos_de_texto(layer, cor):
    estilos = []
    try:
        fontes = [str(plano(f["Name"])).strip("'") for f in layer.resource_dict["FontSet"]]
        escala = abs(layer.transform[3]) or 1.0
        for run in layer.engine_dict["StyleRun"]["RunArray"]:
            d = run["StyleSheet"]["StyleSheetData"]
            e = {}
            if "Font" in d:
                e["fonte"] = fontes[int(plano(d["Font"]))]
            if "FontSize" in d:
                e["tamanho_px"] = round(float(plano(d["FontSize"])) * escala, 2)
            if "Leading" in d and not bool(plano(d.get("AutoLeading", False))):
                e["entrelinha_px"] = round(float(plano(d["Leading"])) * escala, 2)
            if "Tracking" in d:
                e["tracking_milesimos_em"] = float(plano(d["Tracking"]))
            if "FillColor" in d:
                argb = [float(plano(x)) for x in d["FillColor"]["Values"]]
                bruto = tuple(round(c * 255) for c in argb[1:4])
                e["cor"] = "#%02X%02X%02X" % tuple(cor.srgb(bruto))
                e["cor_no_documento"] = "#%02X%02X%02X" % bruto
            if e and e not in estilos:
                estilos.append(e)
    except (KeyError, IndexError, TypeError, ValueError, AttributeError) as erro:
        estilos.append({"erro": f"estilo nao lido: {type(erro).__name__}"})
    return estilos


def percorrer(grupo, caminho, pai_visivel, saida, cor):
    for layer in grupo:
        nome = caminho + [layer.name]
        visivel = pai_visivel and layer.visible
        item = {
            "caminho": "/".join(nome),
            "tipo": layer.kind,
            "visivel": visivel,
            "caixa": [layer.left, layer.top, layer.right, layer.bottom],
            "tamanho": [layer.width, layer.height],
            "opacidade": round(layer.opacity / 255, 3),
            "mesclagem": getattr(layer.blend_mode, "name", str(layer.blend_mode)),
            "mascara": layer.mask is not None,
            "recorte_clipping": bool(getattr(layer, "clipping", False)),
        }
        try:
            efeitos = [type(e).__name__ for e in layer.effects if getattr(e, "enabled", True)]
        except Exception:  # efeitos ilegiveis nao devem derrubar a inspecao
            efeitos = ["ilegivel"]
        if efeitos:
            item["efeitos"] = efeitos
        if layer.kind == "type":
            item["texto"] = layer.text.replace("\r", "\n").replace("\x03", "\n")
            item["estilos"] = estilos_de_texto(layer, cor)
        saida.append(item)
        if layer.is_group():
            percorrer(layer, nome, visivel, saida, cor)


def alertas(psd, camadas):
    a = []
    if psd.color_mode.name != "RGB":
        a.append(f"Modo de cor {psd.color_mode.name}: converter para sRGB numa copia antes de extrair.")
    especiais = {
        "mesclagem": [c for c in camadas if c["mesclagem"] not in ("NORMAL", "PASS_THROUGH")],
        "efeitos": [c for c in camadas if c.get("efeitos")],
        "smart objects": [c for c in camadas if c["tipo"] == "smartobject"],
        "camadas de ajuste": [c for c in camadas if c["tipo"] in (
            "curves", "levels", "huesaturation", "brightnesscontrast", "colorbalance", "exposure",
            "selectivecolor", "gradientmap", "photofilter", "blackandwhite", "vibrance")],
        "mascaras ou clipping": [c for c in camadas if c["mascara"] or c["recorte_clipping"]],
    }
    for rotulo, lista in especiais.items():
        if lista:
            a.append(f"{len(lista)} camada(s) com {rotulo}: conferir contra a referencia exportada pelo Photoshop.")
    return a


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    origem, destino = sys.argv[1], sys.argv[2]
    os.makedirs(destino, exist_ok=True)
    psd = PSDImage.open(origem)
    camadas = []
    conversor = Cor(psd)
    percorrer(psd, [], True, camadas, conversor)
    fontes = collections.Counter(
        e["fonte"] for c in camadas for e in c.get("estilos", []) if "fonte" in e and c["visivel"])
    cores = collections.Counter(
        e["cor"] for c in camadas for e in c.get("estilos", []) if "cor" in e and c["visivel"])
    dados = {
        "schema": "psd-inventario/1",
        "arquivo": os.path.basename(origem),
        "bytes": os.path.getsize(origem),
        "sha256": sha256(origem),
        "tela": [psd.width, psd.height],
        "modo_cor": psd.color_mode.name,
        "profundidade_bits": psd.depth,
        "perfil_icc": conversor.nome,
        "total_camadas": len(camadas),
        "por_tipo": dict(collections.Counter(c["tipo"] for c in camadas)),
        "camadas_de_texto_visiveis": sum(1 for c in camadas if c["tipo"] == "type" and c["visivel"]),
        "fontes_usadas": dict(fontes.most_common()),
        "cores_de_texto": dict(cores.most_common()),
        "alertas": alertas(psd, camadas) + (
            [f"Perfil '{conversor.nome}' difere de sRGB: as cores deste inventario ja estao convertidas; "
             "nao copiar hexadecimais direto do Photoshop para o CSS."] if conversor.transformacao else []),
        "camadas": camadas,
    }
    with open(os.path.join(destino, "inventario.json"), "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=1)
    md = [f"# Inventário do PSD: {dados['arquivo']}", "",
          f"- Tela: {psd.width} x {psd.height} px · {dados['modo_cor']} {psd.depth} bits · perfil {conversor.nome}",
          f"- SHA-256: `{dados['sha256']}`",
          f"- Camadas: {len(camadas)} · {dados['por_tipo']}", "",
          "## Fontes (confirmar licença web de cada uma)", "",
          "| Fonte (PostScript) | Usos | Licença web | Arquivo web |", "|---|---|---|---|"]
    md += [f"| {k} | {v} | PENDENTE | PENDENTE |" for k, v in fontes.most_common()] or ["| nenhuma | | | |"]
    md += ["", "## Cores de texto (sRGB)", ""] + [f"- `{k}` ({v})" for k, v in cores.most_common()]
    md += ["", "## Alertas", ""] + ([f"- {x}" for x in dados["alertas"]] or ["- nenhum"])
    md += ["", "## Textos visíveis (usar como texto real no HTML)", ""]
    for c in camadas:
        if c["tipo"] == "type" and c["visivel"]:
            e = next((x for x in c["estilos"] if "tamanho_px" in x), {})
            md.append(f"- **{c['caminho']}** · {e.get('fonte','?')} {e.get('tamanho_px','?')}px "
                      f"{e.get('cor','')} · caixa {c['caixa']}: {c['texto'].replace(chr(10), ' / ')}")
    with open(os.path.join(destino, "inventario.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print(json.dumps({k: dados[k] for k in (
        "tela", "perfil_icc", "total_camadas", "por_tipo", "camadas_de_texto_visiveis", "fontes_usadas", "alertas")},
        ensure_ascii=False))


if __name__ == "__main__":
    main()
